from __future__ import annotations

import unittest
import json
import tempfile
from pathlib import Path

import joblib
from sklearn.linear_model import LogisticRegression

import numpy as np
import pandas as pd

from libras_translation.model.activity_generalization import (
    build_signer_folds,
    group_balanced_sample_weights,
    summarize_group_metrics,
    _load_and_validate_table,
    run_activity_generalization,
    EXPERIMENTAL_STATUS,
)


def _row(source, source_id, signer, role, reliability, group, fingerprint, partition="train", status="SUCCESS"):
    return {
        "source_dataset": source,
        "source_id": source_id,
        "source_label": source_id,
        "partition": partition,
        "signer_id": signer,
        "source_group": group,
        "signer_group": None if signer == "UNKNOWN" else f"{source}:{signer}",
        "balance_group": f"{source}:{group}",
        "split_group": f"{source}:{group}",
        "sha256": fingerprint,
        "supervision_role": role,
        "evidence_reliability": reliability,
        "feature_status": status,
        "feature_json": "[0.0, 0.0]" if status == "SUCCESS" else None,
    }


class ActivityGeneralizationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.rows = pd.DataFrame([
            _row("minds-libras-raw", "m1", "minds:signer-a", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", "minds:signer-a", "sha-a1"),
            _row("minds-libras-raw", "m2", "minds:signer-a", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", "minds:signer-a", "sha-a2", status="INSUFFICIENT_EVIDENCE"),
            _row("minds-libras-raw", "m3", "minds:signer-b", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", "minds:signer-b", "sha-b1"),
            _row("v-librasil-raw", "v1", "vlibrasil:articulador-1", "PRELIMINARY_POSITIVE", "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE", "vlibrasil:articulador-1", "sha-v1"),
            _row("HMDB51", "h1", "UNKNOWN", "WEAK_NEGATIVE_CANDIDATE", "WEAK_NEGATIVE_CANDIDATE", "hmdb:source-1", "sha-h1"),
            _row("HMDB51", "h2", "UNKNOWN", "WEAK_NEGATIVE_CANDIDATE", "WEAK_NEGATIVE_CANDIDATE", "hmdb:source-1", "sha-h2"),
            _row("HMDB51", "h3", "UNKNOWN", "WEAK_NEGATIVE_CANDIDATE", "WEAK_NEGATIVE_CANDIDATE", "hmdb:source-2", "sha-h3"),
        ])

    def test_folds_hold_out_every_positive_signer_without_group_or_hash_overlap(self) -> None:
        folds = build_signer_folds(self.rows)
        self.assertEqual({fold["heldout_group"] for fold in folds}, {"minds-libras-raw:minds:signer-a", "minds-libras-raw:minds:signer-b", "v-librasil-raw:vlibrasil:articulador-1"})
        for fold in folds:
            fit, heldout = fold["fit"], fold["heldout"]
            self.assertFalse(set(fit.split_group) & set(heldout.split_group))
            self.assertFalse(set(fit.sha256) & set(heldout.sha256))
            self.assertNotIn(fold["heldout_group"], set(fit.signer_group))
            self.assertEqual(set(fit.partition), {"train"})
            self.assertEqual(set(heldout.partition), {"train"})
            self.assertEqual(len(fold["excluded"]), 1 if fold["heldout_group"].endswith("signer-a") else 0)

    def test_duplicate_fingerprint_across_signer_groups_fails_closed(self) -> None:
        bad = self.rows.copy()
        bad.loc[bad.source_id.eq("m3"), "sha256"] = "sha-a1"
        with self.assertRaisesRegex(ValueError, "(?i)fingerprint|duplicat|overlap"):
            build_signer_folds(bad)

    def test_group_weights_equalize_groups_within_reliability_class(self) -> None:
        selected = self.rows[self.rows.feature_status.eq("SUCCESS")].reset_index(drop=True)
        selected["target"] = selected.supervision_role.map({"PRELIMINARY_POSITIVE": "SIGN_ACTIVITY_PRELIMINARY", "WEAK_NEGATIVE_CANDIDATE": "HMDB_WEAK_NEGATIVE_CANDIDATE"})
        weights = group_balanced_sample_weights(selected)
        selected = selected.assign(weight=weights)
        positive = selected[selected.evidence_reliability.eq("SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE")]
        negative = selected[selected.evidence_reliability.eq("WEAK_NEGATIVE_CANDIDATE")]
        positive_mass = positive.groupby("balance_group").weight.sum()
        negative_mass = negative.groupby("balance_group").weight.sum()
        self.assertTrue(np.allclose(positive_mass.to_numpy(), np.repeat(positive_mass.iloc[0], len(positive_mass))))
        self.assertTrue(np.allclose(negative_mass.to_numpy(), np.repeat(negative_mass.iloc[0], len(negative_mass))))
        self.assertTrue(np.isfinite(weights).all())
        self.assertTrue((weights > 0).all())

    def test_missing_class_metrics_are_not_filled_with_zero(self) -> None:
        metrics = summarize_group_metrics(
            ["SIGN_ACTIVITY_PRELIMINARY"] * 3,
            ["SIGN_ACTIVITY_PRELIMINARY", "HMDB_WEAK_NEGATIVE_CANDIDATE", "SIGN_ACTIVITY_PRELIMINARY"],
        )
        self.assertIsNone(metrics["balanced_accuracy"])
        self.assertEqual(metrics["balanced_accuracy_status"], "NOT_ESTIMABLE_SINGLE_CLASS")
        self.assertAlmostEqual(metrics["preliminary_positive_recall"], 2 / 3)
        self.assertEqual(metrics["n"], 3)


    def test_baseline_metadata_hash_mismatch_fails_before_creating_run_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            features = root / "features.csv"
            inventory = root / "inventory.csv"
            baseline = root / "baseline.joblib"
            features.write_text("placeholder", encoding="utf-8")
            inventory.write_text("placeholder", encoding="utf-8")
            joblib.dump(LogisticRegression(C=10, class_weight="balanced"), baseline)
            baseline.with_suffix(".json").write_text(json.dumps({
                "status": EXPERIMENTAL_STATUS,
                "model_artifact_sha256": "wrong",
                "input_feature_width": 19,
            }), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Hash do baseline"):
                run_activity_generalization(features, inventory, baseline, root, run_id="unit-run")
            self.assertFalse((root / "data" / "processed" / "signing-activity" / "unit-run").exists())
    def test_feature_manifest_inventory_hash_mismatch_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            features = root / "features.csv"
            inventory = root / "inventory.csv"
            feature_row = self.rows.iloc[0].to_dict()
            feature_row.pop("signer_group", None)
            feature_row.pop("balance_group", None)
            pd.DataFrame([feature_row]).to_csv(features, index=False)
            inventory_row = {
                "source_dataset": feature_row["source_dataset"],
                "source_id": feature_row["source_id"],
                "source_label": feature_row["source_label"],
                "signer_id": feature_row["signer_id"],
                "source_group": feature_row["source_group"],
                "sha256": feature_row["sha256"],
                "partition": feature_row["partition"],
                "supervision_role": feature_row["supervision_role"],
                "evidence_reliability": feature_row["evidence_reliability"],
                "split_group": feature_row["split_group"],
            }
            pd.DataFrame([inventory_row]).to_csv(inventory, index=False)
            features.with_suffix(".manifest.json").write_text(json.dumps({"input_inventory_sha256": "wrong"}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Fingerprint do inventário"):
                _load_and_validate_table(features, inventory)
if __name__ == "__main__":
    unittest.main()











