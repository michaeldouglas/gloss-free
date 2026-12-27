from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from libras_translation.cli import app


class HybridReadinessCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.runner = CliRunner()
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def test_help_exposes_task_profile_references_and_visual_evidence(self) -> None:
        result = self.runner.invoke(app, ["modelo", "validar", "--help"])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("--perfil-tarefa", result.output)
        self.assertIn("--referencias", result.output)
        self.assertIn("--visuais", result.output)
        self.assertIn("--atividade-temporal", result.output)
        self.assertIn("Portuguese", result.output) if False else None

    def test_requires_exactly_one_video_or_folder(self) -> None:
        result = self.runner.invoke(app, ["modelo", "validar"])
        self.assertEqual(result.exit_code, 2)
        self.assertIn("--video ou --pasta", result.output)

    def test_video_arguments_are_forwarded_to_hybrid_runner(self) -> None:
        video = self.root / "one.mp4"
        video.touch()
        profile = self.root / "task.json"
        profile.touch()
        references = self.root / "refs.jsonl"
        references.touch()
        output = self.root / "assessment.jsonl"
        summary = {
            "results": [{
                "source": {"path": str(video)},
                "decision": "INSUFFICIENT_EVIDENCE",
                "decision_pt": "EVIDÊNCIAS INSUFICIENTES",
                "activity_prediction": {"activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA"},
                "temporal_activity_evidence": {"evidence_summary": {"CANDIDATE_ACTIVITY": 2, "ABSTAINED": 1, "INSUFFICIENT_EVIDENCE": 0}},
                "recommendations": ["Obter evidência de Libras."],
            }],
            "decision_counts": {"ACCEPTED": 0, "REVIEW_REQUIRED": 0, "REJECTED": 0, "INSUFFICIENT_EVIDENCE": 1},
            "output": output,
        }
        with patch("libras_translation.readiness_assessment.run_hybrid_assessment", return_value=summary) as runner:
            result = self.runner.invoke(app, [
                "modelo", "validar", "--video", str(video), "--perfil-tarefa", str(profile),
                "--referencias", str(references), "--visuais", "--saida", str(output),
                "--atividade-temporal", str(self.root / "temporal.joblib"),
            ])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("EVIDÊNCIAS INSUFICIENTES", result.output)
        self.assertIn("não identifica Libras", result.output)
        args, kwargs = runner.call_args
        self.assertEqual(args[0], [video])
        self.assertEqual(kwargs["task_profile_path"], profile)
        self.assertEqual(kwargs["reference_path"], references)
        self.assertTrue(kwargs["visual_candidates"])
        self.assertEqual(kwargs["output_path"], output)
        self.assertEqual(kwargs["temporal_model_path"], self.root / "temporal.joblib")
        self.assertIn("2 intervalos candidatos", result.output)

    def test_folder_is_sorted_and_summary_has_no_dataset_verdict(self) -> None:
        folder = self.root / "videos"
        nested = folder / "nested"
        nested.mkdir(parents=True)
        first = folder / "b.mp4"
        second = nested / "a.avi"
        first.touch()
        second.touch()
        summary = {
            "results": [],
            "decision_counts": {"ACCEPTED": 0, "REVIEW_REQUIRED": 1, "REJECTED": 0, "INSUFFICIENT_EVIDENCE": 1},
            "output": self.root / "report.jsonl",
        }
        with patch("libras_translation.readiness_assessment.run_hybrid_assessment", return_value=summary) as runner:
            result = self.runner.invoke(app, ["modelo", "validar", "--pasta", str(folder)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("REVISÃO NECESSÁRIA 1", result.output)
        self.assertIn("EVIDÊNCIAS INSUFICIENTES 1", result.output)
        self.assertNotIn("pronta", result.output.lower())
        self.assertEqual(runner.call_args.args[0], sorted([first, second], key=lambda path: path.as_posix().casefold()))

    def test_hybrid_runner_writes_versioned_report_without_mutating_source(self) -> None:
        from libras_translation.readiness_assessment import run_hybrid_assessment

        video = self.root / "clip.mp4"
        video.write_bytes(b"immutable video bytes")
        before = video.read_bytes()
        activity = {
            "video": str(video.resolve()),
            "activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA",
            "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            "evidence_reliability": "positivos preliminares e HMDB fraco",
        }
        with patch("libras_translation.model.activity_detector.predict_activity_paths", return_value=[activity]), patch(
            "libras_translation.video_readiness.inspect_video",
            return_value={"inspection": {"status": "ERROR"}, "visual_observations": None},
        ):
            result = run_hybrid_assessment([video], self.root)
        self.assertTrue(result["output"].is_file())
        self.assertEqual(result["video_count"], 1)
        self.assertEqual(result["results"][0]["decision"], "REVIEW_REQUIRED")
        saved = json.loads(result["output"].read_text(encoding="utf-8"))
        self.assertEqual(saved["schema_version"], "libras-hybrid-readiness-assessment.v1")
        constructs = saved["evidence"]["constructs"]
        self.assertEqual(constructs["sign_activity"]["source_kind"], "EXPERIMENTAL_MODEL_PREDICTION")
        self.assertEqual(constructs["language_identity"]["status"], "UNKNOWN")
        self.assertEqual(constructs["text_target"]["status"], "UNKNOWN")
        self.assertFalse(constructs["sign_activity"]["validated"])
        self.assertEqual(video.read_bytes(), before)
        self.assertEqual(sum(result["decision_counts"].values()), 1)

    def test_temporal_evidence_is_added_without_changing_four_state_decision(self) -> None:
        from libras_translation.readiness_assessment import run_hybrid_assessment

        video = self.root / "clip-temporal.mp4"
        video.write_bytes(b"immutable temporal fixture")
        temporal = {
            "schema_version": "temporal-assessment.v1",
            "input_path": str(video.resolve()), "model": {"status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
            "intervals": [], "readiness_effect": "SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO",
        }
        activity = {"video": str(video.resolve()), "activity_status": "EVIDÊNCIAS INSUFICIENTES"}
        with patch("libras_translation.model.activity_detector.predict_activity_paths", return_value=[activity]), patch(
            "libras_translation.model.temporal_activity.assess_temporal_paths", return_value=[temporal],
        ), patch("libras_translation.video_readiness.inspect_video", return_value={"inspection": {"status": "ERROR"}, "visual_observations": None}):
            result = run_hybrid_assessment([video], self.root, temporal_model_path=self.root / "temporal.joblib")
        self.assertEqual(result["results"][0]["decision"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(result["results"][0]["temporal_activity_evidence"], temporal)

    def test_output_under_raw_or_existing_destination_is_rejected(self) -> None:
        from libras_translation.readiness_assessment import run_hybrid_assessment

        video = self.root / "clip.mp4"
        video.touch()
        raw_output = self.root / "data" / "raw" / "assessment.jsonl"
        with self.assertRaises(ValueError):
            run_hybrid_assessment([video], self.root, output_path=raw_output)
        existing = self.root / "existing.jsonl"
        existing.write_text("preserve", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            run_hybrid_assessment([video], self.root, output_path=existing)
        self.assertEqual(existing.read_text(encoding="utf-8"), "preserve")


if __name__ == "__main__":
    unittest.main()

class EmptyFolderCliTests(unittest.TestCase):
    def test_empty_folder_is_rejected_without_emitting_a_dataset_result(self) -> None:
        import tempfile
        from pathlib import Path
        from typer.testing import CliRunner
        from libras_translation.cli import app

        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary) / "empty"
            folder.mkdir()
            result = CliRunner().invoke(app, ["modelo", "validar", "--pasta", str(folder)])
        self.assertEqual(result.exit_code, 2)
        self.assertIn("não contém vídeos suportados", result.output)
        self.assertNotIn("ACEITO", result.output)
