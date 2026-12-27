from __future__ import annotations

import unittest

from libras_translation.readiness_assessment import compose_decision, validate_task_profile


class ReadinessDecisionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.profile = {
            "schema_version": "libras-readiness-task-profile.v1",
            "profile_id": "gloss-free-supervised-v1",
            "training_purpose": "GLOSS_FREE_TRANSLATION_SUPERVISED",
            "text_target_requirement": "REQUIRED",
            "required_constructs": ["sign_activity", "language_identity", "text_target", "task_suitability"],
            "evidence_status": "DECLARED_UNVERIFIED",
        }

    def _validated_evidence(self) -> dict:
        return {
            "sign_activity": {"status": "PASS", "source_kind": "VALIDATED_MODEL", "validated": True},
            "language_identity": {"status": "PASS", "source_kind": "HUMAN_REFERENCE", "validated": True},
            "text_target": {"status": "PRESENT", "source_kind": "HUMAN_REFERENCE", "validated": True},
            "task_suitability": {"status": "PASS", "source_kind": "HUMAN_REFERENCE", "validated": True},
        }

    def test_acceptance_requires_complete_validated_evidence(self) -> None:
        result = compose_decision(
            validate_task_profile(self.profile),
            self._validated_evidence(),
            model_validation_status="SCIENTIFICALLY_VALIDATED",
        )
        self.assertEqual(result["decision"], "ACCEPTED")
        self.assertNotIn("score", result)
        self.assertNotIn("weights", result)

    def test_experimental_activity_candidate_requests_review_and_never_accepts(self) -> None:
        evidence = {"sign_activity": {"status": "CANDIDATE", "source_kind": "EXPERIMENTAL_MODEL_PREDICTION", "validated": False}}
        result = compose_decision(
            validate_task_profile(self.profile),
            evidence,
            model_validation_status="EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        )
        self.assertEqual(result["decision"], "REVIEW_REQUIRED")
        self.assertIn("language_identity", result["missing_required_constructs"])

    def test_verified_absent_target_rejects_supervised_translation(self) -> None:
        evidence = self._validated_evidence()
        evidence["text_target"] = {"status": "ABSENT", "source_kind": "HUMAN_REFERENCE", "validated": True}
        result = compose_decision(
            validate_task_profile(self.profile),
            evidence,
            model_validation_status="SCIENTIFICALLY_VALIDATED",
        )
        self.assertEqual(result["decision"], "REJECTED")
        self.assertIn("text_target", result["failed_requirements"])

    def test_unreviewed_absent_target_requires_review_not_rejection(self) -> None:
        evidence = {"text_target": {"status": "ABSENT", "source_kind": "HUMAN_REFERENCE_CLAIM", "validated": False}}
        result = compose_decision(
            validate_task_profile(self.profile),
            evidence,
            model_validation_status="EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        )
        self.assertEqual(result["decision"], "REVIEW_REQUIRED")
        self.assertEqual(result["failed_requirements"], [])

    def test_unknown_target_remains_insufficient(self) -> None:
        evidence = {"text_target": {"status": "UNKNOWN", "source_kind": "HUMAN_REFERENCE_CLAIM", "validated": False}}
        result = compose_decision(
            validate_task_profile(self.profile),
            evidence,
            model_validation_status="EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        )
        self.assertEqual(result["decision"], "INSUFFICIENT_EVIDENCE")

    def test_not_applicable_target_is_only_valid_for_task_without_text(self) -> None:
        profile = dict(self.profile)
        profile.update(
            training_purpose="OTHER_DECLARED_TASK",
            text_target_requirement="NOT_REQUIRED",
            required_constructs=["sign_activity"],
        )
        evidence = {
            "sign_activity": {"status": "PASS", "source_kind": "VALIDATED_MODEL", "validated": True},
            "text_target": {"status": "NOT_APPLICABLE", "source_kind": "DETERMINISTIC_OBSERVATION", "validated": True},
        }
        result = compose_decision(
            validate_task_profile(profile),
            evidence,
            model_validation_status="SCIENTIFICALLY_VALIDATED",
        )
        self.assertEqual(result["decision"], "ACCEPTED")
        self.assertEqual(result["text_target_status"], "NOT_APPLICABLE")

    def test_unvalidated_model_cannot_accept_even_if_other_evidence_is_complete(self) -> None:
        result = compose_decision(
            validate_task_profile(self.profile),
            self._validated_evidence(),
            model_validation_status="EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        )
        self.assertNotEqual(result["decision"], "ACCEPTED")

    def test_profile_rejects_text_not_applicable_for_supervised_translation(self) -> None:
        profile = dict(self.profile)
        profile["text_target_requirement"] = "NOT_REQUIRED"
        with self.assertRaises(ValueError):
            validate_task_profile(profile)


if __name__ == "__main__":
    unittest.main()


class VideoEvidenceCompositionTests(unittest.TestCase):
    def _translation_profile(self) -> dict:
        return {
            "schema_version": "libras-readiness-task-profile.v1",
            "profile_id": "translation-v1",
            "training_purpose": "GLOSS_FREE_TRANSLATION_SUPERVISED",
            "text_target_requirement": "REQUIRED",
            "required_constructs": ["sign_activity", "language_identity", "text_target", "task_suitability"],
            "evidence_status": "DECLARED_UNVERIFIED",
        }

    def test_video_report_keeps_experimental_activity_separate_from_language(self) -> None:
        import hashlib
        import tempfile
        from pathlib import Path
        from libras_translation.readiness_assessment import build_video_assessment

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "video.mp4"
            video.write_bytes(b"video fixture")
            before = hashlib.sha256(video.read_bytes()).hexdigest()
            report = build_video_assessment(
                video,
                {
                    "activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA",
                    "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
                    "evidence_reliability": "preliminar/fraca",
                },
                task_profile=self._translation_profile(),
                technical_result={
                    "inspection": {"status": "ERROR"},
                    "visual_observations": None,
                },
            )
            self.assertEqual(report["decision"], "REVIEW_REQUIRED")
            self.assertEqual(report["evidence"]["sign_activity"]["source_kind"], "EXPERIMENTAL_MODEL_PREDICTION")
            self.assertEqual(report["evidence"]["constructs"]["language_identity"]["status"], "UNKNOWN")
            self.assertEqual(report["text_target_status"], "UNKNOWN")
            self.assertNotIn("score", report)
            self.assertEqual(hashlib.sha256(video.read_bytes()).hexdigest(), before)

    def test_reference_records_match_video_fingerprint_and_predictions_are_excluded(self) -> None:
        import hashlib
        import tempfile
        from pathlib import Path
        from libras_translation.readiness_assessment import build_video_assessment

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "video.mp4"
            video.write_bytes(b"one video")
            digest = hashlib.sha256(video.read_bytes()).hexdigest()
            report = build_video_assessment(
                video,
                {"activity_status": "SEM CANDIDATO DE ATIVIDADE DE SINALIZAÇÃO", "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                task_profile=self._translation_profile(),
                reference_report={
                    "structural_status": "STRUCTURALLY_VALID",
                    "expert_review_status": "REQUIRED",
                    "records": [
                        {"evidence_kind": "HUMAN_REFERENCE", "evidence_id": "human-1", "source": {"video_sha256": digest}, "construct": "language_identity", "judgment": "LIBRAS"},
                        {"evidence_kind": "MODEL_PREDICTION", "evidence_id": "model-1", "source": {"video_sha256": digest}, "construct": "language_identity", "judgment": "LIBRAS"},
                        {"evidence_kind": "HUMAN_REFERENCE", "evidence_id": "other-1", "source": {"video_sha256": "0" * 64}, "construct": "text_target", "judgment": "ABSENT"},
                    ],
                },
            )
            claims = report["evidence"]["human_reference_claims"]
            self.assertEqual(claims["status"], "STRUCTURAL_CLAIMS_MATCHED")
            self.assertEqual([row["evidence_id"] for row in claims["matched_records"]], ["human-1"])
            self.assertEqual(report["decision"], "REVIEW_REQUIRED")
            self.assertEqual(report["text_target_status"], "UNKNOWN")

    def test_missing_profile_is_insufficient_evidence(self) -> None:
        import tempfile
        from pathlib import Path
        from libras_translation.readiness_assessment import build_video_assessment

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "video.mp4"
            video.write_bytes(b"fixture")
            report = build_video_assessment(
                video,
                {"activity_status": "SEM CANDIDATO DE ATIVIDADE DE SINALIZAÇÃO"},
                task_profile=None,
            )
        self.assertEqual(report["decision"], "INSUFFICIENT_EVIDENCE")
        self.assertIn("task_profile", report["missing_required_constructs"])

    def test_candidate_activity_without_profile_requests_language_review(self) -> None:
        import tempfile
        from pathlib import Path
        from libras_translation.readiness_assessment import build_video_assessment

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "video.mp4"
            video.write_bytes(b"fixture")
            report = build_video_assessment(
                video,
                {"activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA"},
                task_profile=None,
            )
        self.assertEqual(report["decision"], "REVIEW_REQUIRED")
        self.assertIn("ACTIVITY_CANDIDATE_REQUIRES_LANGUAGE_REVIEW", report["rationale"])

    def test_folder_assessment_is_sorted_and_keeps_item_failures(self) -> None:
        import tempfile
        from pathlib import Path
        from libras_translation.readiness_assessment import assess_video_paths

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first, second = root / "b.mp4", root / "a.mp4"
            first.touch()
            second.touch()

            def processor(path: Path) -> dict:
                if path.name == "b.mp4":
                    raise RuntimeError("fixture")
                return {"source": {"path": str(path)}, "decision": "INSUFFICIENT_EVIDENCE"}

            results = assess_video_paths([first, second], processor)
        self.assertEqual([Path(item["source"]["path"]).name for item in results], ["a.mp4", "b.mp4"])
        self.assertEqual(results[1]["decision"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(results[1]["rationale"], ["VIDEO_PROCESSING_FAILED_RUNTIMEERROR"])


if __name__ == "__main__":
    unittest.main()

class HumanReferenceIntegrationTests(unittest.TestCase):
    def _profile(self) -> dict:
        return {
            "schema_version": "libras-readiness-task-profile.v1",
            "profile_id": "translation-v1",
            "training_purpose": "GLOSS_FREE_TRANSLATION_SUPERVISED",
            "text_target_requirement": "REQUIRED",
            "required_constructs": ["sign_activity", "language_identity", "text_target", "task_suitability"],
            "evidence_status": "DECLARED_UNVERIFIED",
        }

    def _assess(self, video: "Any", records: "Any") -> dict:
        import hashlib
        from libras_translation.readiness_assessment import build_video_assessment

        with video.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        return build_video_assessment(
            video,
            {"activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA"},
            task_profile=self._profile(),
            reference_report={
                "structural_status": "STRUCTURALLY_VALID",
                "expert_review_status": "REQUIRED",
                "records": records(digest),
            },
        )

    def test_human_claimed_absent_supervised_target_requires_review_not_rejection(self) -> None:
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "clip.mp4"
            video.write_bytes(b"fixture")
            report = self._assess(video, lambda digest: [{
                "evidence_kind": "HUMAN_REFERENCE",
                "evidence_id": "target-absence-claim",
                "source": {"video_sha256": digest},
                "construct": "text_target",
                "judgment": "ABSENT",
            }])
        self.assertEqual(report["decision"], "REVIEW_REQUIRED")
        self.assertEqual(report["failed_requirements"], [])
        self.assertEqual(report["text_target_status"], "ABSENT")
        self.assertEqual(report["evidence"]["constructs"]["text_target"]["validated"], False)

    def test_disagreeing_human_claims_remain_conflict_for_specialist_review(self) -> None:
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "clip.mp4"
            video.write_bytes(b"fixture")
            report = self._assess(video, lambda digest: [
                {
                    "evidence_kind": "HUMAN_REFERENCE",
                    "evidence_id": "language-a",
                    "source": {"video_sha256": digest},
                    "construct": "language_identity",
                    "judgment": "LIBRAS",
                },
                {
                    "evidence_kind": "HUMAN_REFERENCE",
                    "evidence_id": "language-b",
                    "source": {"video_sha256": digest},
                    "construct": "language_identity",
                    "judgment": "OTHER_SIGN_LANGUAGE",
                },
            ])
        self.assertEqual(report["decision"], "REVIEW_REQUIRED")
        self.assertEqual(report["evidence"]["constructs"]["language_identity"]["status"], "CONFLICT")
        self.assertEqual(report["evidence"]["constructs"]["language_identity"]["review_status"], "REQUIRED")

class VisualEvidenceCompositionTests(unittest.TestCase):
    def test_visual_candidate_measurements_remain_separate_from_language_evidence(self) -> None:
        import tempfile
        from pathlib import Path
        from libras_translation.readiness_assessment import build_video_assessment

        with tempfile.TemporaryDirectory() as temporary:
            video = Path(temporary) / "clip.mp4"
            video.write_bytes(b"fixture")
            visual = {
                "status": "COMPLETE",
                "metrics": {"blur_variance": [12.5], "luma_mean": [91.0]},
                "limitations": ["candidatas, sem limiares validados"],
            }
            report = build_video_assessment(
                video,
                {"activity_status": "EVIDÊNCIAS INSUFICIENTES"},
                task_profile=None,
                technical_result={
                    "inspection": {"status": "SUCCESS"},
                    "visual_observations": visual,
                },
            )
        self.assertEqual(report["visual_observations"], visual)
        self.assertEqual(report["evidence"]["constructs"]["visual_quality"]["status"], "COMPLETE")
        self.assertEqual(report["evidence"]["constructs"]["language_identity"]["status"], "UNKNOWN")
        self.assertEqual(report["decision"], "INSUFFICIENT_EVIDENCE")
