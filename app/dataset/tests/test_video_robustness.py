from __future__ import annotations

import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from typer.testing import CliRunner

from libras_translation.cli import app
from libras_translation.model.experiment import grouped_fold_indices
from libras_translation.model.robustness import (
    CONDITIONS,
    _balanced_pilot_indices,
    filter_for_condition,
    summarize_predictions,
)


class VideoRobustnessTests(unittest.TestCase):
    def test_four_conditions_have_explicit_unvalidated_parameters(self) -> None:
        self.assertEqual(
            set(CONDITIONS),
            {"blur", "illumination", "occlusion", "temporal_rate"},
        )
        for condition in CONDITIONS:
            filter_text, parameters = filter_for_condition(condition)
            self.assertTrue(filter_text)
            self.assertTrue(parameters)
            self.assertIn("synthetic", parameters["interpretation"])

    def test_summary_reports_only_held_out_class_metrics_and_denominators(self) -> None:
        rows = pd.DataFrame(
            [
                {"condition": "clean", "true_class": "A", "predicted_class": "A", "signer": "S1", "status": "SUCCESS"},
                {"condition": "clean", "true_class": "B", "predicted_class": "A", "signer": "S2", "status": "SUCCESS"},
                {"condition": "blur", "true_class": "A", "predicted_class": "B", "signer": "S1", "status": "SUCCESS"},
                {"condition": "blur", "true_class": "B", "predicted_class": "B", "signer": "S2", "status": "SUCCESS"},
                {"condition": "blur", "true_class": "B", "predicted_class": None, "signer": "S2", "status": "ERROR"},
            ]
        )
        result = summarize_predictions(rows, ["A", "B"])
        self.assertEqual(result["clean"]["n_success"], 2)
        self.assertEqual(result["clean"]["n_failed"], 0)
        self.assertEqual(result["clean"]["accuracy"], 0.5)
        self.assertEqual(result["blur"]["n_success"], 2)
        self.assertEqual(result["blur"]["n_failed"], 1)
        self.assertEqual(result["blur"]["accuracy"], 0.5)
        self.assertNotIn("false_positive_rate", str(result).lower())
        self.assertNotIn("readiness_score", str(result).lower())

    def test_grouped_folds_keep_each_signer_on_one_side(self) -> None:
        groups = ["s1"] * 3 + ["s2"] * 3 + ["s3"] * 3 + ["s4"] * 3
        folds = grouped_fold_indices(groups, n_splits=4, random_seed=17)
        held_out = []
        for train_idx, test_idx in folds:
            train_signers = {groups[index] for index in train_idx}
            test_signers = {groups[index] for index in test_idx}
            self.assertFalse(train_signers & test_signers)
            held_out.extend(test_idx.tolist())
        self.assertEqual(sorted(held_out), list(range(len(groups))))

    def test_perturbation_pilot_is_balanced_by_class_and_signer(self) -> None:
        data = pd.DataFrame(
            [
                {"video_id": f"{signer}-{label}-{rep}", "class": label, "user_id": signer}
                for signer in ("s1", "s2")
                for label in ("A", "B")
                for rep in range(3)
            ]
        )
        indices = _balanced_pilot_indices(data, list(range(len(data))))
        selected = data.iloc[indices]
        self.assertEqual(len(selected), 4)
        self.assertEqual(selected.groupby(["class", "user_id"]).size().to_dict(),
                         {("A", "s1"): 1, ("A", "s2"): 1, ("B", "s1"): 1, ("B", "s2"): 1})
        self.assertEqual(indices.tolist(), _balanced_pilot_indices(data, list(range(len(data)))).tolist())

    def test_unknown_condition_fails_closed(self) -> None:
        with self.assertRaises(ValueError):
            filter_for_condition("crop")

    def test_portuguese_command_is_registered(self) -> None:
        result = CliRunner().invoke(app, ["modelo", "avaliar-robustez", "--help"])
        self.assertEqual(result.exit_code, 0)
        self.assertIn("Avalia classes isoladas", result.stdout)

    def test_cli_reports_real_run_location_and_limits(self) -> None:
        mocked = {
            "metrics": {"clean": {"accuracy": 0.5, "n_success": 2, "n_failed": 0}},
            "report": Path("resultado.json"),
            "raw_inputs_unchanged": True,
        }
        with patch("libras_translation.cli.run_robustness_experiment", return_value=mocked):
            result = CliRunner().invoke(app, ["modelo", "avaliar-robustez"])
        self.assertEqual(result.exit_code, 0, result.stdout)
        self.assertIn("Dados originais e manifests inalterados: sim", result.stdout)
        self.assertIn("resultado.json", result.stdout)
        self.assertIn("não estima falsos positivos/negativos", result.stdout.lower())

    def test_cli_failure_is_nonzero_and_in_portuguese(self) -> None:
        with patch("libras_translation.cli.run_robustness_experiment", side_effect=FileNotFoundError("dados ausentes")):
            result = CliRunner().invoke(app, ["modelo", "avaliar-robustez"])
        self.assertEqual(result.exit_code, 1)
        self.assertIn("Falha na avaliação experimental", result.output)


if __name__ == "__main__":
    unittest.main()

