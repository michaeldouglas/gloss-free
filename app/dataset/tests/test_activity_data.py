from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

from libras_translation.activity_data import (
    AMBIGUOUS_HMDB_CLASSES,
    HMDB_WEAK_NEGATIVE_CLASSES,
    HMDB_SELECTION_VERSION,
    _hmdb_source_group,
    _hmdb_supervision,
    _exclude_duplicate_conflicts,
    _partition_groups,
)


class ActivityDataContractTests(unittest.TestCase):
    def test_hmdb_selection_preserves_ambiguous_class_policy(self) -> None:
        self.assertEqual(HMDB_SELECTION_VERSION, "hmdb51-weak-action-map-v1")
        self.assertTrue(HMDB_WEAK_NEGATIVE_CLASSES)
        self.assertFalse(HMDB_WEAK_NEGATIVE_CLASSES & AMBIGUOUS_HMDB_CLASSES)
        self.assertNotIn("talk", HMDB_WEAK_NEGATIVE_CLASSES)
        self.assertNotIn("wave", HMDB_WEAK_NEGATIVE_CLASSES)
        self.assertNotIn("clap", HMDB_WEAK_NEGATIVE_CLASSES)

    def test_hmdb_clips_from_one_original_video_share_source_group(self) -> None:
        paths = [
            Path("April_09_brush_hair_u_nm_np1_ba_goo_0.avi"),
            Path("April_09_brush_hair_u_nm_np1_ba_goo_1.avi"),
        ]
        groups = {_hmdb_source_group(path, "brush_hair") for path in paths}
        self.assertEqual(len(groups), 1)
        self.assertEqual(_hmdb_source_group(Path("Other_clip.avi"), "brush_hair"), "hmdb-clip:other_clip")

    def test_hmdb_action_labels_are_candidates_not_human_references(self) -> None:
        weak = _hmdb_supervision("walk")
        ambiguous = _hmdb_supervision("talk")
        self.assertEqual(weak["supervision_role"], "WEAK_NEGATIVE_CANDIDATE")
        self.assertEqual(ambiguous["supervision_role"], "UNLABELED_ACTION_SOURCE")
        for evidence in (weak, ambiguous):
            self.assertEqual(evidence["review_status"], "NOT_REVIEWED")
            self.assertFalse(evidence["specialist_reference"])

    def test_exact_duplicate_conflicting_partitions_are_excluded(self) -> None:
        records = [
            {"sha256": "same", "source_dataset": "HMDB51", "source_id": "a", "source_label": "walk", "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "partition": "train", "split_status": "INCLUDED", "exclusion_reason": None},
            {"sha256": "same", "source_dataset": "minds-libras-raw", "source_id": "b", "source_label": "sign", "supervision_role": "PRELIMINARY_POSITIVE", "partition": "test", "split_status": "INCLUDED", "exclusion_reason": None},
        ]
        _exclude_duplicate_conflicts(records)
        self.assertTrue(all(row["split_status"] == "EXCLUDED_DUPLICATE_CONFLICT" for row in records))

    def test_same_label_duplicate_copies_keep_one_record(self) -> None:
        records = [
            {"sha256": "same", "source_dataset": "HMDB51", "source_id": "a", "source_label": "walk", "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "partition": "train", "split_status": "INCLUDED", "exclusion_reason": None},
            {"sha256": "same", "source_dataset": "HMDB51", "source_id": "b", "source_label": "walk", "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "partition": "train", "split_status": "INCLUDED", "exclusion_reason": None},
        ]
        _exclude_duplicate_conflicts(records)
        self.assertEqual([row["split_status"] for row in records], ["INCLUDED", "EXCLUDED_EXACT_DUPLICATE"])

    def test_split_assignment_is_stable_and_has_all_partitions(self) -> None:
        groups = [f"signer-{index}" for index in range(8)]
        first = _partition_groups(groups)
        self.assertEqual(first, _partition_groups(groups))
        self.assertEqual(set(first.values()), {"train", "validation", "test"})
    def test_exact_hash_fingerprint_is_sha256(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "fixture.bin"
            source.write_bytes(b"fixture")
            from libras_translation.activity_data import sha256_file
            self.assertEqual(sha256_file(source), hashlib.sha256(b"fixture").hexdigest())

    def test_hmdb_acquisition_verification_is_offline_and_checks_exact_archive(self) -> None:
        from libras_translation import activity_data

        with tempfile.TemporaryDirectory() as directory:
            app_root = Path(directory)
            raw = app_root / "data" / "raw" / "hmdb51-raw"
            raw.mkdir(parents=True)
            archive = raw / activity_data.HMDB_ARCHIVE_NAME
            archive.write_bytes(b"verified fixture")
            manifest = {
                "repository": activity_data.HMDB_REPOSITORY,
                "revision": activity_data.HMDB_REVISION,
                "file": activity_data.HMDB_ARCHIVE_NAME,
                "license": activity_data.HMDB_ARCHIVE_LICENSE,
                "size_bytes": archive.stat().st_size,
                "sha256": hashlib.sha256(archive.read_bytes()).hexdigest(),
                "gated": False,
                "cost_or_additional_terms": False,
                "status": "VERIFIED",
            }
            (raw / "acquisition.json").write_text(json.dumps(manifest), encoding="utf-8")
            with patch.multiple(
                activity_data,
                HMDB_ARCHIVE_SIZE=archive.stat().st_size,
                HMDB_ARCHIVE_SHA256=manifest["sha256"],
            ):
                with patch("huggingface_hub.hf_hub_download", side_effect=AssertionError("network access is forbidden in verification")):
                    result = activity_data.verify_hmdb_acquisition(app_root)
            self.assertEqual(result["verification_mode"], "OFFLINE_SHA256_AND_SIZE")
            self.assertEqual(result["verified_archive_path"], str(archive))

    def test_hmdb_acquisition_verification_rejects_changed_revision(self) -> None:
        from libras_translation import activity_data

        with tempfile.TemporaryDirectory() as directory:
            app_root = Path(directory)
            raw = app_root / "data" / "raw" / "hmdb51-raw"
            raw.mkdir(parents=True)
            manifest = {
                "repository": activity_data.HMDB_REPOSITORY,
                "revision": "un-pinned",
                "file": activity_data.HMDB_ARCHIVE_NAME,
                "license": activity_data.HMDB_ARCHIVE_LICENSE,
                "size_bytes": activity_data.HMDB_ARCHIVE_SIZE,
                "sha256": activity_data.HMDB_ARCHIVE_SHA256,
                "gated": False,
                "cost_or_additional_terms": False,
                "status": "VERIFIED",
            }
            (raw / "acquisition.json").write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "aquisição autorizada"):
                activity_data.verify_hmdb_acquisition(app_root)


if __name__ == "__main__":
    unittest.main()
