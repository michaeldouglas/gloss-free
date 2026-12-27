from __future__ import annotations

import json
import unittest
from pathlib import Path
import tempfile
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

from libras_translation.model.activity_detector import ActivityFeatureExtractor, _video_feature_vector
from libras_translation.model.temporal_activity import (
    TemporalFeatureSequence,
    TemporalWindow,
    assess_temporal_paths,
    build_temporal_windows,
    extract_temporal_inventory,
    predict_temporal_windows,
    prepare_temporal_window_table,
    read_temporal_cache,
    resolve_inventory_video_path,
    select_synthetic_mixture_pairs,
    temporal_cache_key,
    temporal_assessment_record,
    derive_synthetic_mixtures,
    _derive_synthetic_mixtures_validated,
    invalid_synthetic_mixture_ids,
    evaluate_synthetic_boundary_agreement,
    train_temporal_classifier,
    write_temporal_cache,
)


class TemporalFeatureSequenceTests(unittest.TestCase):
    def test_retry_manifest_selects_only_explicit_invalid_mixture_ids(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mixture-manifest.jsonl"
            path.write_text(
                "\n".join([
                    json.dumps({"event": "RUN_STARTED", "requested_pairs": 2}),
                    json.dumps({"mixture_id": "mix-good", "status": "VERIFIED"}),
                    json.dumps({"mixture_id": "mix-bad", "status": "INVALID"}),
                ]) + "\n",
                encoding="utf-8",
            )
            self.assertEqual(invalid_synthetic_mixture_ids(path), {"mix-bad"})

    def test_sequence_retains_ordered_times_and_75_flow_visibility_values(self) -> None:
        timestamps = np.asarray([0.05, 0.15, 0.25], dtype=np.float64)
        flow = np.arange(225, dtype=np.float32).reshape(3, 75)
        visibility = np.ones((3, 75), dtype=np.float32)

        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=timestamps,
            flow=flow,
            visibility=visibility,
        )

        self.assertEqual(sequence.timestamps_seconds.shape, (3,))
        self.assertEqual(sequence.flow.shape, (3, 75))
        self.assertEqual(sequence.visibility.shape, (3, 75))
        np.testing.assert_array_equal(sequence.timestamps_seconds, timestamps)
        np.testing.assert_array_equal(sequence.flow, flow)

    def test_sequence_rejects_non_increasing_timestamps(self) -> None:
        with self.assertRaisesRegex(ValueError, "estritamente crescentes"):
            TemporalFeatureSequence.from_arrays(
                timestamps_seconds=np.asarray([0.0, 0.1, 0.1]),
                flow=np.zeros((3, 75), dtype=np.float32),
                visibility=np.ones((3, 75), dtype=np.float32),
            )

    def test_sequence_rejects_non_finite_or_wrong_width_features(self) -> None:
        with self.assertRaisesRegex(ValueError, "75"):
            TemporalFeatureSequence.from_arrays(
                timestamps_seconds=np.asarray([0.0, 0.1]),
                flow=np.zeros((2, 74), dtype=np.float32),
                visibility=np.ones((2, 74), dtype=np.float32),
            )
        bad_flow = np.zeros((2, 75), dtype=np.float32)
        bad_flow[1, 0] = np.nan
        with self.assertRaisesRegex(ValueError, "finitas"):
            TemporalFeatureSequence.from_arrays(
                timestamps_seconds=np.asarray([0.0, 0.1]),
                flow=bad_flow,
                visibility=np.ones((2, 75), dtype=np.float32),
            )

    def test_missing_landmark_evidence_is_preserved_as_zero_visibility(self) -> None:
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05, 0.15]),
            flow=np.zeros((2, 75), dtype=np.float32),
            visibility=np.zeros((2, 75), dtype=np.float32),
            extraction_status="INSUFFICIENT_EVIDENCE",
        )
        self.assertEqual(sequence.extraction_status, "INSUFFICIENT_EVIDENCE")
        self.assertEqual(float(sequence.visibility.sum()), 0.0)

    def test_temporal_extension_preserves_existing_19_feature_vector_contract(self) -> None:
        flow = np.arange(20 * 75, dtype=np.float32).reshape(20, 75) / 100.0
        visibility = np.ones((20, 75), dtype=np.float32)
        vector = _video_feature_vector(flow, visibility)
        self.assertEqual(vector.shape, (19,))
        self.assertTrue(np.isfinite(vector).all())

    def test_extractor_emits_midpoint_timestamps_and_keeps_legacy_summary(self) -> None:
        extractor = ActivityFeatureExtractor.__new__(ActivityFeatureExtractor)
        extractor.pose_landmarker = object()
        extractor.hand_landmarker = object()
        extractor.mp = object()
        extractor.pose_task = Path("pose.task")
        extractor.hand_task = Path("hand.task")
        points = np.zeros((4, 75, 2), dtype=np.float32)
        points[1:, :, 0] = np.asarray([0.1, 0.2, 0.3], dtype=np.float32)[:, None]
        visible = np.ones((4, 75), dtype=np.float32)
        diagnostics = {"pose_frame_coverage": 1.0}

        with (
            patch("libras_translation.model.activity_detector._decode_video", return_value=(np.zeros((4, 1, 1, 3), dtype=np.uint8), 0.4)),
            patch("libras_translation.model.activity_detector._landmarks_from_frames", return_value=(points, visible, diagnostics.copy())),
            patch("libras_translation.model.activity_detector._sha", return_value="a" * 64),
        ):
            sequence, legacy, result = extractor.extract_temporal(Path("example.mp4"))

        np.testing.assert_allclose(sequence.timestamps_seconds, [0.05, 0.15, 0.25])
        self.assertEqual(sequence.flow.shape, (3, 75))
        self.assertEqual(sequence.visibility.shape, (3, 75))
        self.assertEqual(legacy.shape, (19,))
        self.assertEqual(result["status"], "SUCCESS")

    def test_windows_are_deterministic_and_keep_partial_final_window(self) -> None:
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05, 0.15, 1.05, 1.15, 2.05]),
            flow=np.ones((5, 75), dtype=np.float32),
            visibility=np.ones((5, 75), dtype=np.float32),
        )
        first = build_temporal_windows(sequence, video_duration_seconds=2.25, window_seconds=1.0)
        second = build_temporal_windows(sequence, video_duration_seconds=2.25, window_seconds=1.0)
        self.assertEqual([(w.start_seconds, w.end_seconds) for w in first], [(0.0, 1.0), (1.0, 2.0), (2.0, 2.25)])
        self.assertEqual([(w.start_seconds, w.end_seconds) for w in first], [(w.start_seconds, w.end_seconds) for w in second])
        self.assertAlmostEqual(first[-1].duration_seconds, 0.25)
        self.assertEqual(first[-1].inclusion_status, "INCLUDED")
        self.assertTrue(all(w.features.shape == (19,) for w in first))

    def test_windows_mark_splice_crossing_as_uncertain_and_invalid_offsets_fail(self) -> None:
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05, 0.15, 1.05, 1.15]),
            flow=np.ones((4, 75), dtype=np.float32),
            visibility=np.ones((4, 75), dtype=np.float32),
        )
        windows = build_temporal_windows(
            sequence, video_duration_seconds=2.0, window_seconds=1.0,
            splice_offsets_seconds=(0.5,),
        )
        self.assertEqual(windows[0].boundary_status, "MIXED_OR_UNCERTAIN")
        self.assertEqual(windows[0].inclusion_status, "EXCLUDED_BOUNDARY")
        with self.assertRaisesRegex(ValueError, "splice"):
            build_temporal_windows(sequence, video_duration_seconds=2.0, splice_offsets_seconds=(3.0,))

    def test_empty_or_missing_sequence_windows_remain_insufficient(self) -> None:
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05]),
            flow=np.zeros((1, 75), dtype=np.float32),
            visibility=np.zeros((1, 75), dtype=np.float32),
            extraction_status="INSUFFICIENT_EVIDENCE",
        )
        windows = build_temporal_windows(sequence, video_duration_seconds=0.5, window_seconds=1.0)
        self.assertIsNone(windows[0].features)
        self.assertEqual(windows[0].inclusion_status, "INSUFFICIENT_EVIDENCE")

    def test_cache_key_invalidation_and_provenance_are_explicit(self) -> None:
        base = dict(parent_sha256="a" * 64, partition="train", pose_sha256="b" * 64, hand_sha256="c" * 64, sample_fps=10.0)
        key = temporal_cache_key(**base)
        self.assertNotEqual(key, temporal_cache_key(**{**base, "partition": "test"}))
        self.assertNotEqual(key, temporal_cache_key(**{**base, "pose_sha256": "d" * 64}))
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05]), flow=np.ones((1, 75)), visibility=np.ones((1, 75)),
        )
        provenance = {"source_id": "source-1", "partition": "train", "split_group": "group-1", "reliability": "PRELIMINARY"}
        with tempfile.TemporaryDirectory() as directory:
            path = write_temporal_cache(
                Path(directory), key=key, sequence=sequence, provenance=provenance, duration_seconds=1.25,
            )
            restored, restored_provenance = read_temporal_cache(path, expected_provenance=provenance)
            np.testing.assert_array_equal(restored.flow, sequence.flow)
            self.assertEqual(restored_provenance, provenance)
            self.assertEqual(json.loads(path.read_text(encoding="utf-8"))["duration_seconds"], 1.25)
            with self.assertRaises(FileExistsError):
                write_temporal_cache(Path(directory), key=key, sequence=sequence, provenance=provenance)
            with self.assertRaisesRegex(ValueError, "proveniência"):
                read_temporal_cache(path, expected_provenance={"partition": "test"})

    def test_inventory_extraction_records_frozen_provenance_and_reuses_cache(self) -> None:
        import pandas as pd

        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05]), flow=np.ones((1, 75)), visibility=np.ones((1, 75)),
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source_path = root / "data" / "raw" / "parent.mp4"
            source_path.parent.mkdir(parents=True)
            source_path.write_bytes(b"unchanged-test-parent")
            import hashlib

            source_sha = hashlib.sha256(source_path.read_bytes()).hexdigest()
            inventory_path = root / "inventory.csv"
            pd.DataFrame([{
                "source_dataset": "fixture", "source_id": "p1", "source_label": "label",
                "path": str(source_path), "sha256": source_sha, "partition": "train",
                "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "PRELIMINARY",
                "split_group": "fixture:signer1", "file_status": "PRESENT", "split_status": "INCLUDED",
            }]).to_csv(inventory_path, index=False)

            class FakeExtractor:
                def __init__(self, app_root):
                    pass

                def __enter__(self):
                    return self

                def __exit__(self, *args):
                    return False

                def extract_temporal(self, path):
                    return sequence, np.ones(19, dtype=np.float32), {"duration_seconds": 1.0}

            real_sha = hashlib.sha256

            def fake_sha(path):
                path = Path(path)
                if path == source_path:
                    return source_sha
                return "a" * 64 if path.name.startswith("mediapipe-pose") else "b" * 64

            with (
                patch("libras_translation.model.activity_detector.ActivityFeatureExtractor", FakeExtractor),
                patch("libras_translation.model.activity_detector._sha", side_effect=fake_sha),
            ):
                first = extract_temporal_inventory(inventory_path, root, run_id="first")
                cache_file = next((root / "data" / "processed" / "signing-activity-temporal" / "feature-cache").glob("*.json"))
                legacy_payload = json.loads(cache_file.read_text(encoding="utf-8"))
                legacy_payload.pop("duration_seconds", None)
                cache_file.write_text(json.dumps(legacy_payload), encoding="utf-8")
                with patch("libras_translation.model.temporal_activity._probe_media", return_value={"duration_seconds": 1.0}):
                    second = extract_temporal_inventory(inventory_path, root, run_id="second")

            self.assertEqual(first["summary"]["success_count"], 1)
            self.assertEqual(second["summary"]["cache_hits"], 1)
            cached_manifest = pd.read_csv(second["sequences"])
            self.assertEqual(float(cached_manifest.loc[0, "duration_seconds"]), 1.0)
            manifest = pd.read_csv(first["sequences"])
            self.assertEqual(manifest.loc[0, "partition"], "train")
            self.assertEqual(manifest.loc[0, "split_group"], "fixture:signer1")
            self.assertEqual(source_path.read_bytes(), b"unchanged-test-parent")

    def test_host_inventory_windows_path_maps_only_inside_raw_mount(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw_video = root / "data" / "raw" / "minds-libras-raw" / "videos" / "example.mp4"
            raw_video.parent.mkdir(parents=True)
            raw_video.write_bytes(b"raw")
            mapped = resolve_inventory_video_path(
                r"C:\Users\researcher\project\app\data\raw\minds-libras-raw\videos\example.mp4",
                root,
            )
            self.assertEqual(mapped, raw_video.resolve())
            with self.assertRaisesRegex(ValueError, "caminho do inventário"):
                resolve_inventory_video_path(str(root / "unrelated" / "example.mp4"), root)

    def test_window_table_inherits_parent_label_partition_group_and_reliability(self) -> None:
        import pandas as pd

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            parent_sha = "d" * 64
            provenance = {
                "source_dataset": "minds-libras-raw", "source_id": "positive-1",
                "source_label": "isolated_sign", "parent_sha256": parent_sha,
                "partition": "train", "supervision_role": "PRELIMINARY_POSITIVE",
                "evidence_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
                "split_group": "minds:signer-1",
            }
            cache = write_temporal_cache(
                root / "cache", key="e" * 64,
                sequence=TemporalFeatureSequence.from_arrays(
                    timestamps_seconds=np.asarray([0.05, 1.05]),
                    flow=np.ones((2, 75)), visibility=np.ones((2, 75)),
                ),
                provenance=provenance,
            )
            manifest = root / "sequences.csv"
            pd.DataFrame([{
                **provenance, "cache_path": str(cache), "extraction_status": "SUCCESS",
                "duration_seconds": 1.25,
            }]).to_csv(manifest, index=False)
            output = root / "windows.csv"
            summary = prepare_temporal_window_table(manifest, output, window_seconds=1.0)
            windows = pd.read_csv(output)
        self.assertEqual(summary["window_rows"], 2)
        self.assertEqual(windows.loc[0, "weak_video_label"], "SIGN_ACTIVITY_PRELIMINARY")
        self.assertTrue(windows.partition.eq("train").all())
        self.assertTrue(windows.split_group.eq("minds:signer-1").all())
        self.assertTrue(windows.label_reliability.eq("SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE").all())
        self.assertEqual(float(windows.iloc[-1].window_duration_seconds), 0.25)

    def test_prediction_intervals_keep_raw_probability_and_abstain_on_missing_or_mixed_windows(self) -> None:
        class FakeClassifier:
            classes_ = np.asarray(["INACTIVE", "SIGN_ACTIVITY_PRELIMINARY"])

            def predict_proba(self, values):
                return np.asarray([[0.2, 0.8] for _ in values])

        windows = [
            TemporalWindow(0.0, 1.0, np.ones(19), 1.0),
            TemporalWindow(1.0, 2.0, None, 1.0, "UNKNOWN", "INSUFFICIENT_EVIDENCE"),
            TemporalWindow(2.0, 3.0, np.ones(19), 1.0, "MIXED_OR_UNCERTAIN", "EXCLUDED_BOUNDARY"),
        ]
        intervals = predict_temporal_windows(
            windows, FakeClassifier(), positive_class="SIGN_ACTIVITY_PRELIMINARY",
            candidate_threshold=0.5, abstention_margin=0.1,
        )
        self.assertEqual(intervals[0]["prediction_status"], "CANDIDATE_ACTIVITY")
        self.assertEqual(intervals[0]["probability_status"], "UNCALIBRATED")
        self.assertEqual(intervals[1]["prediction_status"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(intervals[2]["prediction_status"], "ABSTAINED")
        record = temporal_assessment_record(
            input_path=Path("video.mp4"), input_sha256="a" * 64, duration_seconds=3.0,
            artifact_id="temporal-test", artifact_sha256="b" * 64,
            model_status="EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            feature_schema="temporal-landmark-flow-v1", intervals=intervals,
        )
        self.assertEqual(record["schema_version"], "temporal-assessment.v1")
        self.assertEqual(record["evidence_summary"]["ABSTAINED"], 1)
        self.assertEqual(record["readiness_effect"], "SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO")

    def test_model_abstention_does_not_publish_a_decisional_probability(self) -> None:
        class UncertainClassifier:
            classes_ = np.asarray(["INACTIVE", "SIGN_ACTIVITY_PRELIMINARY"])

            def predict_proba(self, values):
                return np.asarray([[0.45, 0.55] for _ in values])

        intervals = predict_temporal_windows(
            [TemporalWindow(0.0, 1.0, np.ones(19), 1.0)], UncertainClassifier(),
            positive_class="SIGN_ACTIVITY_PRELIMINARY", candidate_threshold=0.5, abstention_margin=0.2,
        )
        self.assertEqual(intervals[0]["prediction_status"], "ABSTAINED")
        self.assertEqual(intervals[0]["activity_probability"], None)
        self.assertEqual(intervals[0]["probability_status"], "UNAVAILABLE")
        self.assertAlmostEqual(intervals[0]["confidence_margin_uncalibrated"], 0.1)
        record = temporal_assessment_record(
            input_path=Path("video.mp4"), input_sha256="a" * 64, duration_seconds=1.0,
            artifact_id="temporal-test", artifact_sha256="b" * 64,
            model_status="EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            feature_schema="temporal-landmark-flow-v1", intervals=intervals,
        )
        self.assertEqual(record["evidence_summary"]["ABSTAINED"], 1)

    def test_temporal_assessment_rejects_out_of_order_and_out_of_bounds_intervals(self) -> None:
        base = dict(
            input_path=Path("video.mp4"), input_sha256="a" * 64, duration_seconds=2.0,
            artifact_id="m", artifact_sha256=None, model_status="EXPERIMENTAL",
            feature_schema="v1",
        )
        invalid = [{"start_seconds": 1.0, "end_seconds": 2.1, "prediction_status": "CANDIDATE_ACTIVITY", "probability_status": "UNCALIBRATED", "activity_probability": 0.7}]
        with self.assertRaisesRegex(ValueError, "intervalo temporal"):
            temporal_assessment_record(**base, intervals=invalid)
        overlapping = [
            {"start_seconds": 0.0, "end_seconds": 1.5, "prediction_status": "CANDIDATE_ACTIVITY", "probability_status": "UNCALIBRATED", "activity_probability": 0.7},
            {"start_seconds": 1.0, "end_seconds": 2.0, "prediction_status": "CANDIDATE_INACTIVE", "probability_status": "UNCALIBRATED", "activity_probability": 0.2},
        ]
        with self.assertRaisesRegex(ValueError, "intervalo temporal"):
            temporal_assessment_record(**base, intervals=overlapping)

    def test_missing_temporal_model_returns_unavailable_evidence_for_each_video(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            video = root / "clip.mp4"
            video.write_bytes(b"video-fixture")
            results = assess_temporal_paths([video], root, root / "missing.joblib")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["model"]["status"], "UNAVAILABLE")
        self.assertEqual(results[0]["intervals"], [])
        self.assertEqual(results[0]["readiness_effect"], "SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO")

    def test_inference_preserves_pose_failure_as_insufficient_interval(self) -> None:
        class FakeClassifier:
            classes_ = np.asarray(["HMDB_WEAK_NEGATIVE_CANDIDATE", "SIGN_ACTIVITY_PRELIMINARY"])

            def predict_proba(self, values):
                return np.asarray([[0.1, 0.9]])

        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray([0.05]), flow=np.zeros((1, 75)),
            visibility=np.zeros((1, 75)), extraction_status="INSUFFICIENT_EVIDENCE",
        )

        class FakeExtractor:
            def __init__(self, app_root):
                pass

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def extract_temporal(self, path):
                return sequence, np.zeros(19), {"duration_seconds": 0.5, "input_sha256": "a" * 64}

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            video = root / "clip.mp4"
            video.write_bytes(b"fixture")
            metadata = {
                "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
                "window_seconds_candidate": 1.0,
                "candidate_activity_threshold_validation_weak_parent_labels": 0.5,
                "candidate_abstention_margin_validation_weak_labels": 0.1,
                "feature_schema_version": "temporal-landmark-flow-v1",
            }
            with (
                patch("libras_translation.model.temporal_activity.load_temporal_model", return_value=(FakeClassifier(), metadata, root / "model.joblib")),
                patch("libras_translation.model.activity_detector.ActivityFeatureExtractor", FakeExtractor),
                patch("libras_translation.model.activity_detector._sha", return_value="b" * 64),
            ):
                result = assess_temporal_paths([video], root, root / "model.joblib")[0]
        self.assertEqual(result["intervals"][0]["prediction_status"], "INSUFFICIENT_EVIDENCE")
        self.assertIsNone(result["intervals"][0]["activity_probability"])
        self.assertEqual(result["evidence_summary"]["INSUFFICIENT_EVIDENCE"], 1)

    def test_training_saves_distinct_experimental_model_and_keeps_weak_label_limits(self) -> None:
        import pandas as pd

        rows = []
        baseline_rows = []
        rng = np.random.default_rng(30)
        for partition in ("train", "validation", "test"):
            for role, label, center in (
                ("PRELIMINARY_POSITIVE", "SIGN_ACTIVITY_PRELIMINARY", 1.0),
                ("WEAK_NEGATIVE_CANDIDATE", "HMDB_WEAK_NEGATIVE_CANDIDATE", -1.0),
            ):
                for parent_index in range(2):
                    source_id = f"{partition}-{role}-{parent_index}"
                    for window_index in range(2):
                        vector = rng.normal(center, 0.05, size=19).tolist()
                        parent_sha = f"{partition}-{role}-{parent_index}"
                        rows.append({
                            "source_dataset": "fixture", "source_id": source_id,
                            "parent_sha256": parent_sha,
                            "partition": partition, "supervision_role": role,
                            "evidence_reliability": "PRELIMINARY" if role == "PRELIMINARY_POSITIVE" else "WEAK",
                            "split_group": f"{partition}:{source_id}", "weak_video_label": label,
                            "inclusion_status": "INCLUDED", "feature_json": json.dumps(vector),
                            "window_seconds_candidate": 1.0,
                        })
                        if partition == "test" and window_index == 0:
                            baseline_rows.append({
                                "source_dataset": "fixture", "source_id": source_id,
                                "sha256": parent_sha, "source_label": role, "partition": "test",
                                "feature_status": "SUCCESS", "feature_json": json.dumps(vector),
                            })
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            window_csv = root / "windows.csv"
            pd.DataFrame(rows).to_csv(window_csv, index=False)
            baseline = root / "model" / "signing-activity-experimental-baseline.joblib"
            baseline.parent.mkdir(parents=True)
            baseline.write_bytes(b"frozen-baseline-fixture")
            baseline_before = baseline.read_bytes()
            baseline_csv = root / "baseline-features.csv"
            pd.DataFrame(baseline_rows).to_csv(baseline_csv, index=False)

            class FakeBaseline:
                classes_ = np.asarray(["HMDB_WEAK_NEGATIVE_CANDIDATE", "SIGN_ACTIVITY_PRELIMINARY"])

                def predict_proba(self, values):
                    positive = (values[:, 0] > 0).astype(np.float64) * 0.8 + 0.1
                    return np.column_stack([1.0 - positive, positive])

                def predict(self, values):
                    probabilities = self.predict_proba(values)
                    return self.classes_[np.argmax(probabilities, axis=1)]

            with patch(
                "libras_translation.model.activity_detector.load_activity_model",
                return_value=(FakeBaseline(), {"model_version": "feature011-baseline-fixture"}, baseline),
            ):
                result = train_temporal_classifier(
                    window_csv, root, run_id="fixture-run",
                    baseline_feature_csv=baseline_csv, baseline_artifact=baseline,
                )
            self.assertTrue(result["model"].is_file())
            self.assertEqual(result["summary"]["status"], "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED")
            self.assertEqual(result["summary"]["expert_reference_false_positive_rate"], "NOT_ESTIMABLE_NO_SPECIALIST_REFERENCES")
            self.assertEqual(result["summary"]["expert_reference_false_negative_rate"], "NOT_ESTIMABLE_NO_SPECIALIST_REFERENCES")
            self.assertEqual(result["summary"]["readiness_score"], "NOT_IMPLEMENTED_NOT_VALIDATED")
            source_metrics = result["summary"]["held_out_test_metrics_by_source_reliability"]
            self.assertIn("fixture|PRELIMINARY_POSITIVE|PRELIMINARY", source_metrics)
            self.assertEqual(source_metrics["fixture|PRELIMINARY_POSITIVE|PRELIMINARY"]["parents"], 2)
            self.assertIn("weak_label_false_positive_candidates", source_metrics["fixture|WEAK_NEGATIVE_CANDIDATE|WEAK"])
            self.assertIn("preliminary_positive_false_negative_candidates", source_metrics["fixture|PRELIMINARY_POSITIVE|PRELIMINARY"])
            self.assertEqual(sum(group["parents"] for group in result["summary"]["held_out_test_metrics_by_group"].values()), 4)
            self.assertIn("weak_label_false_positive_candidates", result["summary"])
            self.assertIn("preliminary_positive_false_negative_candidates", result["summary"])
            self.assertTrue(result["summary"]["abstention_curve_validation_weak_windows"])
            self.assertEqual(result["summary"]["feature011_baseline_comparison"]["matched_test_parents"], 4)
            self.assertEqual(result["summary"]["feature011_baseline_comparison"]["baseline_model_sha256_before"], result["summary"]["feature011_baseline_comparison"]["baseline_model_sha256_after"])
            self.assertEqual(result["summary"]["feature011_baseline_comparison"]["comparison_status"], "PAIRED_HELD_OUT_WEAK_LABEL_CONDITIONAL_NOT_SCIENTIFICALLY_VALIDATED")
            self.assertEqual(baseline.read_bytes(), baseline_before)

    def test_training_rejects_cross_partition_parent_or_group_leakage(self) -> None:
        import pandas as pd

        rows = []
        for partition in ("train", "validation", "test"):
            for role, label in (("PRELIMINARY_POSITIVE", "SIGN_ACTIVITY_PRELIMINARY"), ("WEAK_NEGATIVE_CANDIDATE", "HMDB_WEAK_NEGATIVE_CANDIDATE")):
                rows.append({
                    "source_dataset": "fixture", "source_id": f"{partition}-{role}",
                    "parent_sha256": f"sha-{partition}-{role}", "partition": partition,
                    "supervision_role": role, "evidence_reliability": "WEAK",
                    "split_group": "leaked-group" if role == "PRELIMINARY_POSITIVE" and partition in {"train", "test"} else f"{partition}-{role}",
                    "weak_video_label": label, "inclusion_status": "INCLUDED",
                    "feature_json": json.dumps(np.zeros(19).tolist()), "window_seconds_candidate": 1.0,
                })
        with tempfile.TemporaryDirectory() as directory:
            window_csv = Path(directory) / "windows.csv"
            pd.DataFrame(rows).to_csv(window_csv, index=False)
            with self.assertRaisesRegex(ValueError, "grupos ou fingerprints"):
                train_temporal_classifier(window_csv, Path(directory), run_id="leak-test")

    def test_synthetic_pair_selection_is_partition_local_balanced_and_does_not_reuse_parents(self) -> None:
        import pandas as pd

        rows = []
        serial = 0
        for partition in ("train", "validation", "test"):
            for index in range(3):
                serial += 1
                rows.append({
                    "source_dataset": "minds-libras-raw", "source_id": f"p-{partition}-{index}",
                    "source_label": "isolated_sign", "path": f"positive-{serial}.mp4", "sha256": f"sha-p-{serial}",
                    "partition": partition, "supervision_role": "PRELIMINARY_POSITIVE",
                    "evidence_reliability": "PRELIMINARY", "split_group": f"signer-{index}",
                    "file_status": "PRESENT", "split_status": "INCLUDED",
                })
            for index, action in enumerate(("walk", "run", "wave")):
                serial += 1
                rows.append({
                    "source_dataset": "HMDB51", "source_id": f"n-{partition}-{index}",
                    "source_label": action, "path": f"negative-{serial}.mp4", "sha256": f"sha-n-{serial}",
                    "partition": partition, "supervision_role": "WEAK_NEGATIVE_CANDIDATE",
                    "evidence_reliability": "WEAK", "split_group": f"hmdb-{action}",
                    "file_status": "PRESENT", "split_status": "INCLUDED",
                })
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "inventory.csv"
            pd.DataFrame(rows).to_csv(inventory, index=False)
            first = select_synthetic_mixture_pairs(inventory)
            second = select_synthetic_mixture_pairs(inventory)
        self.assertEqual(first, second)
        self.assertEqual(len(first), 9)
        parent_hashes = [parent["parent_sha256"] for pair in first for parent in pair["parents"]]
        self.assertEqual(len(parent_hashes), len(set(parent_hashes)))
        self.assertTrue(all(len({parent["partition"] for parent in pair["parents"]}) == 1 for pair in first))
        self.assertEqual({pair["partition"] for pair in first}, {"train", "validation", "test"})
        self.assertEqual([pair["parents"][0]["supervision_role"] for pair in first[:2]], ["PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"])

    def test_synthetic_derivation_refuses_host_execution(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(RuntimeError, "container video-processing"):
                derive_synthetic_mixtures(Path(directory) / "inventory.csv", Path(directory), run_id="run")
            with patch("pathlib.Path.cwd", return_value=Path("/workspace/app")):
                with self.assertRaisesRegex(RuntimeError, "app_root precisa ser exatamente /workspace/app"):
                    derive_synthetic_mixtures(Path(directory) / "inventory.csv", Path(directory), run_id="run")

    def test_synthetic_boundary_agreement_is_descriptive_and_not_sign_ground_truth(self) -> None:
        result = evaluate_synthetic_boundary_agreement(
            [{"status": "VERIFIED", "mixture_id": "mix-a", "derivative_sha256": "abc", "splice_offsets_seconds": [10.0]}],
            [{"input_sha256": "abc", "intervals": [
                {"start_seconds": 0.0, "end_seconds": 10.0, "prediction_status": "CANDIDATE_ACTIVITY"},
                {"start_seconds": 10.0, "end_seconds": 20.0, "prediction_status": "CANDIDATE_INACTIVE"},
            ]}],
            tolerance_seconds=0.2,
        )
        self.assertEqual(result["status"], "DESCRIPTIVE_SYNTHETIC_BOUNDARY_DIAGNOSTIC")
        self.assertEqual(result["candidate_edge_agreement_rate"], 1.0)
        self.assertEqual(result["tolerance_validation_status"], "NOT_SCIENTIFICALLY_VALIDATED")
        self.assertIn("não são anotações", result["interpretation_limit"])
        self.assertIn("grade fixa de janelas", result["interpretation_limit"])

    def test_synthetic_manifest_records_enriched_parents_commands_and_incremental_status(self) -> None:
        import hashlib
        import pandas as pd
        from types import SimpleNamespace

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw_root = root / "data" / "raw"
            raw_root.mkdir(parents=True)
            positive, negative = raw_root / "positive.mp4", raw_root / "negative.avi"
            positive.write_bytes(b"positive")
            negative.write_bytes(b"negative")
            positive_sha = hashlib.sha256(positive.read_bytes()).hexdigest()
            negative_sha = hashlib.sha256(negative.read_bytes()).hexdigest()
            pair = {
                "mixture_id": "mix-fixture", "partition": "train",
                "parents": [
                    {"ordinal": 0, "source_dataset": "minds", "source_id": "p", "source_label": "isolated", "source_path": str(positive), "parent_sha256": positive_sha, "partition": "train", "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "PRELIMINARY", "split_group": "signer-1"},
                    {"ordinal": 1, "source_dataset": "HMDB51", "source_id": "n", "source_label": "walk", "source_path": str(negative), "parent_sha256": negative_sha, "partition": "train", "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "evidence_reliability": "WEAK", "split_group": "hmdb:walk"},
                ],
            }
            pd.DataFrame([{
                "source_dataset": parent["source_dataset"], "source_id": parent["source_id"],
                "source_label": parent["source_label"], "path": parent["source_path"],
                "sha256": parent["parent_sha256"], "partition": parent["partition"],
                "supervision_role": parent["supervision_role"], "evidence_reliability": parent["evidence_reliability"],
                "split_group": parent["split_group"], "file_status": "PRESENT", "split_status": "INCLUDED",
            } for parent in pair["parents"]]).to_csv(root / "inventory.csv", index=False)

            def fake_sha(path):
                path = Path(path)
                if path == positive:
                    return positive_sha
                if path == negative:
                    return negative_sha
                return "f" * 64

            def fake_probe(path):
                path = Path(path)
                if path.name.endswith("partial.mp4"):
                    frames, duration = "20", 2.0
                elif path.name.startswith("segment-"):
                    frames, duration = "10", 1.0
                else:
                    frames, duration = "10", 1.0
                return {"duration_seconds": duration, "video_stream": {"codec_type": "video", "nb_frames": frames, "avg_frame_rate": "10/1"}, "format": {}}

            def fake_run(command, **kwargs):
                if command[0] == "ffmpeg" and "-version" in command:
                    return SimpleNamespace(stdout="ffmpeg version fixture\n")
                if command[0] == "ffprobe" and "-version" in command:
                    return SimpleNamespace(stdout="ffprobe version fixture\n")
                if command[0] == "ffmpeg":
                    Path(command[-1]).write_bytes(b"video-derivative-fixture")
                return SimpleNamespace(stdout="", stderr="")

            with (
                patch("pathlib.Path.cwd", return_value=Path("/workspace/app")),
                patch("libras_translation.model.temporal_activity.select_synthetic_mixture_pairs", return_value=[pair]),
                patch("libras_translation.model.activity_detector._sha", side_effect=fake_sha),
                patch("libras_translation.model.temporal_activity._probe_media", side_effect=fake_probe),
                patch("libras_translation.model.temporal_activity.subprocess.run", side_effect=fake_run),
            ):
                result = _derive_synthetic_mixtures_validated(root / "inventory.csv", root, run_id="fixture-run")

            lines = [json.loads(line) for line in Path(result["manifest"]).read_text(encoding="utf-8").splitlines()]
            mixture = next(line for line in lines if line.get("mixture_id") == "mix-fixture")
            self.assertEqual(result["verified_count"], 1)
            self.assertEqual(mixture["status"], "VERIFIED")
            self.assertEqual(mixture["parents"][0]["sha256_before"], positive_sha)
            self.assertEqual(mixture["parents"][1]["sha256_after"], negative_sha)
            self.assertEqual(mixture["parents"][1]["output_start_seconds"], 1.0)
            self.assertEqual(len(mixture["commands"]["segments"]), 2)
            self.assertEqual(mixture["nominal_frame_tolerance_seconds"], 0.1)
            self.assertIn("decoded_duration_consistency_deviation_seconds", mixture)
            self.assertIn("command_record_note", mixture)
            self.assertEqual([parent["preflight_status"] for parent in mixture["parents"]], ["VERIFIED", "VERIFIED"])
            self.assertEqual(mixture["raw_source_integrity"]["p"], "UNCHANGED")

    def test_synthetic_invalid_partial_is_manifested_and_not_promoted(self) -> None:
        import hashlib
        import pandas as pd
        from types import SimpleNamespace

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            raw_root = root / "data" / "raw"
            raw_root.mkdir(parents=True)
            positive, negative = raw_root / "positive.mp4", raw_root / "negative.avi"
            positive.write_bytes(b"positive")
            negative.write_bytes(b"negative")
            psha = hashlib.sha256(positive.read_bytes()).hexdigest()
            nsha = hashlib.sha256(negative.read_bytes()).hexdigest()
            pair = {"mixture_id": "mix-invalid", "partition": "train", "parents": [
                {"ordinal": 0, "source_dataset": "minds", "source_id": "p", "source_label": "isolated", "source_path": str(positive), "parent_sha256": psha, "partition": "train", "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "PRELIMINARY", "split_group": "signer-1"},
                {"ordinal": 1, "source_dataset": "HMDB51", "source_id": "n", "source_label": "walk", "source_path": str(negative), "parent_sha256": nsha, "partition": "train", "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "evidence_reliability": "WEAK", "split_group": "hmdb:walk"},
            ]}
            pd.DataFrame([{
                "source_dataset": parent["source_dataset"], "source_id": parent["source_id"],
                "source_label": parent["source_label"], "path": parent["source_path"],
                "sha256": parent["parent_sha256"], "partition": parent["partition"],
                "supervision_role": parent["supervision_role"], "evidence_reliability": parent["evidence_reliability"],
                "split_group": parent["split_group"], "file_status": "PRESENT", "split_status": "INCLUDED",
            } for parent in pair["parents"]]).to_csv(root / "inventory.csv", index=False)

            def fake_sha(path):
                path = Path(path)
                return psha if path == positive else nsha if path == negative else "f" * 64

            def fake_probe(path):
                path = Path(path)
                frames = "19" if path.name.endswith("partial.mp4") else "10"
                duration = float(frames) / 10.0
                return {"duration_seconds": duration, "video_stream": {"codec_type": "video", "nb_frames": frames}, "format": {}}

            def fake_run(command, **kwargs):
                if "-version" in command:
                    return SimpleNamespace(stdout=f"{command[0]} version fixture\n")
                Path(command[-1]).write_bytes(b"partial-output")
                return SimpleNamespace(stdout="", stderr="")

            with (
                patch("pathlib.Path.cwd", return_value=Path("/workspace/app")),
                patch("libras_translation.model.temporal_activity.select_synthetic_mixture_pairs", return_value=[pair]),
                patch("libras_translation.model.activity_detector._sha", side_effect=fake_sha),
                patch("libras_translation.model.temporal_activity._probe_media", side_effect=fake_probe),
                patch("libras_translation.model.temporal_activity.subprocess.run", side_effect=fake_run),
            ):
                result = _derive_synthetic_mixtures_validated(root / "inventory.csv", root, run_id="invalid-run")
            lines = [json.loads(line) for line in Path(result["manifest"]).read_text(encoding="utf-8").splitlines()]
            record = next(line for line in lines if line.get("mixture_id") == "mix-invalid")
            self.assertEqual(result["invalid_count"], 1)
            self.assertEqual(record["status"], "INVALID")
            self.assertEqual(record["failure_stage"], "VALIDATE_OUTPUT")
            self.assertEqual(record["partial_artifact"]["status"], "INVALID_NOT_FOR_TRAINING")
            self.assertFalse((Path(result["output_root"]) / "mix-invalid.mp4").exists())
            self.assertTrue(any(line.get("event") == "RUN_STARTED" for line in lines))

            def first_parent_fingerprint_mismatch(path):
                path = Path(path)
                if path == positive:
                    return "0" * 64
                return fake_sha(path)

            with (
                patch("libras_translation.model.temporal_activity.select_synthetic_mixture_pairs", return_value=[pair]),
                patch("libras_translation.model.activity_detector._sha", side_effect=first_parent_fingerprint_mismatch),
                patch("libras_translation.model.temporal_activity._probe_media", side_effect=fake_probe),
                patch("libras_translation.model.temporal_activity.subprocess.run", side_effect=fake_run),
            ):
                preflight_result = _derive_synthetic_mixtures_validated(root / "inventory.csv", root, run_id="preflight-invalid")
            preflight_lines = [json.loads(line) for line in Path(preflight_result["manifest"]).read_text(encoding="utf-8").splitlines()]
            preflight_record = next(line for line in preflight_lines if line.get("mixture_id") == "mix-invalid")
            self.assertEqual([parent["source_id"] for parent in preflight_record["parents"]], ["p", "n"])
            self.assertEqual([parent["preflight_status"] for parent in preflight_record["parents"]], ["FAILED", "NOT_REACHED"])
            self.assertEqual(preflight_record["raw_source_integrity"]["p"], "UNCHANGED")
            self.assertEqual(preflight_record["raw_source_integrity"]["n"], "NOT_RECHECKED:PRECHECK_NOT_COMPLETED")

            with patch("libras_translation.model.temporal_activity.subprocess.run", side_effect=RuntimeError("ffmpeg indisponível")):
                with self.assertRaisesRegex(RuntimeError, "ffmpeg indisponível"):
                    _derive_synthetic_mixtures_validated(root / "inventory.csv", root, run_id="version-failed")
            version_manifest = Path(result["output_root"]).parent.parent / "version-failed" / "synthetic-mixtures" / "mixture-manifest.jsonl"
            version_lines = [json.loads(line) for line in version_manifest.read_text(encoding="utf-8").splitlines()]
            self.assertEqual([line["event"] for line in version_lines], ["RUN_STARTED", "RUN_FAILED"])
            self.assertEqual(version_lines[-1]["failure_stage"], "TOOL_VERSION_DISCOVERY")


if __name__ == "__main__":
    unittest.main()
