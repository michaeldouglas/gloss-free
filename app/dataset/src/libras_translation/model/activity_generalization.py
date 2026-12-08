from __future__ import annotations

import hashlib
import json
import platform
import re
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, precision_recall_fscore_support

from .activity_detector import EXPERIMENTAL_STATUS

POSITIVE_ROLE = "PRELIMINARY_POSITIVE"
NEGATIVE_ROLE = "WEAK_NEGATIVE_CANDIDATE"
POSITIVE_LABEL = "SIGN_ACTIVITY_PRELIMINARY"
NEGATIVE_LABEL = "HMDB_WEAK_NEGATIVE_CANDIDATE"
FEATURE_WIDTH = 19
C_VALUE = 10.0
RANDOM_SEED = 20261206


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _target_for_role(role: str) -> str | None:
    if role == POSITIVE_ROLE:
        return POSITIVE_LABEL
    if role == NEGATIVE_ROLE:
        return NEGATIVE_LABEL
    return None


def _supervised_rows(table: pd.DataFrame) -> pd.DataFrame:
    required = {
        "source_dataset", "source_id", "partition", "supervision_role", "evidence_reliability",
        "split_group", "sha256", "feature_status", "feature_json", "signer_id", "source_group",
    }
    missing = required - set(table.columns)
    if missing:
        raise ValueError(f"Campos ausentes na tabela de generalização: {sorted(missing)}")
    rows = table.copy()
    rows["target"] = rows.supervision_role.map(_target_for_role)
    rows = rows[rows.target.notna()].copy()
    rows["signer_group"] = np.where(
        rows.supervision_role.eq(POSITIVE_ROLE),
        rows.source_dataset.astype(str) + ":" + rows.signer_id.fillna("").astype(str),
        None,
    )
    if rows.loc[rows.supervision_role.eq(POSITIVE_ROLE), "signer_id"].fillna("").eq("").any():
        raise ValueError("Exemplo positivo sem signer_id; não é possível criar grupos sem vazamento")
    rows["balance_group"] = np.where(
        rows.supervision_role.eq(POSITIVE_ROLE),
        rows.signer_group,
        rows.source_dataset.astype(str) + ":" + rows.source_group.fillna("").astype(str),
    )
    if rows.balance_group.fillna("").eq("").any():
        raise ValueError("Exemplo sem grupo de balanceamento")
    return rows


def build_signer_folds(table: pd.DataFrame) -> list[dict]:
    """Build deterministic training-only folds, holding each positive signer group out."""
    rows = _supervised_rows(table)
    train_rows = rows[rows.partition.eq("train")].copy()
    if train_rows.empty:
        raise ValueError("A partição de treino está vazia")
    if train_rows.sha256.fillna("").eq("").any():
        raise ValueError("Fingerprint ausente no treino")
    duplicate_hashes = train_rows[train_rows.sha256.duplicated(keep=False)]
    if not duplicate_hashes.empty:
        duplicate_groups = duplicate_hashes.groupby("sha256").split_group.nunique()
        if duplicate_groups.gt(1).any():
            raise ValueError("Fingerprint duplicado em grupos de origem distintos")
    positive = train_rows[train_rows.target.eq(POSITIVE_LABEL)]
    signer_groups = sorted(positive.signer_group.dropna().unique().tolist())
    if len(signer_groups) < 2:
        raise ValueError("LOPO requer ao menos dois grupos positivos de sinalizadores")
    folds = []
    for signer_group in signer_groups:
        heldout_all = positive[positive.signer_group.eq(signer_group)].copy()
        fit_all = train_rows[~train_rows.signer_group.eq(signer_group)].copy()
        heldout = heldout_all[heldout_all.feature_status.eq("SUCCESS")].copy()
        excluded = heldout_all[~heldout_all.feature_status.eq("SUCCESS")].copy()
        fit = fit_all[fit_all.feature_status.eq("SUCCESS")].copy()
        if heldout.empty:
            raise ValueError(f"Grupo sem features utilizáveis: {signer_group}")
        if set(fit.target.unique()) != {POSITIVE_LABEL, NEGATIVE_LABEL}:
            raise ValueError(f"Fold {signer_group} não tem ambas as classes no conjunto de ajuste")
        if set(fit.split_group) & set(heldout.split_group):
            raise ValueError(f"Vazamento de split_group no fold {signer_group}")
        if set(fit.sha256) & set(heldout.sha256):
            raise ValueError(f"Vazamento de fingerprint no fold {signer_group}")
        if set(fit.signer_group.dropna()) & {signer_group}:
            raise ValueError(f"Vazamento de signer_group no fold {signer_group}")
        folds.append({
            "fold_id": signer_group,
            "heldout_group": signer_group,
            "fit": fit,
            "heldout": heldout,
            "excluded": excluded,
            "heldout_total": heldout_all,
        })
    return folds


def group_balanced_sample_weights(rows: pd.DataFrame) -> np.ndarray:
    """Equalize group mass within evidence class; keep the model's class_weight policy separate."""
    required = {"target", "balance_group"}
    if not required.issubset(rows.columns):
        raise ValueError(f"Campos ausentes para pesos por grupo: {sorted(required - set(rows.columns))}")
    labels = rows.target.astype(str)
    group_ids = rows.balance_group.fillna("").astype(str)
    if labels.empty or labels.eq("").any() or group_ids.eq("").any():
        raise ValueError("Rótulo ou grupo vazio ao calcular pesos")
    weights = np.zeros(len(rows), dtype=np.float64)
    for label in sorted(labels.unique()):
        label_mask = labels.eq(label).to_numpy()
        label_rows = rows.loc[label_mask]
        groups = label_rows.balance_group.astype(str)
        counts = groups.value_counts()
        class_row_count = int(label_mask.sum())
        class_group_count = int(len(counts))
        weights[label_mask] = np.asarray([
            class_row_count / (class_group_count * counts[group]) for group in groups
        ], dtype=np.float64)
    if not np.isfinite(weights).all() or (weights <= 0).any():
        raise ValueError("Pesos por grupo devem ser finitos e positivos")
    return weights


def summarize_group_metrics(y_true: list[str] | np.ndarray, y_pred: list[str] | np.ndarray) -> dict:
    true = np.asarray(y_true, dtype=str)
    pred = np.asarray(y_pred, dtype=str)
    if true.shape != pred.shape or true.ndim != 1:
        raise ValueError("Rótulos verdadeiros e previstos devem ser vetores do mesmo tamanho")
    if not len(true):
        return {
            "n": 0, "balanced_accuracy": None, "balanced_accuracy_status": "NOT_ESTIMABLE_NO_EXAMPLES",
            "preliminary_positive_recall": None, "weak_candidate_rejection_rate": None,
            "confusion_matrix_labels": [], "confusion_matrix": [],
        }
    labels_present = sorted(np.unique(true).tolist())
    if len(labels_present) >= 2:
        balanced = float(balanced_accuracy_score(true, pred))
        balanced_status = "ESTIMABLE_AGAINST_DECLARED_LABELS"
    else:
        balanced = None
        balanced_status = "NOT_ESTIMABLE_SINGLE_CLASS"
    positive_mask = true == POSITIVE_LABEL
    negative_mask = true == NEGATIVE_LABEL
    positive_recall = float(np.mean(pred[positive_mask] == POSITIVE_LABEL)) if positive_mask.any() else None
    negative_rejection = float(np.mean(pred[negative_mask] == NEGATIVE_LABEL)) if negative_mask.any() else None
    labels = [NEGATIVE_LABEL, POSITIVE_LABEL]
    matrix = confusion_matrix(true, pred, labels=labels).tolist()
    precision, recall, f1, support = precision_recall_fscore_support(
        true, pred, labels=labels, zero_division=0,
    )
    per_label = {
        label: {
            "precision_against_declared_label": float(precision[index]),
            "recall_against_declared_label": float(recall[index]),
            "f1_against_declared_label": float(f1[index]),
            "support": int(support[index]),
        }
        for index, label in enumerate(labels)
    }
    return {
        "n": int(len(true)),
        "balanced_accuracy": balanced,
        "balanced_accuracy_status": balanced_status,
        "preliminary_positive_recall": positive_recall,
        "weak_candidate_rejection_rate": negative_rejection,
        "confusion_matrix_labels": labels,
        "confusion_matrix": matrix,
        "per_label": per_label,
        "label_interpretation": "Conditional on preliminary-positive and weak-candidate source labels; not gold-reference error rates.",
    }


def _feature_matrix(rows: pd.DataFrame) -> np.ndarray:
    vectors = []
    for row_index, value in rows.feature_json.items():
        try:
            vector = np.asarray(json.loads(value), dtype=np.float64)
        except (TypeError, json.JSONDecodeError) as exc:
            raise ValueError(f"Feature JSON inválido na linha {row_index}") from exc
        if vector.shape != (FEATURE_WIDTH,) or not np.isfinite(vector).all():
            raise ValueError(f"Feature deve ter {FEATURE_WIDTH} valores finitos na linha {row_index}")
        vectors.append(vector)
    if not vectors:
        return np.empty((0, FEATURE_WIDTH), dtype=np.float64)
    return np.vstack(vectors)


def _fit_estimator(rows: pd.DataFrame, *, group_balanced: bool) -> LogisticRegression:
    if rows.target.nunique() != 2:
        raise ValueError("O ajuste exige as duas classes declaradas")
    classifier = LogisticRegression(
        C=C_VALUE, class_weight="balanced", max_iter=2000, random_state=RANDOM_SEED,
    )
    X = _feature_matrix(rows)
    y = rows.target.astype(str).to_numpy()
    if group_balanced:
        classifier.fit(X, y, sample_weight=group_balanced_sample_weights(rows))
    else:
        classifier.fit(X, y)
    return classifier


def _predict(classifier, rows: pd.DataFrame, *, variant: str, stage: str, group_id: str | None = None) -> list[dict]:
    if rows.empty:
        return []
    X = _feature_matrix(rows)
    predicted = classifier.predict(X)
    probabilities = classifier.predict_proba(X)
    positive_column = list(classifier.classes_).index(POSITIVE_LABEL)
    output = []
    for index, (_, row) in enumerate(rows.iterrows()):
        output.append({
            "evaluation_stage": stage,
            "fold_id": group_id,
            "model_variant": variant,
            "source_dataset": row.source_dataset,
            "source_id": row.source_id,
            "sha256": row.sha256,
            "partition": row.partition,
            "signer_group": row.signer_group,
            "source_group": row.source_group,
            "split_group": row.split_group,
            "evidence_reliability": row.evidence_reliability,
            "source_target": row.target,
            "predicted_label": str(predicted[index]),
            "probability_preliminary_sign_activity_uncalibrated": float(probabilities[index, positive_column]),
        })
    return output


def _metrics_by_group(predictions: list[dict], group_keys: list[str], *, non_null_first: bool = False) -> dict:
    frame = pd.DataFrame(predictions)
    output = {}
    if frame.empty:
        return output
    if non_null_first:
        frame = frame[frame[group_keys[0]].notna()]
    if frame.empty:
        return output
    for key, group in frame.groupby(group_keys, dropna=False, sort=True):
        key_values = key if isinstance(key, tuple) else (key,)
        output["|".join(str(value) for value in key_values)] = summarize_group_metrics(
            group.source_target.tolist(), group.predicted_label.tolist(),
        )
    return output


def _load_and_validate_table(features_csv: Path, inventory_csv: Path) -> tuple[pd.DataFrame, dict]:
    features = pd.read_csv(features_csv)
    inventory = pd.read_csv(inventory_csv, dtype={"source_dataset": str, "source_id": str})
    if inventory.duplicated(["source_dataset", "source_id"]).any():
        raise ValueError("Inventário tem IDs duplicados dentro da fonte")
    if not {"source_dataset", "source_id", "source_label", "signer_id", "source_group", "sha256"}.issubset(inventory.columns):
        raise ValueError("Inventário não contém signer, source_group e fingerprint necessários")
    inventory_columns = ["source_dataset", "source_id", "source_label", "signer_id", "source_group", "sha256", "partition", "supervision_role", "evidence_reliability", "split_group"]
    joined = features.merge(
        inventory[inventory_columns],
        on=["source_dataset", "source_id"], how="left", validate="many_to_one", suffixes=("_feature", "_inventory"),
        indicator=True,
    )
    if not joined._merge.eq("both").all():
        raise ValueError("Há features sem correspondência no inventário congelado")
    for field in ("source_label", "sha256", "partition", "supervision_role", "evidence_reliability", "split_group"):
        feature_field, inventory_field = f"{field}_feature", f"{field}_inventory"
        if feature_field in joined and inventory_field in joined:
            if not joined[feature_field].fillna("").eq(joined[inventory_field].fillna("")).all():
                raise ValueError(f"Campo {field} da feature difere do inventário congelado")
            joined[field] = joined[inventory_field]
            joined = joined.drop(columns=[feature_field, inventory_field])
        elif inventory_field in joined:
            joined[field] = joined[inventory_field]
            joined = joined.drop(columns=[inventory_field])
    joined = joined.drop(columns=["_merge"])
    manifest_path = features_csv.with_suffix(".manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}
    inventory_digest = sha256_file(inventory_csv)
    declared_digest = manifest.get("input_inventory_sha256")
    if declared_digest and declared_digest != inventory_digest:
        raise ValueError("Fingerprint do inventário não corresponde ao manifesto de features")
    return _supervised_rows(joined), {
        "features_sha256": sha256_file(features_csv),
        "inventory_sha256": inventory_digest,
        "feature_manifest_path": str(manifest_path) if manifest_path.is_file() else None,
        "feature_manifest_sha256": sha256_file(manifest_path) if manifest_path.is_file() else None,
        "feature_manifest": manifest,
    }


def _scoped_predictions(rows: pd.DataFrame, classifier, variant: str, stage: str) -> list[dict]:
    success = rows[rows.feature_status.eq("SUCCESS")]
    return _predict(classifier, success, variant=variant, stage=stage)


def run_activity_generalization(
    features_csv: Path,
    inventory_csv: Path,
    baseline_path: Path,
    app_root: Path,
    *,
    run_id: str,
    output_dir: Path | None = None,
) -> dict:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,79}", run_id):
        raise ValueError("run_id deve conter somente letras, números, hífen ou sublinhado")
    for path in (features_csv, inventory_csv, baseline_path):
        if not path.is_file():
            raise FileNotFoundError(path)
    baseline_hash_before = sha256_file(baseline_path)
    baseline_metadata_path = baseline_path.with_suffix(".json")
    if not baseline_metadata_path.is_file():
        raise FileNotFoundError(f"Metadados ausentes para o baseline: {baseline_metadata_path}")
    baseline_metadata = json.loads(baseline_metadata_path.read_text(encoding="utf-8"))
    if baseline_metadata.get("status") != EXPERIMENTAL_STATUS:
        raise ValueError("Baseline não tem o estado experimental esperado")
    if baseline_metadata.get("model_artifact_sha256") != baseline_hash_before:
        raise ValueError("Hash do baseline diverge dos metadados congelados")
    if baseline_metadata.get("input_feature_width") != FEATURE_WIDTH:
        raise ValueError("Schema do baseline não tem 19 features")
    baseline = joblib.load(baseline_path)
    params = baseline.get_params()
    if float(params.get("C", -1)) != C_VALUE or params.get("class_weight") != "balanced":
        raise ValueError("Baseline não corresponde à configuração full-v2 congelada C=10 / class_weight=balanced")
    table, input_hashes = _load_and_validate_table(features_csv, inventory_csv)
    train_rows = table[table.partition.eq("train")].copy()
    validation_rows = table[table.partition.eq("validation")].copy()
    test_rows = table[table.partition.eq("test")].copy()
    if any(frame.empty for frame in (train_rows, validation_rows, test_rows)):
        raise ValueError("Cache deve conter treino, validação e teste congelados")
    folds = build_signer_folds(table)
    model_dir = app_root / "model"
    candidate_path = model_dir / f"signing-activity-group-balanced-experimental-{run_id}.joblib"
    candidate_meta_path = candidate_path.with_suffix(".json")
    candidate_card_path = candidate_path.with_suffix(".md")
    processed_root = (app_root / "data" / "processed" / "signing-activity").resolve()
    if output_dir is None:
        output_root = processed_root / run_id
    else:
        output_root = output_dir if output_dir.is_absolute() else app_root / output_dir
        output_root = output_root.resolve()
        if not output_root.is_relative_to(processed_root):
            raise ValueError("A saída deve ficar sob app/data/processed/signing-activity/")
    for path in (candidate_path, candidate_meta_path, candidate_card_path, output_root):
        if path.exists():
            raise FileExistsError(path)
    output_root.mkdir(parents=True)
    model_dir.mkdir(parents=True, exist_ok=True)

    fold_predictions: list[dict] = []
    fold_metrics: dict = {}
    for fold in folds:
        fold_metrics[fold["fold_id"]] = {"excluded_insufficient_evidence": int(len(fold["excluded"]))}
        for variant, group_balanced in (("FROZEN_BASELINE_CONFIGURATION", False), ("GROUP_BALANCED_CANDIDATE", True)):
            fitted = _fit_estimator(fold["fit"], group_balanced=group_balanced)
            rows = _predict(fitted, fold["heldout"], variant=variant, stage="LOPO_TRAIN", group_id=fold["fold_id"])
            fold_predictions.extend(rows)
            metric = summarize_group_metrics(
                [row["source_target"] for row in rows], [row["predicted_label"] for row in rows],
            )
            metric["n_total_in_group"] = int(len(fold["heldout_total"]))
            metric["n_insufficient_evidence"] = int(len(fold["excluded"]))
            metric["pose_feature_coverage"] = float(len(fold["heldout"]) / max(1, len(fold["heldout_total"])))
            fold_metrics[fold["fold_id"]][variant] = metric

    candidate = _fit_estimator(train_rows[train_rows.feature_status.eq("SUCCESS")], group_balanced=True)
    candidate_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(candidate, candidate_path, compress=3)
    candidate_hash = sha256_file(candidate_path)
    fixed_partition_predictions: list[dict] = []
    partition_metrics: dict = {}
    for partition_name, partition_rows in (("VALIDATION_DIAGNOSTIC", validation_rows), ("LOCKED_TEST_ONCE", test_rows)):
        partition_metrics[partition_name] = {}
        for variant, classifier in (("FROZEN_BASELINE", baseline), ("GROUP_BALANCED_CANDIDATE", candidate)):
            predictions = _scoped_predictions(partition_rows, classifier, variant, partition_name)
            fixed_partition_predictions.extend(predictions)
            partition_metrics[partition_name][variant] = {
                "overall": summarize_group_metrics(
                    [row["source_target"] for row in predictions], [row["predicted_label"] for row in predictions],
                ),
                "by_source_and_reliability": _metrics_by_group(predictions, ["source_dataset", "evidence_reliability"]),
                "by_signer_group": _metrics_by_group(predictions, ["signer_group"], non_null_first=True),
                "n_insufficient_evidence": int((partition_rows.feature_status != "SUCCESS").sum()),
                "n_total_supervised_rows": int(len(partition_rows)),
            }

    baseline_hash_after = sha256_file(baseline_path)
    if baseline_hash_after != baseline_hash_before:
        raise RuntimeError("O artefato baseline mudou durante a auditoria")
    fold_frame = pd.DataFrame(fold_predictions)
    partition_frame = pd.DataFrame(fixed_partition_predictions)
    all_predictions = pd.concat([fold_frame, partition_frame], ignore_index=True)
    predictions_path = output_root / "generalization-fold-predictions.csv"
    all_predictions.to_csv(predictions_path, index=False)
    report = {
        "run_id": run_id,
        "status": EXPERIMENTAL_STATUS,
        "baseline_artifact": str(baseline_path),
        "baseline_sha256_before": baseline_hash_before,
        "baseline_sha256_after": baseline_hash_after,
        "candidate_artifact": str(candidate_path),
        "candidate_sha256": candidate_hash,
        "candidate_promoted": False,
        "candidate_is_cli_default": False,
        "configurations": {
            "baseline": {"estimator": "LogisticRegression", "C": C_VALUE, "class_weight": "balanced", "random_seed": RANDOM_SEED},
            "candidate": {
                "estimator": "LogisticRegression", "C": C_VALUE, "class_weight": "balanced", "random_seed": RANDOM_SEED,
                "sample_weight": "class_row_count / (class_group_count * rows_in_group); group mass equalized within each class",
            },
        },
        "input_hashes": input_hashes,
        "folds": fold_metrics,
        "validation_and_locked_test": partition_metrics,
        "row_counts": table.groupby(["partition", "evidence_reliability"]).size().unstack(fill_value=0).to_dict(),
        "fold_protocol": "Leave each positive signer group out of fitting, using successful training-partition rows only. HMDB weak candidates remain in the fold fit; folds estimate held-out positive-signer recall only, not negative transfer in Libras domains.",
        "test_policy": "Both fixed configurations were frozen before the locked test partition was evaluated once. No test result selected or tuned a candidate.",
        "label_limits": "Preliminary positives and HMDB weak-negative candidates only; no independently reviewed or specialist-reference examples. Metrics are conditional on declared labels, not gold-reference FP/FN rates.",
        "decision_limits": ["does not identify Libras", "does not assess linguistic validity", "does not validate text targets", "does not decide gloss-free readiness", "probabilities are uncalibrated", "no candidate is promoted"],
        "raw_sources_read_or_written": False,
        "software_versions": {"python": platform.python_version(), "numpy": np.__version__, "pandas": pd.__version__, "scikit_learn": __import__("sklearn").__version__, "joblib": joblib.__version__},
    }
    report_path = output_root / "comparison-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    candidate_metadata = {
        "status": EXPERIMENTAL_STATUS,
        "model_version": "mediapipe-local-activity-features-v2-square-letterbox",
        "scope": "experimental group-balanced comparison candidate; not the default inference model",
        "scope_limits": report["decision_limits"],
        "input_feature_width": FEATURE_WIDTH,
        "feature_names": baseline_metadata.get("feature_names", []),
        "estimator": report["configurations"]["candidate"],
        "training_partition_only": True,
        "training_inventory_sha256": input_hashes["inventory_sha256"],
        "feature_cache_sha256": input_hashes["features_sha256"],
        "baseline_artifact_sha256": baseline_hash_before,
        "candidate_artifact_sha256": candidate_hash,
        "implementation_sha256": sha256_file(Path(__file__)),
        "software_versions": report["software_versions"],
        "pretrained_feature_extractors": baseline_metadata.get("pretrained_feature_extractors", {}),
        "restricted_transfer_candidate_not_used": baseline_metadata.get("restricted_transfer_candidate_not_used", {}),
        "run_id": run_id,
        "candidate_promoted": False,
        "candidate_is_cli_default": False,
        "researcher_reviewed_examples": 0,
        "specialist_reference_examples": 0,
        "label_interpretation": report["label_limits"],
    }
    candidate_meta_path.write_text(json.dumps(candidate_metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    candidate_card_path.write_text(
        "\n".join([
            f"# {candidate_path.stem}", "", f"Status: `{EXPERIMENTAL_STATUS}`.", "",
            "This group-balanced candidate is an experimental comparison artifact. It is not selected as a winner and does not replace the feature 011 baseline.", "",
            "Training uses only the existing training partition. Validation and test rows are not used for fitting; the test set is evaluated after the fixed configurations are frozen.", "",
            "All reported errors are conditional on preliminary-positive and weak-HMDB labels. No human reference subset exists. The candidate does not identify Libras, assess translation annotations, or decide dataset readiness.", "",
            f"Metadata: `{candidate_meta_path.name}`. Comparison report: `{report_path.name}`.", "",
        ]), encoding="utf-8",
    )
    manifest = {
        "run_id": run_id,
        "report_sha256": sha256_file(report_path),
        "prediction_sha256": sha256_file(predictions_path),
        "candidate_sha256": candidate_hash,
        "candidate_metadata_sha256": sha256_file(candidate_meta_path),
        "candidate_card_sha256": sha256_file(candidate_card_path),
        "baseline_sha256_before": baseline_hash_before,
        "baseline_sha256_after": baseline_hash_after,
        "inventory_sha256": input_hashes["inventory_sha256"],
        "feature_cache_sha256": input_hashes["features_sha256"],
        "raw_sources_read_or_written": False,
    }
    manifest_path = output_root / "run-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {
        "run_id": run_id,
        "report": report_path,
        "predictions": predictions_path,
        "manifest": manifest_path,
        "candidate": candidate_path,
        "candidate_metadata": candidate_meta_path,
        "candidate_card": candidate_card_path,
        "summary": report,
    }








