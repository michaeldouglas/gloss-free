from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from libras_translation.cli import app


class LibrasIdentificationCliTests(unittest.TestCase):
    def setUp(self) -> None:
        self.runner = CliRunner()
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def test_video_command_uses_portuguese_options_and_explains_limits(self) -> None:
        video = self.root / "video.mp4"
        video.touch()
        prediction = {
            "status": "LIBRAS_EVIDENCE", "activity_detection": {"status": "CANDIDATE_ACTIVITY"},
            "confidence_status": "UNCALIBRATED", "limitations": [],
        }
        with patch("libras_translation.cli._load_evolved_libras_model") as loader:
            model = loader.return_value
            model.predict_video.return_value = prediction
            result = self.runner.invoke(app, ["modelo", "identificar-video", "--video", str(video)])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("Há evidência compatível", result.output)
        self.assertIn("não validado cientificamente", result.output)
        loader.assert_called_once()
        model.predict_video.assert_called_once()

    def test_folder_command_reports_one_output_path_and_counts(self) -> None:
        folder = self.root / "videos"
        folder.mkdir()
        output = self.root / "relatorio.json"
        report = {"video_count": 2, "status_counts": {"LIBRAS_EVIDENCE": 1, "INSUFFICIENT_EVIDENCE": 1}}
        with patch("libras_translation.cli._load_evolved_libras_model") as loader:
            model = loader.return_value
            model.predict_folder.return_value = report
            result = self.runner.invoke(app, [
                "modelo", "identificar-pasta", "--pasta", str(folder), "--saida", str(output),
            ])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("Vídeos avaliados: 2", result.output)
        self.assertIn("Relatório único:", result.output)
        model.predict_folder.assert_called_once()


if __name__ == "__main__":
    unittest.main()
