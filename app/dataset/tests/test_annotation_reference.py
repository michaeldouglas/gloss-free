from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from libras_translation.annotation_reference import validate_annotation_file
from libras_translation.config import Settings


class AnnotationReferenceTests(unittest.TestCase):
    def _record(self, *, evidence_id="r-1", construct="sign_activity", judgment="PRESENT", annotator_id="a-1", segments=None):
        record = {
            "schema_version": "libras-readiness-reference.v1",
            "evidence_id": evidence_id,
            "evidence_kind": "HUMAN_REFERENCE",
            "source": {
                "dataset_id": "fixture-set",
                "video_id": "video-1",
                "video_sha256": "a" * 64,
            },
            "protocol": {"id": "fixture-protocol", "version": "1"},
            "construct": construct,
            "judgment": judgment,
            "annotator": {"annotator_id": annotator_id, "qualification_ref": "qual-1"},
            "annotated_at": "2026-12-06T12:00:00-03:00",
        }
        if segments is not None:
            record["segments"] = segments
        return record

    def _write(self, path: Path, records):
        path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in records), encoding="utf-8")

    def test_valid_record_round_trips_provenance_and_requires_expert_review(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            record = self._record(segments=[{"start_time_s": 0.0, "end_time_s": 2.5}])
            self._write(source, [record])
            before = hashlib.sha256(source.read_bytes()).hexdigest()

            result = validate_annotation_file(source, root / "derived", validation_id="validate-1")

            after = hashlib.sha256(source.read_bytes()).hexdigest()
            payload = json.loads((root / "derived" / "validate-1" / "annotation_reference_validation.json").read_text(encoding="utf-8"))

        self.assertEqual(before, after)
        self.assertEqual(result["structural_status"], "STRUCTURALLY_VALID")
        self.assertEqual(result["expert_review_status"], "REQUIRED")
        self.assertEqual(result["human_reference_records"], 1)
        self.assertEqual(payload["records"][0]["source"], record["source"])
        self.assertEqual(payload["records"][0]["segments"], record["segments"])
        self.assertIn("validade científica", " ".join(result["interpretation_limits"]))

    def test_invalid_json_line_and_duplicate_evidence_id_are_reported_without_echoing_values(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            first = self._record(evidence_id="safe-id")
            second = self._record(evidence_id="safe-id", judgment="UNKNOWN")
            source.write_text(json.dumps(first) + "\n{secret bad json\n" + json.dumps(second) + "\n", encoding="utf-8")

            result = validate_annotation_file(source, root / "derived", validation_id="invalid-1")

        self.assertEqual(result["structural_status"], "INVALID")
        self.assertGreaterEqual(result["invalid_records"], 2)
        self.assertTrue(any(finding["line"] == 2 for finding in result["findings"]))
        self.assertNotIn("secret", json.dumps(result))

    def test_invalid_fingerprint_timestamp_label_and_unknown_fields_are_rejected(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            row = self._record(judgment="LIBRAS")
            row["source"]["video_sha256"] = "not-a-hash"
            row["annotated_at"] = "2026-12-06T12:00:00"
            row["private_path"] = "C:/Users/name/video.mp4"
            self._write(source, [row])

            result = validate_annotation_file(source, root / "derived", validation_id="invalid-2")

        self.assertEqual(result["structural_status"], "INVALID")
        codes = {finding["code"] for finding in result["findings"]}
        self.assertTrue({"INVALID_FINGERPRINT", "INVALID_TIMESTAMP", "UNKNOWN_FIELD", "INVALID_JUDGMENT"}.issubset(codes))
        self.assertNotIn("C:/Users/name", json.dumps(result))

    def test_target_text_states_follow_task_requirement(self):
        rows = []
        for evidence_id, judgment, requires_text in (
            ("target-absent", "ABSENT", True),
            ("target-unknown", "UNKNOWN", True),
            ("target-na", "NOT_APPLICABLE", False),
        ):
            row = self._record(evidence_id=evidence_id, construct="text_target", judgment=judgment)
            row["target_evidence"] = {
                "task_requires_text": requires_text,
                "target_language": None,
                "pairing_ref": None,
            }
            rows.append(row)
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, rows)
            result = validate_annotation_file(source, root / "derived", validation_id="target-1")

        statuses = {item["evidence_id"]: item["target_requirement_state"] for item in result["target_semantics"]}
        self.assertEqual(statuses["target-absent"], "FAIL")
        self.assertEqual(statuses["target-unknown"], "INSUFFICIENT EVIDENCE")
        self.assertEqual(statuses["target-na"], "NOT APPLICABLE")

    def test_target_required_present_needs_language_and_pairing_reference(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            row = self._record(construct="text_target", judgment="PRESENT")
            row["target_evidence"] = {"task_requires_text": True, "target_language": None, "pairing_ref": None}
            self._write(source, [row])

            result = validate_annotation_file(source, root / "derived", validation_id="target-2")

        self.assertEqual(result["structural_status"], "INVALID")
        self.assertIn("TARGET_PROVENANCE_REQUIRED", {finding["code"] for finding in result["findings"]})

    def test_invalid_segments_and_confidence_scale_pair_are_rejected(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            row = self._record(segments=[{"start_time_s": 2.0, "end_time_s": 2.0}])
            row["confidence"] = {"value": "low"}
            self._write(source, [row])

            result = validate_annotation_file(source, root / "derived", validation_id="interval-1")

        codes = {finding["code"] for finding in result["findings"]}
        self.assertIn("INVALID_SEGMENT", codes)
        self.assertIn("CONFIDENCE_SCALE_REQUIRED", codes)

    def test_conflicting_judgments_are_preserved_until_human_adjudication(self):
        first = self._record(evidence_id="judgment-1", judgment="PRESENT", annotator_id="a-1", segments=[])
        second = self._record(evidence_id="judgment-2", judgment="ABSENT", annotator_id="a-2", segments=[])
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [first, second])

            result = validate_annotation_file(source, root / "derived", validation_id="disagree-1")

        self.assertEqual(result["human_reference_records"], 2)
        self.assertEqual(len(result["disagreements"]), 1)
        self.assertEqual(result["disagreements"][0]["judgment_ids"], ["judgment-1", "judgment-2"])
        self.assertEqual(result["disagreements"][0]["status"], "UNRESOLVED_HUMAN_REVIEW")
        self.assertEqual({record["judgment"] for record in result["records"]}, {"PRESENT", "ABSENT"})

    def test_different_segmentations_require_alignment_review_not_label_disagreement(self):
        first = self._record(evidence_id="segment-1", judgment="PRESENT", annotator_id="a-1", segments=[{"start_time_s": 0, "end_time_s": 2}])
        second = self._record(evidence_id="segment-2", judgment="PRESENT", annotator_id="a-2", segments=[{"start_time_s": 0, "end_time_s": 1.9}])
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [first, second])
            result = validate_annotation_file(source, root / "derived", validation_id="segment-1")

        self.assertEqual(result["disagreements"], [])
        self.assertEqual(len(result["segment_alignment_reviews"]), 1)

    def test_duplicate_annotator_unit_is_warned_and_source_versions_are_not_compared(self):
        first = self._record(evidence_id="same-annotator-1", judgment="PRESENT", annotator_id="a-1", segments=[])
        repeated = self._record(evidence_id="same-annotator-2", judgment="PRESENT", annotator_id="a-1", segments=[])
        version = self._record(evidence_id="new-source-version", judgment="ABSENT", annotator_id="a-2", segments=[])
        version["source"]["video_sha256"] = "b" * 64
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [first, repeated, version])
            result = validate_annotation_file(source, root / "derived", validation_id="versions-1")

        self.assertEqual(result["structural_status"], "STRUCTURALLY_VALID")
        self.assertIn("DUPLICATE_ANNOTATOR_UNIT", {finding["code"] for finding in result["findings"]})
        self.assertEqual(result["disagreements"], [])

    def test_model_predictions_do_not_enter_human_reference_counts(self):
        row = self._record(evidence_id="model-1")
        row["evidence_kind"] = "MODEL_PREDICTION"
        row["prediction"] = {"confidence": 0.99}
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [row])
            result = validate_annotation_file(source, root / "derived", validation_id="model-1")

        self.assertEqual(result["human_reference_records"], 0)
        self.assertEqual(result["non_reference_records"], 1)
        self.assertIn("MODEL_OUTPUT_EXCLUDED", {finding["code"] for finding in result["findings"]})
        self.assertEqual(result["expert_review_status"], "REQUIRED")
        self.assertNotIn("confidence", json.dumps(result))

    def test_adjudication_must_link_records_from_same_comparison_unit(self):
        first = self._record(evidence_id="adj-1", judgment="PRESENT", annotator_id="a-1")
        second = self._record(evidence_id="adj-2", judgment="ABSENT", annotator_id="a-2")
        first["adjudication"] = {
            "adjudication_id": "adjudication-1",
            "adjudicator_id": "adj-actor-1",
            "protocol_version": "1",
            "outcome": "PRESENT",
            "adjudicated_at": "2026-12-06T13:00:00Z",
            "judgment_ids": ["adj-1", "adj-2"],
        }
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [first, second])
            result = validate_annotation_file(source, root / "derived", validation_id="adjudication-1")

        self.assertEqual(result["structural_status"], "STRUCTURALLY_VALID")
        self.assertEqual(result["disagreements"][0]["status"], "ADJUDICATION_RECORDED_REQUIRES_HUMAN_REVIEW")
        self.assertEqual(result["expert_review_status"], "REQUIRED")

    def test_known_invalid_or_unknown_evidence_kinds_are_excluded_or_rejected(self):
        prediction = self._record(evidence_id="model-2")
        prediction["evidence_kind"] = "MODEL_PREDICTION"
        unknown = self._record(evidence_id="unknown-kind")
        unknown["evidence_kind"] = "IMAGINARY_GOLD"
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [prediction, unknown])
            result = validate_annotation_file(source, root / "derived", validation_id="kinds-1")

        self.assertEqual(result["non_reference_records"], 1)
        self.assertEqual(result["structural_status"], "INVALID")
        self.assertIn("UNKNOWN_EVIDENCE_KIND", {finding["code"] for finding in result["findings"]})

    def test_output_under_raw_and_existing_report_are_rejected_without_overwrite(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            self._write(source, [self._record()])
            with self.assertRaises(ValueError):
                validate_annotation_file(source, Settings().raw_data_dir / "reference-test")
            output = root / "derived" / "same-id" / "annotation_reference_validation.json"
            output.parent.mkdir(parents=True)
            output.write_text("preserve", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                validate_annotation_file(source, root / "derived", validation_id="same-id")
            self.assertEqual(output.read_text(encoding="utf-8"), "preserve")

    def test_empty_exchange_is_invalid_and_unhashable_labels_do_not_crash(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            empty = root / "empty.jsonl"
            empty.write_bytes(b"")
            empty_result = validate_annotation_file(empty, root / "empty-derived", validation_id="empty-1")
            row = self._record(evidence_id="bad-label")
            row["judgment"] = ["PRESENT"]
            malformed = root / "malformed.jsonl"
            self._write(malformed, [row])
            malformed_result = validate_annotation_file(malformed, root / "malformed-derived", validation_id="unhashable-1")

        self.assertEqual(empty_result["structural_status"], "INVALID")
        self.assertIn("EMPTY_EXCHANGE", {finding["code"] for finding in empty_result["findings"]})
        self.assertEqual(malformed_result["structural_status"], "INVALID")
        self.assertIn("INVALID_JUDGMENT", {finding["code"] for finding in malformed_result["findings"]})

    def test_free_text_notes_are_not_copied_to_validation_report(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            row = self._record()
            row["uncertainty_note"] = "private-note-should-not-appear"
            self._write(source, [row])
            result = validate_annotation_file(source, root / "derived", validation_id="privacy-1")

        serialized = json.dumps(result, ensure_ascii=False)
        self.assertNotIn("private-note-should-not-appear", serialized)
        self.assertTrue(result["records"][0]["uncertainty_note_present"])
        self.assertNotIn("path", result["input"])

    def test_unknown_field_name_is_not_copied_to_validation_report(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            source = root / "references.jsonl"
            row = self._record()
            row["Personal Identifier Jane Example"] = "unused"
            self._write(source, [row])
            result = validate_annotation_file(source, root / "derived", validation_id="unknown-key-privacy-1")

        serialized = json.dumps(result, ensure_ascii=False)
        self.assertNotIn("Personal Identifier Jane Example", serialized)
        self.assertIn("UNKNOWN_FIELD", serialized)

    def test_missing_file_does_not_create_output(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            with self.assertRaises(FileNotFoundError):
                validate_annotation_file(root / "missing.jsonl", root / "derived")
            self.assertFalse((root / "derived").exists())


if __name__ == "__main__":
    unittest.main()
