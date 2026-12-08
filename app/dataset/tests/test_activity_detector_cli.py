from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from libras_translation.cli import app


class ActivityDetectorCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.runner = CliRunner()
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_requires_exactly_one_input_mode(self) -> None:
        result = self.runner.invoke(app, ["modelo", "validar"])
        self.assertEqual(result.exit_code, 2)
        self.assertIn("--video ou --pasta", result.output)

    def test_video_command_reports_activity_scope_and_saves_hybrid_jsonl(self) -> None:
        video = self.root / "video.mp4"
        video.touch()
        output = self.root / "assessment.jsonl"
        row = {
            "video": str(video),
            "activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA",
            "probability_preliminary_sign_activity_uncalibrated": 0.72,
            "diagnostics": {"pose_frame_coverage": 1.0},
            "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            "evidence_reliability": "preliminary/weak",
            "scope": ["does not identify Libras", "does not establish readiness"],
        }
        with patch("libras_translation.model.activity_detector.predict_activity_paths", return_value=[row]), patch(
            "libras_translation.video_readiness.inspect_video",
            return_value={"inspection": {"status": "ERROR"}, "visual_observations": None},
        ):
            result = self.runner.invoke(app, ["modelo", "validar", "--video", str(video), "--saida", str(output)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("não identifica Libras", result.output)
        self.assertTrue(output.is_file())
        record = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(record["activity_prediction"]["activity_status"], row["activity_status"])
        self.assertEqual(record["decision"], "REVIEW_REQUIRED")
        self.assertEqual(record["model_validation_status"], row["scientific_status"])
        self.assertNotIn("score", record)

    def test_folder_command_processes_supported_videos_recursively(self) -> None:
        folder = self.root / "dataset"
        nested = folder / "nested"
        nested.mkdir(parents=True)
        first = folder / "one.mp4"
        second = nested / "two.avi"
        first.touch()
        second.touch()
        output = self.root / "folder.jsonl"
        row = {
            "video": str(first.resolve()),
            "activity_status": "EVIDÊNCIAS INSUFICIENTES",
            "reason": "POSE_NOT_DETECTED",
            "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        }
        with patch("libras_translation.model.activity_detector.predict_activity_paths", return_value=[row]) as predict, patch(
            "libras_translation.video_readiness.inspect_video",
            return_value={"inspection": {"status": "ERROR"}, "visual_observations": None},
        ):
            result = self.runner.invoke(app, ["modelo", "validar", "--pasta", str(folder), "--saida", str(output)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(predict.call_args.args[0], sorted([first.resolve(), second.resolve()], key=lambda path: path.as_posix().casefold()))
        self.assertIn("EVIDÊNCIAS INSUFICIENTES", result.output)
        self.assertIn("não identifica Libras", result.output)
        records = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()]
        self.assertEqual(len(records), 2)
        expected_paths = sorted([first.resolve(), second.resolve()], key=lambda path: path.as_posix().casefold())
        self.assertEqual([Path(row["source"]["path"]) for row in records], expected_paths)


if __name__ == "__main__":
    unittest.main()
