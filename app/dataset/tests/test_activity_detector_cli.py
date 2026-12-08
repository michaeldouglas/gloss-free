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

    def test_video_command_reports_activity_scope_and_saves_jsonl(self) -> None:
        video = self.root / "video.mp4"
        video.touch()
        output = self.root / "prediction.jsonl"
        row = {
            "video": str(video),
            "activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA",
            "probability_preliminary_sign_activity_uncalibrated": 0.72,
            "diagnostics": {"pose_frame_coverage": 1.0},
            "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            "scope": ["does not identify Libras", "does not establish readiness"],
        }
        with patch("libras_translation.cli.predict_activity_paths", return_value=[row]):
            result = self.runner.invoke(app, ["modelo", "validar", "--video", str(video), "--saida", str(output)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("não identifica Libras", result.output)
        self.assertTrue(output.is_file())
        self.assertEqual(json.loads(output.read_text(encoding="utf-8")), row)

    def test_folder_command_processes_supported_videos_recursively(self) -> None:
        folder = self.root / "dataset"
        nested = folder / "nested"
        nested.mkdir(parents=True)
        first = folder / "one.mp4"
        second = nested / "two.avi"
        first.touch()
        second.touch()
        row = {"video": str(first), "activity_status": "EVIDÊNCIAS INSUFICIENTES", "reason": "POSE_NOT_DETECTED"}
        with patch("libras_translation.cli.predict_activity_paths", return_value=[row]) as predict:
            result = self.runner.invoke(app, ["modelo", "validar", "--pasta", str(folder)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(predict.call_args.args[0], sorted([first, second]))
        self.assertIn("EVIDÊNCIAS INSUFICIENTES", result.output)
        self.assertIn("não identifica Libras", result.output)


if __name__ == "__main__":
    unittest.main()
