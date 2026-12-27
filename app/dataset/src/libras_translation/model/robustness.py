from __future__ import annotations

import datetime as dt
import hashlib
import json
import tempfile
from pathlib import Path
import subprocess
from typing import Any

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score

from .experiment import FOLDS, RANDOM_SEED, _pipeline, grouped_fold_indices, load_inventory
from .features import FEATURE_VERSION, extract_video_features, sha256_file

CONDITIONS = {
    "blur": {
        "filter": "boxblur=luma_radius=10:luma_power=1",
        "parameters": {"luma_radius": 10, "luma_power": 1, "interpretation": "synthetic probe, not a validated quality cutoff"},
    },
    "illumination": {
        "filter": "eq=brightness=-0.30:contrast=1.0",
        "parameters": {"brightness": -0.30, "contrast": 1.0, "interpretation": "synthetic probe, not a validated quality cutoff"},
    },
    "occlusion": {
        "filter": "drawbox=x=iw*0.35:y=ih*0.35:w=iw*0.25:h=ih*0.25:color=black@0.9:t=fill",
        "parameters": {"relative_box": [0.35, 0.35, 0.25, 0.25], "opacity": 0.9, "interpretation": "synthetic probe, not a validated visibility cutoff"},
    },
    "temporal_rate": {
        "filter": "fps=5",
        "parameters": {"output_fps": 5, "interpretation": "synthetic probe, not a validated temporal cutoff"},
    },
}
SCOPE_LIMITS = [
    "Experimento de classe fechada de sinais isolados em versões sintéticas dos vídeos de teste.",
    "As transformações não são amostras reais de baixa qualidade e seus parâmetros não são thresholds validados.",
    "Não há rótulos de atividade temporal, vídeos negativos/mistos, identidade de Libras, qualidade linguística ou alvo textual.",
    "Taxas de falso positivo/falso negativo, calibração, abstenção e score de prontidão não são estimáveis nesta execução.",
    "Os resultados não aprovam vídeos, conjuntos de dados, tradução gloss-free ou thresholds.",
]


def filter_for_condition(condition: str) -> tuple[str, dict[str, Any]]:
    try:
        item = CONDITIONS[condition]
    except KeyError as exc:
        raise ValueError(f"Condição sintética desconhecida: {condition}") from exc
    return str(item["filter"]), dict(item["parameters"])


def summarize_predictions(rows: pd.DataFrame, labels: list[str]) -> dict[str, dict[str, Any]]:
    summaries: dict[str, dict[str, Any]] = {}
    for condition in ["clean", *CONDITIONS]:
        subset = rows[rows["condition"] == condition]
        valid = subset[(subset["status"] == "SUCCESS") & subset["predicted_class"].notna()]
        failed = int(len(subset) - len(valid))
        if valid.empty:
            summaries[condition] = {"n_expected": int(len(subset)), "n_success": 0, "n_failed": failed,
                                    "accuracy": None, "balanced_accuracy": None, "macro_f1": None, "per_signer": {}}
            continue
        truth = valid["true_class"].astype(str)
        predicted = valid["predicted_class"].astype(str)
        per_signer: dict[str, float] = {}
        for signer, signer_rows in valid.groupby("signer", sort=True):
            per_signer[str(signer)] = float(accuracy_score(
                signer_rows["true_class"].astype(str), signer_rows["predicted_class"].astype(str)
            ))
        summaries[condition] = {
            "n_expected": int(len(subset)), "n_success": int(len(valid)), "n_failed": failed,
            "accuracy": float(accuracy_score(truth, predicted)),
            "balanced_accuracy": float(balanced_accuracy_score(truth, predicted)),
            "macro_f1": float(f1_score(truth, predicted, labels=labels, average="macro", zero_division=0)),
            "per_signer_accuracy": per_signer,
        }
    return summaries


def _manifest_hashes(app_root: Path) -> dict[str, str | None]:
    paths = [app_root / "data" / "manifests" / "minds-libras-raw.json",
             app_root / "data" / "manifests" / "v-librasil-raw.json"]
    return {path.name: sha256_file(path) if path.is_file() else None for path in paths}


def _cached_source_features(video: Path, digest: str, app_root: Path, ffmpeg: str, ffprobe: str) -> np.ndarray:
    key = hashlib.sha256(f"{digest}:{FEATURE_VERSION}".encode()).hexdigest()
    cache_path = app_root / "data" / "processed" / "isolated-sign-experiment" / "features" / f"{key}.npy"
    if cache_path.is_file():
        vector = np.load(cache_path, allow_pickle=False)
    else:
        vector = extract_video_features(video, ffmpeg=ffmpeg, ffprobe=ffprobe)
    return np.asarray(vector, dtype=np.float32)


def _derive_one(
    *,
    index: int,
    video: Path,
    video_id: str,
    label: str,
    signer: str,
    fold: int,
    condition: str,
    expected_parent_hash: str,
    app_root: Path,
    ffmpeg: str,
    ffprobe: str,
) -> tuple[np.ndarray | None, dict[str, Any]]:
    parent_hash = expected_parent_hash
    source_stat = video.stat()
    filter_text, parameters = filter_for_condition(condition)
    record: dict[str, Any] = {
        "derivative_id": f"{video_id}:{condition}", "video_id": video_id, "condition": condition,
        "source_sha256": parent_hash, "class_label_inherited": label, "signer": signer, "fold": fold,
        "provenance_kind": "SYNTHETIC_DERIVATIVE", "label_status": "INHERITED_CLASS_FOR_ROBUSTNESS_PROBE",
        "filter": filter_text, "parameters_json": json.dumps(parameters, ensure_ascii=False, sort_keys=True),
        "temporary_video_sha256": None, "feature_sha256": None, "status": "ERROR", "error_code": None,
    }
    try:
        with tempfile.TemporaryDirectory(prefix="libras-robustness-") as temporary_directory:
            derived_path = Path(temporary_directory) / f"{index:04d}-{condition}.mp4"
            process = subprocess.run(
                [ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-i", str(video),
                 "-vf", filter_text, "-an", "-sn", "-dn", "-c:v", "libx264", "-preset", "ultrafast",
                 "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(derived_path)],
                check=False, capture_output=True, timeout=300,
            )
            if process.returncode != 0 or not derived_path.is_file() or derived_path.stat().st_size == 0:
                record["error_code"] = "DERIVATIVE_ENCODE_FAILED"
                return None, record
            derived_digest = sha256_file(derived_path)
            vector = extract_video_features(derived_path, ffmpeg=ffmpeg, ffprobe=ffprobe)
            record["temporary_video_sha256"] = derived_digest
            record["feature_sha256"] = hashlib.sha256(np.asarray(vector, dtype=np.float32).tobytes()).hexdigest()
        current_stat = video.stat()
        if current_stat.st_size != source_stat.st_size or current_stat.st_mtime_ns != source_stat.st_mtime_ns:
            raise RuntimeError("SOURCE_STAT_CHANGED")
        record["status"] = "SUCCESS"
        return np.asarray(vector, dtype=np.float32), record
    except subprocess.TimeoutExpired:
        record["error_code"] = "DERIVATIVE_TIMEOUT"
        return None, record
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        record["error_code"] = str(exc) if str(exc) in {"SOURCE_STAT_CHANGED", "SOURCE_HASH_CHANGED"} else type(exc).__name__.upper()
        return None, record




def _balanced_pilot_indices(data: pd.DataFrame, test_indices: np.ndarray) -> np.ndarray:
    """Select one deterministic held-out original per class×signer for the perturbation pilot."""
    frame = data.iloc[test_indices][["video_id", "class", "user_id"]].copy()
    frame["__index"] = test_indices
    selected: list[int] = []
    for _, group in frame.groupby(["class", "user_id"], sort=True, observed=True):
        ranked = sorted(
            group.to_dict("records"),
            key=lambda row: hashlib.sha256(
                f"{RANDOM_SEED}:{row['video_id']}".encode("utf-8")
            ).hexdigest(),
        )
        selected.append(int(ranked[0]["__index"]))
    if len(selected) != len(set(data["class"].astype(str))) * len(set(data.iloc[test_indices]["user_id"].astype(str))):
        raise ValueError("A amostra piloto não contém exatamente um vídeo por classe×sinalizador.")
    return np.asarray(sorted(selected, key=lambda index: str(data.video_id.iloc[index])), dtype=np.int64)


def _canonical_source_hashes(app_root: Path, data: pd.DataFrame, videos: list[Path]) -> tuple[list[str], str, str, list[tuple[int, int, int]]]:
    inventory_path = (
        app_root / "data" / "processed" / "isolated-sign-experiment"
        / "source-inventory-20261206T230544226750Z.json"
    )
    if not inventory_path.is_file():
        raise FileNotFoundError("Inventário canônico de fingerprints da feature 009 não foi encontrado.")
    inventory_file_sha = sha256_file(inventory_path)
    metadata_path = app_root / "model" / "isolated-sign-minds-experimental-20261206T230544226750Z.json"
    if not metadata_path.is_file():
        raise FileNotFoundError("Metadados do experimento canônico da feature 009 não foram encontrados.")
    canonical_metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    inventory_rows = json.loads(inventory_path.read_text(encoding="utf-8"))
    inventory_sha = hashlib.sha256(json.dumps(inventory_rows, sort_keys=True).encode()).hexdigest()
    if canonical_metadata.get("source_inventory_sha256") != inventory_sha:
        raise ValueError("O conteúdo do inventário não corresponde ao fingerprint canônico da feature 009.")
    by_video = {str(row["video_id"]): row for row in inventory_rows}
    expected_ids = data["video_id"].astype(str).tolist()
    if len(by_video) != len(inventory_rows) or set(by_video) != set(expected_ids):
        raise ValueError("O inventário canônico não corresponde aos 800 IDs atuais do MINDS.")
    hashes: list[str] = []
    stats: list[tuple[int, int, int]] = []
    for video_id, video in zip(expected_ids, videos):
        row = by_video[video_id]
        current = video.stat()
        if int(row["size_bytes"]) != current.st_size:
            raise ValueError(f"Tamanho diverge do fingerprint canônico para {video_id}; execução interrompida.")
        hashes.append(str(row["sha256"]))
        stats.append((current.st_size, current.st_mtime_ns, current.st_ctime_ns))
    return hashes, inventory_sha, inventory_file_sha, stats


def run_robustness_experiment(
    app_root: Path,
    *,
    ffmpeg: str = "ffmpeg",
    ffprobe: str = "ffprobe",
    workers: int = 4,
) -> dict[str, Any]:
    data, videos, source_provenance = load_inventory(app_root)
    initial_manifest_hashes = _manifest_hashes(app_root)
    source_hashes, source_inventory_sha256, source_inventory_file_sha256, source_stats = _canonical_source_hashes(app_root, data, videos)
    if len(set(source_hashes)) != len(source_hashes):
        raise ValueError("O MINDS contém hashes duplicados; revise a proveniência antes do experimento.")
    features = np.stack([_cached_source_features(video, digest, app_root, ffmpeg, ffprobe)
                         for video, digest in zip(videos, source_hashes)])
    if not np.isfinite(features).all():
        raise ValueError("O cache de características contém valores não finitos.")
    labels = data["class"].astype(str).to_numpy()
    signers = data["user_id"].astype(str).to_numpy()
    class_names = sorted(set(labels))
    folds = grouped_fold_indices(signers, n_splits=FOLDS, random_seed=RANDOM_SEED)

    run_id = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    run_dir = app_root / "data" / "processed" / "robustness-experiment" / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    prediction_rows: list[dict[str, Any]] = []
    derivative_rows: list[dict[str, Any]] = []
    feature_rows: list[np.ndarray] = []
    feature_keys: list[str] = []
    fold_rows: list[dict[str, Any]] = []

    from concurrent.futures import ThreadPoolExecutor

    for fold_number, (train_indices, test_indices) in enumerate(folds, start=1):
        train_signers = sorted(set(signers[train_indices]))
        test_signers = sorted(set(signers[test_indices]))
        if set(train_signers) & set(test_signers):
            raise AssertionError("Há vazamento de sinalizadores entre treino e teste.")
        model = _pipeline().fit(features[train_indices], labels[train_indices])
        fold_rows.append({"fold": fold_number, "train_signers": train_signers, "test_signers": test_signers,
                          "n_train_originals": int(len(train_indices)), "n_test_originals": int(len(test_indices))})
        for index in test_indices:
            video_id = str(data.video_id.iloc[index])
            true_label = str(labels[index])
            signer = str(signers[index])
            clean_prediction = str(model.predict(features[index].reshape(1, -1))[0])
            prediction_rows.append({"video_id": video_id, "fold": fold_number, "signer": signer,
                                    "condition": "clean", "true_class": true_label,
                                    "predicted_class": clean_prediction, "status": "SUCCESS"})
        pilot_indices = _balanced_pilot_indices(data, test_indices)
        jobs = []
        for condition in CONDITIONS:
            for index in pilot_indices:
                jobs.append((int(index), condition))
        def derive(job: tuple[int, str]) -> tuple[np.ndarray | None, dict[str, Any]]:
            index, condition = job
            return _derive_one(index=index, video=videos[index], video_id=str(data.video_id.iloc[index]),
                               label=str(labels[index]), signer=str(signers[index]), fold=fold_number,
                               condition=condition, expected_parent_hash=source_hashes[index],
                               app_root=app_root, ffmpeg=ffmpeg, ffprobe=ffprobe)
        with ThreadPoolExecutor(max_workers=max(1, min(int(workers), 8)), thread_name_prefix=f"robustness-{fold_number}") as executor:
            for index_condition, (vector, record) in zip(jobs, executor.map(derive, jobs)):
                index, condition = index_condition
                derivative_rows.append(record)
                predicted = None
                status = record["status"]
                if vector is not None:
                    predicted = str(model.predict(vector.reshape(1, -1))[0])
                    feature_rows.append(vector)
                    feature_keys.append(record["derivative_id"])
                prediction_rows.append({"video_id": record["video_id"], "fold": fold_number,
                                        "signer": record["signer"], "condition": condition,
                                        "true_class": record["class_label_inherited"],
                                        "predicted_class": predicted, "status": status})
        print(f"Fold {fold_number}/{FOLDS}: {len(test_indices)} vídeos originais retidos; derivações concluídas.", flush=True)

    predictions = pd.DataFrame(prediction_rows)
    derivatives = pd.DataFrame(derivative_rows)
    summaries = summarize_predictions(predictions, class_names)
    predictions_path = run_dir / "predictions.csv"
    derivatives_path = run_dir / "derived-examples.csv"
    predictions.to_csv(predictions_path, index=False)
    derivatives.to_csv(derivatives_path, index=False)
    features_path = run_dir / "derived-features.npz"
    if feature_rows:
        np.savez_compressed(features_path, feature_keys=np.asarray(feature_keys), vectors=np.stack(feature_rows).astype(np.float32))
    else:
        np.savez_compressed(features_path, feature_keys=np.asarray([], dtype=str),
                            vectors=np.empty((0, features.shape[1]), dtype=np.float32))

    final_source_stats = [(video.stat().st_size, video.stat().st_mtime_ns, video.stat().st_ctime_ns) for video in videos]
    final_manifest_hashes = _manifest_hashes(app_root)
    unchanged = source_stats == final_source_stats and initial_manifest_hashes == final_manifest_hashes
    if not unchanged:
        raise RuntimeError("A integridade de arquivos-fonte ou manifests mudou durante o experimento.")
    code_digest = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    report = {
        "schema_version": "1.0", "run_id": run_id, "created_at_utc": run_id,
        "status": "EXPERIMENTAL_SYNTHETIC_ROBUSTNESS_NOT_READINESS_VALIDATION",
        "scope": "MINDS_Libras isolated-sign classification robustness under synthetic held-out perturbations",
        "source_count": int(len(data)), "class_count": int(len(class_names)), "signer_count": int(len(set(signers))),
        "metrics_by_condition": summaries, "folds": fold_rows,
        "synthetic_sample_design": {
            "method": "one held-out original per class×signer, selected by deterministic SHA-256 order",
            "seed": RANDOM_SEED, "n_unique_sources": int(derivatives["video_id"].nunique()) if not derivatives.empty else 0,
            "n_sources_per_condition_expected": 160, "descriptive_pilot_only": True,
        },
        "derivative_counts_by_condition": derivatives.groupby(["condition", "status"]).size().unstack(fill_value=0).to_dict()
            if not derivatives.empty else {},
        "source_provenance": source_provenance,
        "source_inventory": "isolated-sign-experiment/source-inventory-20261206T230544226750Z.json",
        "source_inventory_sha256": source_inventory_sha256,
        "source_inventory_file_sha256": source_inventory_file_sha256,
        "source_fingerprints_reused_from_feature009": True,
        "source_integrity_method": "fingerprint inventory cross-checked against the feature009 model metadata; source size and stat metadata compared before/after; Docker mount is read-only",
        "source_video_hashes_sha256": hashlib.sha256(
            json.dumps(source_hashes, separators=(",", ":")).encode()).hexdigest(),
        "manifest_hashes_before": initial_manifest_hashes, "manifest_hashes_after": final_manifest_hashes,
        "raw_inputs_unchanged": unchanged, "feature_version": FEATURE_VERSION, "code_sha256": code_digest,
        "outputs": {"predictions": predictions_path.name, "derivatives": derivatives_path.name, "features": features_path.name},
        "interpretation_limits": SCOPE_LIMITS,
    }
    report_path = run_dir / "robustness-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {"run_id": run_id, "run_dir": run_dir, "report": report_path, "metrics": summaries,
            "raw_inputs_unchanged": unchanged}



