from __future__ import annotations

import unittest
from pathlib import Path
from unittest.mock import patch
from typer.testing import CliRunner

from libras_translation.cli import app


class ActivityGeneralizationCliTests(unittest.TestCase):
    def test_command_help_is_portuguese_and_scoped(self) -> None:
        result = CliRunner().invoke(app, ["modelo", "avaliar-generalizacao", "--help"])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("--features", result.output)
        self.assertIn("--inventario", result.output)
        self.assertIn("--modelo-base", result.output)
        self.assertIn("NÃO", result.output.upper())


    def test_command_invokes_audit_and_reports_non_promotion_scope(self) -> None:
        summary = {"folds": {"group-a": {}, "group-b": {}}}
        result_value = {
            "summary": summary,
            "candidate": Path("candidate.joblib"),
            "report": Path("report.json"),
            "predictions": Path("predictions.csv"),
            "manifest": Path("manifest.json"),
        }
        with patch("libras_translation.cli.run_activity_generalization", return_value=result_value) as run:
            result = CliRunner().invoke(app, [
                "modelo", "avaliar-generalizacao",
                "--features", "features.csv", "--inventario", "inventory.csv",
                "--modelo-base", "baseline.joblib", "--run-id", "unit-run",
            ])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(run.call_args.kwargs["run_id"], "unit-run")
        self.assertIn("nenhum modelo foi promovido", result.output)
        self.assertIn("não decide prontidão gloss-free", result.output)
if __name__ == "__main__":
    unittest.main()


