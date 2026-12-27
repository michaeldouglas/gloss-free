from __future__ import annotations

import unittest
import json
import tempfile
from importlib.metadata import PackageNotFoundError
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

from libras_translation.model.activity_detector import (
    _optional_package_version,
    _flow_sequence,
    _landmarks_from_frames,
    _video_feature_vector,
    load_activity_model,
    train_activity_adapter,
)


class ActivityDetectorCoreTests(unittest.TestCase):
    def test_missing_optional_package_version_is_recorded_explicitly(self) -> None:
        with patch(
            "libras_translation.model.activity_detector.version",
            side_effect=PackageNotFoundError,
        ):
            self.assertEqual(
                _optional_package_version("mediapipe"),
                "NOT_INSTALLED (optional dependency)",
            )

    def test_flow_is_temporal_landmark_speed_with_visible_pair_mask(self) -> None:
        points = np.zeros((3, 75, 2), dtype=np.float32)
        points[1:, :, 0] = 0.1
        visible = np.ones((3, 75), dtype=np.float32)
        visible[2, 0] = 0
        flow = _flow_sequence(points, visible, fps=10)
        self.assertEqual(flow.shape, (2, 75))
        self.assertAlmostEqual(float(flow[0, 0]), 1.0, places=6)
        self.assertEqual(float(flow[1, 0]), 0.0)

    def test_flow_rejects_bad_landmark_contract(self) -> None:
        with self.assertRaises(ValueError):
            _flow_sequence(np.zeros((3, 74, 2)), np.ones((3, 74)))

    def test_missing_pose_returns_zero_visible_evidence_without_crashing(self) -> None:
        class FakeLandmarker:
            def detect(self, image):
                return SimpleNamespace(pose_landmarks=[], hand_landmarks=[], handedness=[])

        fake_mp = SimpleNamespace(
            ImageFormat=SimpleNamespace(SRGB="SRGB"),
            Image=lambda image_format, data: data,
        )
        frames = np.zeros((2, 360, 640, 3), dtype=np.uint8)
        points, visible, diagnostics = _landmarks_from_frames(
            frames, FakeLandmarker(), FakeLandmarker(), fake_mp,
        )
        self.assertEqual(points.shape, (2, 75, 2))
        self.assertEqual(visible.shape, (2, 75))
        self.assertEqual(float(visible.sum()), 0.0)
        self.assertEqual(diagnostics["pose_frame_coverage"], 0.0)

    def test_video_feature_vector_has_stable_width_and_finite_values(self) -> None:
        rng = np.random.default_rng(7)
        flow = rng.random((20, 75), dtype=np.float32)
        visible = np.ones((20, 75), dtype=np.float32)
        vector = _video_feature_vector(flow, visible)
        self.assertEqual(vector.shape, (19,))
        self.assertTrue(np.isfinite(vector).all())
        self.assertAlmostEqual(float(vector[0]), float(flow.mean()), places=6)

    def test_training_artifact_serializes_source_stratified_abstention_without_gold_claims(self) -> None:
        import pandas as pd

        rows = []
        rng = np.random.default_rng(19)
        for partition in ("train", "validation", "test"):
            for source_dataset, role, reliability, source_label, center in (
                ("minds-libras-raw", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", "isolated_sign", 1.0),
                ("HMDB51", "WEAK_NEGATIVE_CANDIDATE", "WEAK_NEGATIVE_CANDIDATE", "walk", -1.0),
            ):
                for index in range(2):
                    vector = rng.normal(center, 0.1, size=19).astype(float).tolist()
                    rows.append({
                        "source_dataset": source_dataset,
                        "source_id": f"{source_dataset}-{partition}-{index}",
                        "source_label": source_label,
                        "partition": partition,
                        "supervision_role": role,
                        "evidence_reliability": reliability,
                        "split_group": f"{source_dataset}:{partition}:{index}",
                        "feature_status": "SUCCESS",
                        "feature_json": json.dumps(vector),
                    })

        with tempfile.TemporaryDirectory() as directory:
            app_root = Path(directory)
            model_dir = app_root / "model"
            model_dir.mkdir()
            (model_dir / "mediapipe-pose-landmarker-full-1.task").write_bytes(b"test asset")
            (model_dir / "mediapipe-hand-landmarker-1.task").write_bytes(b"test asset")
            feature_csv = app_root / "features.csv"
            pd.DataFrame(rows).to_csv(feature_csv, index=False)
            result = train_activity_adapter(feature_csv, app_root, run_id="contract-test")
            classifier, metadata, artifact_path = load_activity_model(app_root, result["model"])
            self.assertTrue(artifact_path.is_file())
            self.assertTrue(result["model_card"].is_file())


        self.assertEqual(len(classifier.classes_), 2)
        self.assertEqual(metadata["status"], "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED")
        self.assertTrue(metadata["software_versions"]["mediapipe"])
        self.assertIn("minds-libras-raw|SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", metadata["held_out_test_metrics_by_source_and_reliability"])
        self.assertIn("HMDB51|WEAK_NEGATIVE_CANDIDATE", metadata["abstention_curve_by_source_and_reliability"])
        self.assertIn("HMDB51|walk|WEAK_NEGATIVE_CANDIDATE", metadata["held_out_test_metrics_by_source_label_and_reliability"])
        self.assertTrue(metadata["gold_reference_fpr_fnr"].startswith("NOT_ESTIMABLE"))

if __name__ == "__main__":
    unittest.main()
