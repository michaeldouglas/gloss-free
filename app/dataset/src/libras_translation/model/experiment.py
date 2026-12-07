from __future__ import annotations

import json
import hashlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import subprocess
from sklearn.metrics import accuracy_score, balanced_accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

from .features import FEATURE_VERSION, extract_video_features, sha256_file

RANDOM_SEED = 20261206
FOLDS = 4
SCOPE_LIMIT = (
    "Classificação experimental de sinais isolados em vocabulário fechado. Não avalia atividade de sinalização, "
    "identidade Libras, adequação gloss-free, alvo textual, prontidão de dataset ou tradução."
)


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_inventory(app_root: Path) -> tuple[pd.DataFrame, list[Path], dict]:
    raw_root = app_root / "data" / "raw" / "minds-libras-raw"
    annotations_path = raw_root / "annotations.csv"
    manifest_path = app_root / "data" / "manifests" / "minds-libras-raw.json"
    if not annotations_path.is_file():
        raise FileNotFoundError(f"Anotações MINDS não encontradas: {annotations_path}")
    data = pd.read_csv(annotations_path)
    required = {"video_id", "class", "user_id"}
    if not required.issubset(data.columns):
        raise ValueError(f"Colunas ausentes: {sorted(required - set(data.columns))}")
    if data[list(required)].isna().any().any() or data.video_id.duplicated().any():
        raise ValueError("IDs duplicados ou campos de rótulo/sinalizador ausentes")
    if len(data) != 800 or data["class"].nunique() != 20 or data.user_id.nunique() != 8:
        raise ValueError(f"Inventário inesperado: {len(data)} vídeos, {data['class'].nunique()} classes, {data.user_id.nunique()} sinalizadores")
    counts = data.groupby(["class", "user_id"], observed=True).size()
    if len(counts) != 160 or not (counts == 5).all():
        raise ValueError("A cobertura classe×sinalizador não corresponde a 5 exemplos por grupo")
    videos = [raw_root / "videos" / str(name) for name in data.video_id]
    missing = [str(path) for path in videos if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Vídeos ausentes ({len(missing)}); primeiro: {missing[0]}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    return data, videos, {"annotations_sha256": sha256_file(annotations_path), "repo_id": manifest.get("repo_id"),
                          "dataset_revision": manifest.get("commit"), "manifest_sha256": sha256_file(manifest_path) if manifest_path.exists() else None}


def grouped_fold_indices(groups: np.ndarray, n_splits: int = FOLDS, random_seed: int = RANDOM_SEED) -> list[tuple[np.ndarray, np.ndarray]]:
    """Build deterministic folds without sharing any signer across train/test."""
    groups = np.asarray(groups, dtype=str)
    splitter = GroupKFold(n_splits=n_splits, shuffle=True, random_state=random_seed)
    indices = np.arange(len(groups)).reshape(-1, 1)
    result = list(splitter.split(indices, groups, groups))
    for train_idx, test_idx in result:
        if set(groups[train_idx]) & set(groups[test_idx]):
            raise AssertionError("Sinalizadores vazaram entre treino e teste")
    if sorted(np.concatenate([test_idx for _, test_idx in result]).tolist()) != list(range(len(groups))):
        raise AssertionError("Os folds não particionam todos os exemplos exatamente uma vez")
    return result

def _pipeline() -> object:
    return make_pipeline(StandardScaler(), LinearSVC(C=0.1, class_weight="balanced", random_state=RANDOM_SEED, dual="auto", max_iter=20000))


def _scores(model: object, vector: np.ndarray) -> dict[str, float]:
    values = np.asarray(model.decision_function(vector.reshape(1, -1)))[0]
    return {str(label): float(value) for label, value in zip(model.classes_, values)}


def run_experiment(app_root: Path, *, ffmpeg: str = "ffmpeg", ffprobe: str = "ffprobe") -> dict:
    data, videos, provenance = load_inventory(app_root)
    processed = app_root / "data" / "processed" / "isolated-sign-experiment"
    cache_dir = processed / "features"
    cache_dir.mkdir(parents=True, exist_ok=True)
    def process_one(index_video: tuple[int, Path]) -> tuple[np.ndarray, dict]:
        idx, video = index_video
        digest = sha256_file(video)
        cache_key = _sha(f"{digest}:{FEATURE_VERSION}".encode())
        cache_path = cache_dir / f"{cache_key}.npy"
        if cache_path.is_file():
            vector = np.load(cache_path, allow_pickle=False)
        else:
            vector = extract_video_features(video, ffmpeg=ffmpeg, ffprobe=ffprobe)
            import os, tempfile
            with tempfile.NamedTemporaryFile(dir=cache_dir, suffix=".npy.tmp", delete=False) as stream:
                np.save(stream, vector, allow_pickle=False)
                temporary_cache = Path(stream.name)
            os.replace(temporary_cache, cache_path)
        row = {"video_id": str(data.video_id.iloc[idx]), "sha256": digest, "size_bytes": video.stat().st_size,
               "class": str(data["class"].iloc[idx]), "signer": str(data.user_id.iloc[idx]), "feature_cache_key": cache_key}
        return vector, row

    vectors = []
    source_rows = []
    with ThreadPoolExecutor(max_workers=6, thread_name_prefix="minds-feature") as executor:
        for idx, (vector, row) in enumerate(executor.map(process_one, enumerate(videos)), start=1):
            vectors.append(vector)
            source_rows.append(row)
            if idx % 25 == 0 or idx == len(videos):
                print(f"Características: {idx}/{len(videos)}", flush=True)
    X = np.stack(vectors)
    y = data["class"].astype(str).to_numpy()
    groups = data.user_id.astype(str).to_numpy()
    classes = sorted(set(y))
    oof = np.empty(len(data), dtype=object)
    fold_ids = np.full(len(data), -1, dtype=np.int32)
    decision = [None] * len(data)
    fold_rows = []
    for fold, (train_idx, test_idx) in enumerate(grouped_fold_indices(groups), start=1):
        train_signers = sorted(set(groups[train_idx])); test_signers = sorted(set(groups[test_idx]))
        if set(train_signers) & set(test_signers):
            raise AssertionError("Sinalizadores vazaram entre treino e teste")
        model = _pipeline().fit(X[train_idx], y[train_idx])
        for idx in test_idx:
            oof[idx] = model.predict(X[idx].reshape(1, -1))[0]
            decision[idx] = json.dumps(_scores(model, X[idx]), ensure_ascii=False, sort_keys=True)
        fold_ids[test_idx] = fold
        fold_rows.append({"fold": fold, "train_signers": train_signers, "test_signers": test_signers,
                          "train_examples": len(train_idx), "test_examples": len(test_idx)})
        print(f"Fold {fold}/{FOLDS}: treino {len(train_idx)}, teste {len(test_idx)}, sinalizadores teste={','.join(test_signers)}", flush=True)
    if np.any(fold_ids < 0) or pd.isna(oof).any() or len(set(np.where(fold_ids > 0)[0])) != len(data):
        raise AssertionError("OOF não cobriu todos os vídeos exatamente uma vez")
    out = data[["video_id", "class", "user_id"]].copy().rename(columns={"class": "true_class", "user_id": "signer"})
    out["predicted_class"] = oof; out["fold"] = fold_ids; out["decision_scores_json"] = decision
    y_true = out.true_class.astype(str); y_pred = out.predicted_class.astype(str)
    labels = classes
    report = classification_report(y_true, y_pred, labels=labels, output_dict=True, zero_division=0)
    per_signer = {}
    for signer, rows in out.groupby("signer", sort=True):
        per_signer[str(signer)] = {"n": int(len(rows)), "accuracy": float(accuracy_score(rows.true_class, rows.predicted_class)),
                                   "macro_f1": float(f1_score(rows.true_class, rows.predicted_class, labels=labels, average="macro", zero_division=0))}
    rng = np.random.default_rng(RANDOM_SEED)
    signer_names = list(per_signer)
    signer_acc = np.array([per_signer[name]["accuracy"] for name in signer_names])
    boot = np.array([np.mean(rng.choice(signer_acc, size=len(signer_acc), replace=True)) for _ in range(5000)])
    metrics = {"accuracy": float(accuracy_score(y_true, y_pred)),
               "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
               "macro_f1": float(f1_score(y_true, y_pred, labels=labels, average="macro", zero_division=0)),
               "per_class": {label: report[label] for label in labels}, "per_signer": per_signer,
               "signer_mean_accuracy_descriptive_bootstrap_95pct": [float(x) for x in np.quantile(boot, [0.025, 0.975])],
               "confusion_matrix_labels": labels, "confusion_matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist()}
    digests = [row["sha256"] for row in source_rows]
    if len(set(digests)) != len(digests):
        raise ValueError("Há vídeos com hash idêntico; a avaliação agrupada requer auditoria de possíveis duplicatas")
    model = _pipeline().fit(X, y)
    model_dir = app_root / "model"; model_dir.mkdir(parents=True, exist_ok=True)
    import datetime
    run_id = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    artifact = model_dir / f"isolated-sign-minds-experimental-{run_id}.joblib"
    if artifact.exists() or artifact.with_suffix(".json").exists():
        raise FileExistsError(f"Artefato já existe: {artifact}")
    joblib.dump(model, artifact, compress=3)
    code_files = [Path(__file__), Path(__file__).with_name("features.py")]
    code_sha = _sha(b"".join(path.read_bytes() for path in code_files))
    metadata = {"status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED", "scope": "closed_set_isolated_sign_classification",
                "scope_limitations": SCOPE_LIMIT, "feature_version": FEATURE_VERSION, "feature_width": int(X.shape[1]),
                "classes": classes, "classifier": "StandardScaler + LinearSVC(C=0.1,class_weight=balanced)",
                "random_seed": RANDOM_SEED, "folds": fold_rows, "metrics": metrics, "provenance": provenance,
                "source_video_count": len(source_rows), "source_inventory_sha256": _sha(json.dumps(source_rows, sort_keys=True).encode()),
                "code_sha256": code_sha, "artifact": artifact.name,
                "library_versions": {"numpy": np.__version__, "pandas": pd.__version__}}
    metadata_path = artifact.with_suffix(".json")
    joblib_path_temp = artifact.with_suffix(".joblib.tmp")
    metadata_path_temp = metadata_path.with_suffix(".json.tmp")
    # The timestamped artifact name is unique; refuse accidental collisions.
    if metadata_path.exists() or joblib_path_temp.exists() or metadata_path_temp.exists():
        raise FileExistsError("Artefato de mesmo instante já existe; aguarde um novo segundo e tente novamente")
    # Move the just-saved joblib to a temporary sibling then publish metadata last.
    artifact.replace(joblib_path_temp)
    joblib_path_temp.replace(artifact)
    import tempfile, os
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=model_dir, delete=False) as stream:
        json.dump(metadata, stream, ensure_ascii=False, indent=2); stream.write("\n"); temp_meta = Path(stream.name)
    temp_meta.replace(metadata_path)
    out_path = processed / f"oof-predictions-{run_id}.csv"
    if out_path.exists():
        raise FileExistsError(out_path)
    out.to_csv(out_path, index=False)
    source_path = processed / f"source-inventory-{run_id}.json"
    source_path.write_text(json.dumps(source_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    folds_path = processed / f"folds-{run_id}.json"
    folds_path.write_text(json.dumps(fold_rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report_path = processed / f"experiment-report-{run_id}.json"
    full_report = {**metadata, "created_at_utc": run_id, "metrics_source": out_path.name,
                   "scope_limitations": SCOPE_LIMIT, "scientific_status": "EXPERIMENTAL_NOT_VALIDATED",
                   "interval_interpretation": "Descriptive bootstrap across 8 signer-level accuracies; small-cluster interval, not a readiness threshold or confirmatory population claim."}
    report_path.write_text(json.dumps(full_report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Modelo: {artifact}", flush=True); print(f"Relatório: {report_path}", flush=True)
    return {"model": artifact, "metadata": metadata_path, "report": report_path, "predictions": out_path, "metrics": metrics, "classes": classes}


def load_latest_model(app_root: Path, model_path: Path | None = None) -> tuple[object, dict, Path]:
    model_dir = app_root / "model"
    if model_path is None:
        candidates = sorted(model_dir.glob("isolated-sign-minds-experimental-*.joblib"), reverse=True)
        if not candidates:
            candidates = sorted(model_dir.glob("isolated-sign-minds-experimental-*.joblib"), reverse=True)
        if not candidates:
            raise FileNotFoundError("Nenhum modelo experimental foi encontrado em app/model/")
        model_path = candidates[0]
    meta_path = model_path.with_suffix(".json")
    if not model_path.is_file() or not meta_path.is_file():
        raise FileNotFoundError("Arquivo do modelo ou metadados ausentes")
    metadata = json.loads(meta_path.read_text(encoding="utf-8"))
    if metadata.get("status") != "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED" or metadata.get("feature_version") != FEATURE_VERSION:
        raise ValueError("Contrato ou estado do artefato incompatível")
    return joblib.load(model_path), metadata, model_path


def _predict_loaded(video: Path, model: object, metadata: dict, loaded_path: Path, vector: np.ndarray | None = None) -> dict:
    if not video.is_file() or video.suffix.lower() != ".mp4":
        raise ValueError("A entrada deve ser um arquivo MP4 legível")
    vector = extract_video_features(video) if vector is None else vector
    predicted = str(model.predict(vector.reshape(1, -1))[0])
    scores = _scores(model, vector)
    return {"video": str(video), "predicted_isolated_sign_class": predicted,
            "uncalibrated_decision_margin": float(scores[predicted]), "model": loaded_path.name,
            "status": metadata["status"], "scope_limitations": SCOPE_LIMIT}


def predict_video(video: Path, app_root: Path, model_path: Path | None = None) -> dict:
    model, metadata, loaded_path = load_latest_model(app_root, model_path)
    return _predict_loaded(video, model, metadata, loaded_path)


def predict_directory(directory: Path, app_root: Path, model_path: Path | None = None) -> list[dict]:
    if not directory.is_dir():
        raise ValueError("A entrada deve ser uma pasta existente")
    paths = sorted(directory.glob("*.mp4"))
    if not paths:
        raise ValueError("A pasta não contém arquivos MP4")
    model, metadata, loaded_path = load_latest_model(app_root, model_path)
    cache_dir = app_root / "data" / "processed" / "isolated-sign-experiment" / "features"
    cache_dir.mkdir(parents=True, exist_ok=True)

    def predict_one(video: Path) -> dict:
        digest = sha256_file(video)
        cache_key = _sha(f"{digest}:{FEATURE_VERSION}".encode())
        cache_path = cache_dir / f"{cache_key}.npy"
        if cache_path.is_file():
            vector = np.load(cache_path, allow_pickle=False)
        else:
            vector = extract_video_features(video)
            import os, tempfile
            with tempfile.NamedTemporaryFile(dir=cache_dir, suffix=".npy.tmp", delete=False) as stream:
                np.save(stream, vector, allow_pickle=False)
                temporary_cache = Path(stream.name)
            os.replace(temporary_cache, cache_path)
        return _predict_loaded(video, model, metadata, loaded_path, vector)

    results = []
    with ThreadPoolExecutor(max_workers=6, thread_name_prefix="minds-inference") as executor:
        for index, result in enumerate(executor.map(predict_one, paths), start=1):
            results.append(result)
            if index % 25 == 0 or index == len(paths):
                print(f"Inferência na pasta: {index}/{len(paths)}", flush=True)
    return results