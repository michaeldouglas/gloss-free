from __future__ import annotations

import csv
import json
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
from pathlib import Path

from libras_translation.model.libras_identification import (
    EvolvedTemporalLibrasModel,
    LibrasContentHead,
    NEGATIVE_LABEL,
    POSITIVE_LABEL,
    evaluate_positive_source_holdout,
    train_libras_content_head,
    _parent_sample_weights,
)


class LibrasContentHeadTests(unittest.TestCase):
    def test_source_balanced_weights_give_each_source_equal_role_mass(self) -> None:
        import pandas as pd

        rows = []
        for source, count in (("v-librasil-raw", 2), ("minds-libras-raw", 1)):
            for parent in range(count):
                for window in range(parent + 1):
                    rows.append({
                        "source_dataset": source,
                        "source_id": f"{source}-{parent}",
                        "supervision_role": "PRELIMINARY_POSITIVE",
                    })
        table = pd.DataFrame(rows)
        weights = _parent_sample_weights(table, source_balanced_by_dataset=True)
        totals = pd.DataFrame({"source_dataset": table.source_dataset, "weight": weights}).groupby(
            "source_dataset"
        ).weight.sum()
        self.assertAlmostEqual(float(totals["v-librasil-raw"]), float(totals["minds-libras-raw"]))

    def test_trains_versioned_head_with_group_disjoint_frozen_partitions(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            inventory = root / "training-inventory.csv"
            windows = root / "windows.csv"
            inventory_rows = []
            window_rows = []
            for partition in ("train", "validation", "test"):
                for target_index, (source, role, reliability, target) in enumerate((
                    ("v-librasil-raw", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", POSITIVE_LABEL),
                    ("minds-libras-raw", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", POSITIVE_LABEL),
                    ("HMDB51", "WEAK_NEGATIVE_CANDIDATE", "WEAK_NEGATIVE_CANDIDATE", NEGATIVE_LABEL),
                    ("ipn-hand-raw", "WEAK_NEGATIVE_CANDIDATE", "IPN_HAND_HCI_GESTURE_OR_BACKGROUND_WEAK_CANDIDATE", NEGATIVE_LABEL),
                )):
                    for replicate in range(2):
                        source_id = f"{partition}-{target_index}-{replicate}.mp4"
                        digest = f"{len(inventory_rows) + 1:064x}"
                        group = f"{source}:{partition}:{target_index}:{replicate}"
                        inventory_rows.append({
                            "source_dataset": source, "source_id": source_id, "sha256": digest,
                            "partition": partition, "supervision_role": role,
                            "evidence_reliability": reliability, "split_group": group,
                            "target_label": target,
                        })
                        for window in range(2):
                            values = [float(target_index)] * 19
                            if target == POSITIVE_LABEL:
                                values[0] += float(replicate + window + 1)
                            window_rows.append({
                                "source_dataset": source, "source_id": source_id,
                                "parent_sha256": digest, "partition": partition,
                                "split_group": group, "supervision_role": role,
                                "evidence_reliability": reliability, "inclusion_status": "INCLUDED",
                                "feature_json": json.dumps(values),
                            })
            with inventory.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=inventory_rows[0].keys())
                writer.writeheader()
                writer.writerows(inventory_rows)
            with windows.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=window_rows[0].keys())
                writer.writeheader()
                writer.writerows(window_rows)
            result = train_libras_content_head(
                window_csv=windows, training_inventory_csv=inventory,
                output_dir=root / "run", model_dir=root / "model", run_id="unit",
                negative_label="WEAK_NON_SIGN_GESTURE_SOURCE_CANDIDATE",
            )
            self.assertEqual(result["status"], "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED")
            self.assertEqual(result["positive_label"], POSITIVE_LABEL)
            self.assertEqual(result["negative_label"], "WEAK_NON_SIGN_GESTURE_SOURCE_CANDIDATE")
            self.assertEqual(result["training_parent_video_counts_by_source"], {
                "HMDB51": 6, "ipn-hand-raw": 6, "minds-libras-raw": 6, "v-librasil-raw": 6,
            })
            self.assertTrue(Path(result["weights_path"]).is_file())
            self.assertTrue((root / "run" / "test-parent-predictions.csv").is_file())
            self.assertEqual(sum(result["test_parent_counts_by_target_label"].values()), 8)
            self.assertIn("test_parent_balanced_accuracy_against_weak_source_labels", result)
            self.assertEqual(
                result["test_metric_status"],
                "CONDITIONAL_ON_PRELIMINARY_POSITIVE_AND_WEAK_NEGATIVE_SOURCE_LABELS_NOT_SCIENTIFIC_VALIDATION",
            )
            balanced_result = train_libras_content_head(
                window_csv=windows, training_inventory_csv=inventory,
                output_dir=root / "run-source-balanced", model_dir=root / "model",
                run_id="unit-source-balanced", source_balanced_by_dataset=True,
                negative_label="WEAK_NON_SIGN_GESTURE_SOURCE_CANDIDATE",
            )
            self.assertEqual(
                balanced_result["source_weighting_policy"],
                "EQUAL_TOTAL_PARENT_WEIGHT_PER_DATASET_WITHIN_SUPERVISION_ROLE",
            )
            self.assertTrue(Path(balanced_result["weights_path"]).is_file())
            self.assertEqual(len(result["validation_abstention_curve"]), 4)
            self.assertEqual(result["validation_abstention_curve"][0]["test_accepted_parent_count"], 8)
            self.assertTrue(all(
                item["test_interpretation"] == "CONDITIONAL_ON_WEAK_OR_PRELIMINARY_SOURCE_LABELS_NOT_SCIENTIFIC_ERROR_RATES"
                for item in result["validation_abstention_curve"]
            ))
            holdout = evaluate_positive_source_holdout(
                window_csv=windows, training_inventory_csv=inventory,
            )["source_holdout_experiments"]["v-librasil-raw"]
            self.assertEqual(holdout["test_source_breakdown"]["ipn-hand-raw"]["parents"], 2)
            predictor = LibrasContentHead.from_pretrained(Path(result["weights_path"]))
            tampered = root / "tampered.joblib"
            tampered.write_bytes(Path(result["weights_path"]).read_bytes() + b"changed")
            tampered.with_suffix(".json").write_text(
                Path(result["weights_path"]).with_suffix(".json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                LibrasContentHead.from_pretrained(tampered)
            output = predictor.predict_window_features(np.zeros((2, 19), dtype=np.float32))
            self.assertEqual(len(output), 2)
            self.assertTrue(all(item["confidence_status"] == "UNCALIBRATED" for item in output))
            self.assertTrue(all(item["scientific_status"] == "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED" for item in output))
            missing = predictor.predict_video(root / "missing.mp4", app_root=root)
            self.assertEqual(missing["schema_version"], "libras-content-identification.v1")
            self.assertEqual(missing["status"], "ERROR")
            self.assertEqual(missing["confidence_status"], "NOT_AVAILABLE")
            video = root / "fixture.avi"
            video.write_bytes(b"synthetic metadata fixture")
            class FakeExtractor:
                def __enter__(self):
                    return self
                def __exit__(self, *_args):
                    return False
                def extract_temporal(self, _path):
                    from libras_translation.model.temporal_activity import TemporalFeatureSequence
                    sequence = TemporalFeatureSequence.from_arrays(
                        timestamps_seconds=np.arange(20, dtype=np.float64) / 10.0 + 0.05,
                        flow=np.ones((20, 75), dtype=np.float32),
                        visibility=np.ones((20, 75), dtype=np.float32),
                    )
                    return sequence, np.zeros(19, dtype=np.float32), {"duration_seconds": 2.0}
            with patch("libras_translation.model.activity_detector.ActivityFeatureExtractor", return_value=FakeExtractor()):
                prediction = predictor.predict_video(video, app_root=root)
            self.assertEqual(prediction["schema_version"], "libras-content-identification.v1")
            self.assertIn(prediction["status"], {"LIBRAS_EVIDENCE", "NO_LIBRAS_EVIDENCE"})
            self.assertEqual(prediction["confidence_status"], "UNCALIBRATED")
            self.assertEqual(prediction["model"]["artifact_sha256"], predictor.artifact_sha256)
            for interval in prediction["evidence_intervals"]:
                self.assertGreaterEqual(interval["start_seconds"], 0.0)
                self.assertLessEqual(interval["end_seconds"], 2.0)
                self.assertEqual(interval["boundary_status"], "CANDIDATE_WINDOW_NOT_SEMANTIC_SIGN_BOUNDARY")
            class InsufficientExtractor(FakeExtractor):
                def extract_temporal(self, _path):
                    from libras_translation.model.temporal_activity import TemporalFeatureSequence
                    sequence = TemporalFeatureSequence.from_arrays(
                        timestamps_seconds=np.asarray([], dtype=np.float64),
                        flow=np.empty((0, 75), dtype=np.float32),
                        visibility=np.empty((0, 75), dtype=np.float32),
                        extraction_status="INSUFFICIENT_EVIDENCE",
                    )
                    return sequence, None, {"duration_seconds": 2.0}

            with patch("libras_translation.model.activity_detector.ActivityFeatureExtractor", return_value=InsufficientExtractor()):
                insufficient = predictor.predict_video(video, app_root=root)
            self.assertEqual(insufficient["status"], "INSUFFICIENT_EVIDENCE")
            self.assertEqual(insufficient["abstention_reason"], "INSUFFICIENT_TEMPORAL_LANDMARK_EVIDENCE")
            self.assertEqual(insufficient["class_scores"], {})
            class FakeActivityModel:
                classes_ = ["HMDB_WEAK_NEGATIVE_CANDIDATE", "SIGN_ACTIVITY_PRELIMINARY"]
                def predict_proba(self, _features):
                    return np.asarray([[0.1, 0.9]], dtype=np.float64)
            activity_path = root / "activity.joblib"
            activity_path.write_bytes(b"preserved baseline fixture")
            with patch(
                "libras_translation.model.temporal_activity.load_temporal_model",
                return_value=(FakeActivityModel(), {
                    "candidate_activity_threshold_validation_weak_parent_labels": 0.75,
                }, activity_path),
            ):
                locally_loaded = EvolvedTemporalLibrasModel.from_pretrained(
                    app_root=root, content_artifact=Path(result["weights_path"]),
                    activity_artifact=activity_path,
                )
            self.assertEqual(locally_loaded.content_head.artifact_sha256, predictor.artifact_sha256)
            evolved = EvolvedTemporalLibrasModel(
                FakeActivityModel(),
                {"candidate_activity_threshold_validation_weak_parent_labels": 0.75},
                activity_path, predictor,
            )
            with patch("libras_translation.model.activity_detector.ActivityFeatureExtractor", return_value=FakeExtractor()):
                evolved_prediction = evolved.predict_video(video, app_root=root)
            self.assertEqual(evolved_prediction["model"]["id"], "mdba/libras-temporal-sign-activity-detector")
            self.assertEqual(evolved_prediction["model"]["status"], "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED")
            self.assertEqual(evolved_prediction["activity_detection"]["status"], "CANDIDATE_ACTIVITY")
            self.assertIn(evolved_prediction["status"], {"LIBRAS_EVIDENCE", "NO_LIBRAS_EVIDENCE"})


class LibrasContentBatchTests(unittest.TestCase):
    def _model(self) -> EvolvedTemporalLibrasModel:
        model = EvolvedTemporalLibrasModel.__new__(EvolvedTemporalLibrasModel)
        model.version = "test-version"
        model.activity_sha256 = "a" * 64
        model.content_head = type("ContentHead", (), {"artifact_sha256": "b" * 64})()
        return model

    def test_folder_report_is_ordered_and_written_once(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "videos"
            root.mkdir()
            (root / "b.mp4").write_bytes(b"b")
            (root / "a.avi").write_bytes(b"a")
            nested = root / "sub"
            nested.mkdir()
            (nested / "c.mov").write_bytes(b"c")
            (root / "ignore.txt").write_text("not video", encoding="utf-8")
            model = self._model()

            def fake_predict(path: Path, *, app_root: Path) -> dict:
                status = "ERROR" if path.name == "b.mp4" else "LIBRAS_EVIDENCE"
                return {"status": status, "input_id": path.name, "app_root": str(app_root)}

            destination = Path(temp) / "reports" / "videos.json"
            with patch.object(model, "predict_video", side_effect=fake_predict):
                report = model.predict_folder(root, app_root=Path(temp), output_path=destination)
            self.assertEqual([item["relative_path"] for item in report["results"]],
                             ["a.avi", "b.mp4", "sub/c.mov"])
            self.assertEqual(report["video_count"], 3)
            self.assertEqual(report["status_counts"], {"ERROR": 1, "LIBRAS_EVIDENCE": 2})
            self.assertTrue(destination.is_file())
            self.assertEqual(json.loads(destination.read_text(encoding="utf-8"))["video_count"], 3)
            with patch.object(model, "predict_video", side_effect=fake_predict):
                with self.assertRaises(FileExistsError):
                    model.predict_folder(root, app_root=Path(temp), output_path=destination)

    def test_empty_or_missing_folder_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "empty"
            root.mkdir()
            model = self._model()
            with self.assertRaises(ValueError):
                model.predict_folder(root, app_root=Path(temp))
            with self.assertRaises(NotADirectoryError):
                model.predict_folder(root / "missing", app_root=Path(temp))


if __name__ == "__main__":
    unittest.main()
