from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from typer.testing import CliRunner

from libras_translation.cli import app


class TemporalActivityCliTests(unittest.TestCase):
    def test_temporal_extraction_refuses_to_process_raw_videos_on_host(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "inventory.csv"
            inventory.write_text("fixture", encoding="utf-8")
            result = CliRunner().invoke(app, [
                "modelo", "extrair-atividade-temporal", "--inventario", str(inventory),
                "--run-id", "host-guard-test",
            ])
        self.assertEqual(result.exit_code, 2)
        self.assertIn("somente dentro do container", result.output)

    def test_temporal_training_command_help_is_in_portuguese(self) -> None:
        result = CliRunner().invoke(app, ["modelo", "treinar-atividade-temporal", "--help"])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("--janelas", result.output)
        self.assertIn("candidato temporal experimental", result.output)

    def test_synthetic_video_derivation_refuses_host_execution(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            inventory = Path(directory) / "inventory.csv"
            inventory.write_text("fixture", encoding="utf-8")
            result = CliRunner().invoke(app, [
                "modelo", "derivar-misturas-temporais", "--inventario", str(inventory),
                "--run-id", "host-guard-test",
            ])
        self.assertEqual(result.exit_code, 2)
        self.assertIn("somente dentro do container", result.output)

    def test_synthetic_derivation_help_exposes_explicit_run_id(self) -> None:
        result = CliRunner().invoke(app, ["modelo", "derivar-misturas-temporais", "--help"])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("--run-id", result.output)
        self.assertIn("container fixado", result.output)


if __name__ == "__main__":
    unittest.main()
