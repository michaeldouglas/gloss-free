from __future__ import annotations

import csv
import json
import tempfile
import unittest
from pathlib import Path

from libras_translation.model.libras_identification_data import (
    build_ipn_hand_candidate_inventory,
    combine_content_training_inventories,
    INVENTORY_SCHEMA,
    build_read_only_inventory_report,
    summarize_frozen_inventory,
    summarize_manifest,
    summarize_acquisition_manifest,
    validate_frozen_inventory,
    prepare_content_training_inventory,
    audit_temporal_cache_coverage,
    iter_cached_temporal_sequences,
    split_group_key,
)


class LibrasIdentificationInventoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def _write_inventory(self) -> Path:
        path = self.root / "inventory.csv"
        fields = [
            "source_dataset", "source_id", "path", "source_label",
            "source_label_kind", "source_group", "supervision_role",
            "evidence_reliability", "review_status", "file_status",
            "size_bytes", "sha256", "duplicate_group", "split_group",
            "partition", "split_status", "exclusion_reason",
        ]
        rows = [
            {
                "source_dataset": "minds-libras-raw", "source_id": "signer-a.mp4",
                "source_label": "ola", "source_label_kind": "isolated_vocabulary_item",
                "source_group": "minds:signer-a", "supervision_role": "PRELIMINARY_POSITIVE",
                "evidence_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
                "review_status": "NOT_REVIEWED", "file_status": "PRESENT",
                "size_bytes": "100", "sha256": "a" * 64, "duplicate_group": "dup-a",
                "split_group": "minds:signer-a", "partition": "train",
                "split_status": "INCLUDED", "exclusion_reason": "",
            },
            {
                "source_dataset": "HMDB51", "source_id": "walking.avi",
                "source_label": "walking", "source_label_kind": "human_action",
                "source_group": "hmdb:walking", "supervision_role": "WEAK_NEGATIVE_CANDIDATE",
                "evidence_reliability": "WEAK_NEGATIVE_CANDIDATE",
                "review_status": "NOT_REVIEWED", "file_status": "PRESENT",
                "size_bytes": "200", "sha256": "b" * 64, "duplicate_group": "dup-b",
                "split_group": "hmdb:walking", "partition": "validation",
                "split_status": "EXCLUDED", "exclusion_reason": "weak label only",
            },
        ]
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        return path

    def test_summarizes_frozen_inventory_without_upgrading_labels(self) -> None:
        summary = summarize_frozen_inventory(self._write_inventory())
        self.assertEqual(summary.records, 2)
        self.assertEqual(summary.source_datasets, {"HMDB51": 1, "minds-libras-raw": 1})
        self.assertEqual(summary.supervision_roles["WEAK_NEGATIVE_CANDIDATE"], 1)
        self.assertEqual(summary.evidence_reliability["SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE"], 1)
        self.assertEqual(summary.excluded_records, 1)
        self.assertEqual(summary.missing_hashes, 0)
        self.assertEqual(summary.missing_split_groups, 0)
        self.assertEqual(summary.schema_missing_columns, [])

    def test_inventory_validator_identifies_provenance_and_exclusion_gaps(self) -> None:
        path = self._write_inventory()
        with path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        rows[0]["sha256"] = ""
        rows[0]["split_group"] = ""
        rows[1]["exclusion_reason"] = ""
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        report = validate_frozen_inventory(path)
        found = {(item["source_id"], item["issue"]) for item in report["findings"]}
        self.assertIn(("signer-a.mp4", "MISSING_REQUIRED_VALUE"), found)
        self.assertIn(("signer-a.mp4", "MISSING_OR_INVALID_SHA256"), found)
        self.assertIn(("walking.avi", "EXCLUSION_WITHOUT_REASON"), found)

    def test_included_duplicate_hashes_cannot_cross_partitions(self) -> None:
        path = self._write_inventory()
        with path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        rows[1]["sha256"] = rows[0]["sha256"]
        rows[1]["split_status"] = "INCLUDED"
        rows[1]["exclusion_reason"] = ""
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        summary = summarize_frozen_inventory(path)
        self.assertEqual(summary.cross_partition_duplicate_hash_groups, 1)
        self.assertEqual(summary.cross_partition_included_duplicate_hash_groups, 1)
        self.assertEqual(summary.duplicate_hash_details[0]["included_partitions"], ["train", "validation"])

    def test_training_inventory_keeps_weak_roles_and_frozen_partitions(self) -> None:
        path = self._write_inventory()
        first = self.root / "positive.mp4"
        second = self.root / "candidate.avi"
        first.write_bytes(b"positive")
        second.write_bytes(b"candidate")
        with path.open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        rows[0]["path"] = str(first)
        rows[0]["size_bytes"] = str(first.stat().st_size)
        rows[1]["path"] = str(second)
        rows[1]["size_bytes"] = str(second.stat().st_size)
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        prepared, report = prepare_content_training_inventory(path)
        self.assertEqual(len(prepared), 1)
        self.assertEqual(prepared[0]["target_label"], "LIBRAS_SIGN_EXAMPLE_PRELIMINARY")
        self.assertEqual(prepared[0]["target_label_reliability"], "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE")
        self.assertEqual(prepared[0]["partition"], "train")
        self.assertEqual(report["partition_policy"], "REUSE_FEATURE_011_FROZEN_PARTITIONS_NO_NEW_RANDOM_SPLIT")
        self.assertEqual(report["exclusions"]["EXCLUDED"], 1)

    def test_unknown_signer_falls_back_to_one_dataset_group(self) -> None:
        first, basis = split_group_key({"source_dataset": "example", "source_id": "one.mp4"})
        second, _ = split_group_key({"source_dataset": "example", "source_id": "two.mp4"})
        self.assertEqual(first, "UNKNOWN_SOURCE_GROUP:example")
        self.assertEqual(first, second)
        self.assertEqual(basis, "UNKNOWN_SOURCE_GROUP_FALLBACK")

    def test_conflicting_labels_for_one_exact_hash_are_excluded(self) -> None:
        inventory = self.root / "conflicting.csv"
        positive = self.root / "positive.mp4"
        negative = self.root / "negative.avi"
        positive.write_bytes(b"same media")
        negative.write_bytes(b"same media")
        digest = "c" * 64
        fields = [
            "source_dataset", "source_id", "path", "source_label", "source_label_kind",
            "source_group", "supervision_role", "evidence_reliability", "review_status",
            "file_status", "size_bytes", "sha256", "duplicate_group", "split_group",
            "partition", "split_status", "exclusion_reason",
        ]
        rows = [
            {"source_dataset": "minds-libras-raw", "source_id": "positive.mp4", "path": str(positive),
             "source_label": "oi", "source_label_kind": "isolated_vocabulary_item", "source_group": "minds:a",
             "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
             "review_status": "NOT_REVIEWED", "file_status": "PRESENT", "size_bytes": str(positive.stat().st_size),
             "sha256": digest, "duplicate_group": "same", "split_group": "minds:a", "partition": "train",
             "split_status": "INCLUDED", "exclusion_reason": ""},
            {"source_dataset": "HMDB51", "source_id": "negative.avi", "path": str(negative),
             "source_label": "walk", "source_label_kind": "human_action", "source_group": "hmdb:walk",
             "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "evidence_reliability": "WEAK_NEGATIVE_CANDIDATE",
             "review_status": "NOT_REVIEWED", "file_status": "PRESENT", "size_bytes": str(negative.stat().st_size),
             "sha256": digest, "duplicate_group": "same", "split_group": "hmdb:walk", "partition": "train",
             "split_status": "INCLUDED", "exclusion_reason": ""},
        ]
        with inventory.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        prepared, report = prepare_content_training_inventory(inventory)
        self.assertEqual(prepared, [])
        self.assertEqual(report["exclusions"]["CONFLICTING_DUPLICATE_HASH"], 2)

    def test_temporal_cache_audit_matches_provenance_and_keeps_failures_unknown(self) -> None:
        inventory = self.root / "training.csv"
        fields = ["source_dataset", "source_id", "sha256", "partition", "target_label", "source_label", "supervision_role", "evidence_reliability", "split_group"]
        rows = [
            {"source_dataset": "HMDB51", "source_id": "walk/a.avi", "sha256": "a" * 64,
             "partition": "train", "target_label": "HMDB51_HUMAN_ACTION_WEAK_NEGATIVE_CANDIDATE", "source_label": "walk", "supervision_role": "WEAK_NEGATIVE_CANDIDATE", "evidence_reliability": "WEAK_NEGATIVE_CANDIDATE", "split_group": "hmdb:walk"},
            {"source_dataset": "minds-libras-raw", "source_id": "sign.mp4", "sha256": "b" * 64,
             "partition": "test", "target_label": "LIBRAS_SIGN_EXAMPLE_PRELIMINARY", "source_label": "oi", "supervision_role": "PRELIMINARY_POSITIVE", "evidence_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", "split_group": "minds:signer"},
        ]
        with inventory.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
        cache_root = self.root / "cache"
        cache_root.mkdir()
        for row, status in zip(rows, ("SUCCESS", "INSUFFICIENT_EVIDENCE"), strict=True):
            payload = {
                "feature_schema_version": "temporal-landmark-flow-v1",
                "extraction_status": status,
                "timestamps_seconds": [0.1, 0.2],
                "flow": [[0.0] * 75, [0.2] * 75],
                "visibility": [[1.0] * 75, [1.0] * 75],
                "provenance": {
                    "source_dataset": row["source_dataset"], "source_id": row["source_id"],
                    "parent_sha256": row["sha256"], "partition": row["partition"],
                    "source_label": row["source_label"], "supervision_role": row["supervision_role"],
                    "evidence_reliability": row["evidence_reliability"], "split_group": row["split_group"],
                },
            }
            (cache_root / f"{row['sha256']}.json").write_text(json.dumps(payload), encoding="utf-8")
        report = audit_temporal_cache_coverage(inventory, cache_root)
        self.assertEqual(report["cache_identities_matched"], 2)
        self.assertEqual(report["successful_feature_sequences"], 1)
        self.assertEqual(report["status_by_target_label"]["LIBRAS_SIGN_EXAMPLE_PRELIMINARY|INSUFFICIENT_EVIDENCE"], 1)
        loaded = list(iter_cached_temporal_sequences(inventory, cache_root))
        self.assertEqual(len(loaded), 1)
        self.assertEqual(loaded[0][0]["target_label"], "HMDB51_HUMAN_ACTION_WEAK_NEGATIVE_CANDIDATE")
        self.assertEqual(loaded[0][1].flow.shape, (2, 75))

    def test_reports_manifest_revision_and_statuses_from_metadata(self) -> None:
        path = self.root / "manifest.json"
        path.write_text(json.dumps({
            "repo_id": "dataset/example", "commit": "abc123",
            "acquired_at_utc": "2026-01-01T00:00:00Z",
            "files": {
                "videos/a.mp4": {"status": "present"},
                "annotations.csv": {"status": "present"},
                "videos/b.avi": {"status": "missing"},
            },
        }), encoding="utf-8")
        summary = summarize_manifest(path)
        self.assertEqual(summary.repo_id, "dataset/example")
        self.assertEqual(summary.revision, "abc123")
        self.assertEqual(summary.declared_video_files, 2)
        self.assertEqual(summary.statuses, {"missing": 1, "present": 2})
        self.assertEqual(summary.license_statement, "NOT_RECORDED_IN_ACQUISITION_MANIFEST")

    def test_checks_declared_local_size_without_reading_file_content(self) -> None:
        video = self.root / "sample.mp4"
        video.write_bytes(b"fixture")
        path = self.root / "manifest.json"
        path.write_text(json.dumps({
            "repo_id": "dataset/example", "commit": "abc123", "files": {
                "videos/sample.mp4": {
                    "local_path": str(video), "expected_size_bytes": 7,
                    "status": "skipped_existing",
                },
                "videos/missing.mp4": {
                    "local_path": str(self.root / "missing.mp4"),
                    "expected_size_bytes": 9, "status": "skipped_existing",
                },
            },
        }), encoding="utf-8")
        summary = summarize_manifest(path)
        self.assertEqual(summary.locally_present, 1)
        self.assertEqual(summary.locally_missing, 1)
        self.assertEqual(summary.local_size_mismatches, 0)
        self.assertEqual(video.read_bytes(), b"fixture")

    def test_summarizes_hmdb_archive_acquisition_without_rehashing_archive(self) -> None:
        archive = self.root / "hmdb51_org.rar"
        archive.write_bytes(b"archive fixture")
        path = self.root / "acquisition.json"
        path.write_text(json.dumps({
            "repository": "Serrelab/hmdb51", "revision": "abc123",
            "file": archive.name, "license": "CC-BY-4.0", "size_bytes": 15,
            "sha256": "declared-hash", "status": "VERIFIED",
            "gated": False, "cost_or_additional_terms": False,
        }), encoding="utf-8")
        summary = summarize_acquisition_manifest(path)
        self.assertEqual(summary.repository, "Serrelab/hmdb51")
        self.assertEqual(summary.license, "CC-BY-4.0")
        self.assertTrue(summary.locally_present)
        self.assertEqual(summary.local_size_bytes, 15)
        self.assertEqual(archive.read_bytes(), b"archive fixture")

    def test_report_is_explicitly_metadata_only(self) -> None:
        manifest = self.root / "manifest.json"
        manifest.write_text(json.dumps({"files": {}}), encoding="utf-8")
        report = build_read_only_inventory_report(
            manifests=[manifest], frozen_inventory=self._write_inventory()
        )
        self.assertEqual(report["schema_version"], INVENTORY_SCHEMA)
        self.assertEqual(report["scope"], "READ_ONLY_METADATA_ONLY_NO_VIDEO_DECODE_OR_MUTATION")
        self.assertTrue(any("do not establish Libras" in item for item in report["interpretation_limits"]))


    def test_ipn_hand_inventory_preserves_official_split_and_weak_labels(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            videos = root / "videos"
            annotations = root / "annotations"
            videos.mkdir()
            annotations.mkdir()
            names = [f"video-{index:03d}" for index in range(200)]
            (annotations / "Video_TrainList.txt").write_text(
                "".join(f"{name}\t100\n" for name in names[:148]), encoding="utf-8"
            )
            (annotations / "Video_TestList.txt").write_text(
                "".join(f"{name}\t100\n" for name in names[148:]), encoding="utf-8"
            )
            with (annotations / "metadata.csv").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=["Video Name", "Frames"])
                writer.writeheader()
                writer.writerows({"Video Name": name, "Frames": "100"} for name in names)
            with (annotations / "Annot_List.txt").open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=["video", "label", "id", "t_start", "t_end", "frames"])
                writer.writeheader()
                writer.writerows({"video": name, "label": "G01", "id": 1, "t_start": 1, "t_end": 20, "frames": 20} for name in names)
            for name in names:
                (videos / f"{name}.avi").write_bytes(name.encode())
            output = root / "inventory.csv"
            result = build_ipn_hand_candidate_inventory(
                videos_dir=videos, annotations_dir=annotations, output_csv=output
            )
            with output.open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(result["by_partition"], {"train": 148, "test": 52})
            self.assertTrue(all(row["supervision_role"] == "WEAK_NEGATIVE_CANDIDATE" for row in rows))
            self.assertTrue(all(row["review_status"] == "NOT_SPECIALIST_REVIEWED" for row in rows))
            self.assertEqual(sum(row["partition"] == "test" for row in rows), 52)


    def test_combines_frozen_and_official_splits_without_leakage(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            fields = ["source_dataset", "source_id", "sha256", "partition", "supervision_role",
                      "evidence_reliability", "split_group", "split_status", "file_status"]
            base_rows = []
            extra_rows = []
            index = 0
            for partition in ("train", "validation", "test"):
                for source, role in (("v-librasil-raw", "PRELIMINARY_POSITIVE"),
                                     ("HMDB51", "WEAK_NEGATIVE_CANDIDATE")):
                    index += 1
                    base_rows.append({"source_dataset": source, "source_id": f"{partition}-{source}",
                        "sha256": f"{index:064x}", "partition": partition, "supervision_role": role,
                        "evidence_reliability": role, "split_group": f"{source}:{partition}",
                        "split_status": "INCLUDED", "file_status": "PRESENT"})
            for partition in ("train", "test"):
                index += 1
                extra_rows.append({"source_dataset": "ipn-hand-raw", "source_id": f"ipn-{partition}",
                    "sha256": f"{index:064x}", "partition": partition,
                    "supervision_role": "WEAK_NEGATIVE_CANDIDATE",
                    "evidence_reliability": "IPN_HAND_WEAK", "split_group": f"IPN_OFFICIAL_{partition}",
                    "split_status": "INCLUDED", "file_status": "PRESENT"})
            paths = []
            for name, rows in (("base.csv", base_rows), ("ipn.csv", extra_rows)):
                path = root / name
                with path.open("w", encoding="utf-8", newline="") as stream:
                    writer = csv.DictWriter(stream, fieldnames=fields)
                    writer.writeheader()
                    writer.writerows(rows)
                paths.append(path)
            report = combine_content_training_inventories(
                base_inventory=paths[0], additional_inventory=paths[1], output_csv=root / "combined.csv"
            )
            self.assertEqual(report["records"], 8)
            self.assertEqual(report["partition_policy"], "REUSE_EXISTING_FROZEN_AND_OFFICIAL_SOURCE_SPLITS_NO_NEW_RANDOM_SPLIT")
            self.assertEqual(report["leakage_checks"], "PASS_GROUP_AND_PARENT_HASH_PARTITION_DISJOINT")

            parent_digest = next(row["sha256"] for row in base_rows
                                 if row["partition"] == "train" and row["supervision_role"] == "PRELIMINARY_POSITIVE")
            derived_fields = fields + ["parent_sha256"]
            derived = {"source_dataset": "ipn-hand-raw", "source_id": "ipn-derived-test",
                       "sha256": "f" * 64, "parent_sha256": parent_digest,
                       "partition": "test", "supervision_role": "WEAK_NEGATIVE_CANDIDATE",
                       "evidence_reliability": "DERIVED_WEAK", "split_group": "ipn-derived-test",
                       "split_status": "INCLUDED", "file_status": "PRESENT"}
            derived_path = root / "derived.csv"
            with derived_path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=derived_fields)
                writer.writeheader()
                writer.writerow(derived)
            with self.assertRaisesRegex(ValueError, "parent/derivative lineage"):
                combine_content_training_inventories(
                    base_inventory=paths[0], additional_inventory=derived_path,
                    output_csv=root / "derived-leak.csv",
                )


if __name__ == "__main__":
    unittest.main()
