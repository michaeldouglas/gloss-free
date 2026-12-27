from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from libras_translation.cli import app


class IsolatedSignCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.runner = CliRunner()
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_video_command_shows_scope_and_uncalibrated_margin(self) -> None:
        video = self.root / "sample.mp4"
        video.touch()
        result_payload = {"predicted_isolated_sign_class": "Acontecer", "uncalibrated_decision_margin": 0.7}
        with patch("libras_translation.cli.predict_video", return_value=result_payload):
            result = self.runner.invoke(app, ["modelo", "prever-video", "--entrada", str(video)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("Acontecer", result.output)
        self.assertIn("não calibrada", result.output)
        self.assertIn("não identifica Libras", result.output)

    def test_folder_command_writes_jsonl_without_overwrite(self) -> None:
        source = self.root / "videos"
        source.mkdir()
        output = self.root / "resultados.jsonl"
        rows = [{"video": "a.mp4", "predicted_isolated_sign_class": "Acontecer"}]
        with patch("libras_translation.cli.predict_directory", return_value=rows):
            result = self.runner.invoke(app, ["modelo", "prever-pasta", "--entrada", str(source), "--saida", str(output)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(json.loads(output.read_text(encoding="utf-8")), rows[0])
        with patch("libras_translation.cli.predict_directory", return_value=rows):
            collision = self.runner.invoke(app, ["modelo", "prever-pasta", "--entrada", str(source), "--saida", str(output)])
        self.assertEqual(collision.exit_code, 1)

    def test_help_exposes_portuguese_commands(self) -> None:
        result = self.runner.invoke(app, ["modelo", "--help"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("treinar-isolados", result.output)
        self.assertIn("prever-video", result.output)
        self.assertIn("prever-pasta", result.output)


if __name__ == "__main__":
    unittest.main()
