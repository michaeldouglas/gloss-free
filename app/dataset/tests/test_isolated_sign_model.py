from __future__ import annotations

import unittest

import numpy as np
from PIL import Image

from libras_translation.model.experiment import grouped_fold_indices, load_latest_model
from libras_translation.model.features import (
    HEIGHT, SAMPLE_FRAMES, WIDTH, features_from_frames, letterbox_image,

)


class IsolatedSignFeatureTests(unittest.TestCase):
    def test_fixed_temporal_features_are_finite_and_deterministic(self) -> None:
        frames = np.zeros((SAMPLE_FRAMES, HEIGHT, WIDTH), dtype=np.uint8)
        for index in range(SAMPLE_FRAMES):
            frames[index, 20:45, 12 + index:28 + index] = 200
        first = features_from_frames(frames)
        second = features_from_frames(frames.copy())
        self.assertEqual(first.shape, (2160,))
        self.assertTrue(np.isfinite(first).all())
        np.testing.assert_array_equal(first, second)
        self.assertGreater(float(first[-1008:].sum()), 0.0)

    def test_letterbox_preserves_aspect_ratio_and_full_frame(self) -> None:
        image = Image.new("RGB", (100, 50), (255, 255, 255))
        result = letterbox_image(image)
        self.assertEqual(result.shape, (HEIGHT, WIDTH))
        self.assertTrue(np.all(result[0] == 0))
        self.assertGreater(float(result[HEIGHT // 2].mean()), 0.0)

    def test_rejects_wrong_frame_shape(self) -> None:
        with self.assertRaises(ValueError):
            features_from_frames(np.zeros((2, 10, 10), dtype=np.uint8))

    def test_grouped_folds_keep_signers_disjoint_and_cover_each_example_once(self) -> None:
        groups = np.repeat(np.asarray([f"signer-{index}" for index in range(8)]), 5)
        folds = grouped_fold_indices(groups)
        held_out = []
        held_out_signers = set()
        for train_idx, test_idx in folds:
            self.assertFalse(set(groups[train_idx]) & set(groups[test_idx]))
            held_out.extend(test_idx.tolist())
            signers = set(groups[test_idx])
            self.assertFalse(held_out_signers & signers)
            held_out_signers.update(signers)
        self.assertEqual(sorted(held_out), list(range(40)))
        self.assertEqual(len(held_out_signers), 8)

    def test_model_loader_rejects_incompatible_feature_contract(self) -> None:
        import json
        from pathlib import Path
        import tempfile

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            model_dir = root / "model"
            model_dir.mkdir()
            artifact = model_dir / "incompatible.joblib"
            artifact.write_bytes(b"not loaded because metadata is incompatible")
            artifact.with_suffix(".json").write_text(json.dumps({
                "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
                "feature_version": "unknown-version",
            }), encoding="utf-8")
            with self.assertRaises(ValueError):
                load_latest_model(root, artifact)


if __name__ == "__main__":
    unittest.main()
