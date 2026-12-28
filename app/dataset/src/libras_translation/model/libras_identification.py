"""Experimental Libras-content head in the existing temporal-model lineage.

The head is trained on preliminary isolated-sign source labels and weak HMDB
action candidates. Its scores are uncalibrated and do not validate Libras
language identity or distinguish every ordinary gesture.
"""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, confusion_matrix


POSITIVE_LABEL = "LIBRAS_SIGN_EXAMPLE_PRELIMINARY"
NEGATIVE_LABEL = "HMDB51_HUMAN_ACTION_WEAK_NEGATIVE_CANDIDATE"
ROLE_TO_TARGET = {
    "PRELIMINARY_POSITIVE": POSITIVE_LABEL,
    "WEAK_NEGATIVE_CANDIDATE": NEGATIVE_LABEL,
}


def _parent_sample_weights(table: pd.DataFrame, *, source_balanced_by_dataset: bool) -> np.ndarray:
    """Give each parent video equal mass, optionally equalizing sources within each role."""
    parent_counts = table.groupby(["source_dataset", "source_id"]).source_id.transform("size").to_numpy(dtype=np.float64)
    weights = 1.0 / np.maximum(parent_counts, 1.0)
    if not source_balanced_by_dataset:
        return weights
    parents = table[["source_dataset", "source_id", "supervision_role"]].drop_duplicates()
    parents_per_source = parents.groupby(["supervision_role", "source_dataset"]).source_id.nunique()
    sources_per_role = parents.groupby("supervision_role").source_dataset.nunique()
    factors = np.asarray([
        float(sources_per_role.loc[role]) / float(parents_per_source.loc[(role, source)])
        for source, role in zip(table.source_dataset, table.supervision_role, strict=True)
    ], dtype=np.float64)
    return weights * factors


@dataclass(frozen=True)
class ContentEvidenceInterval:
    start_seconds: float
    end_seconds: float
    evidence_type: str
    raw_score_uncalibrated: float
    boundary_status: str = "CANDIDATE_WINDOW_NOT_SEMANTIC_SIGN_BOUNDARY"


@dataclass(frozen=True)
class ContentIdentificationResult:
    schema_version: str
    input_id: str
    model: dict
    status: str
    confidence_status: str
    class_scores: dict
    evidence_intervals: list[ContentEvidenceInterval]
    abstention_reason: str | None
    label_context: dict
    limitations: list[str]
    device_runtime: dict | None = None

    def to_dict(self) -> dict:
        value = asdict(self)
        value["evidence_intervals"] = [asdict(interval) for interval in self.evidence_intervals]
        return value


class LibrasContentHead:
    """Load the trained temporal content head and score existing window features."""

    def __init__(self, model: LogisticRegression, *, artifact_path: Path, metadata: dict | None = None):
        classes = list(model.classes_)
        if len(classes) != 2 or POSITIVE_LABEL not in classes:
            raise ValueError("Artefato incompatível com as classes de evidência da feature 015")
        self.model = model
        self.negative_label = next(label for label in classes if label != POSITIVE_LABEL)
        self.artifact_path = artifact_path
        self.artifact_sha256 = _sha256(artifact_path)
        self.metadata = metadata or {}

    @classmethod
    def from_pretrained(cls, artifact_path: Path) -> "LibrasContentHead":
        artifact = Path(artifact_path).expanduser().resolve()
        metadata_path = artifact.with_suffix(".json")
        if not artifact.is_file() or not metadata_path.is_file():
            raise FileNotFoundError("Pesos locais ou metadados do cabeçote de conteúdo estão ausentes")
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if metadata.get("status") != "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED":
            raise ValueError("Os metadados não declaram explicitamente o estado experimental")
        expected_hash = metadata.get("weights_sha256") or metadata.get("model_sha256")
        if expected_hash != _sha256(artifact):
            raise ValueError("SHA-256 dos pesos não corresponde aos metadados")
        model = joblib.load(artifact)
        if not isinstance(model, LogisticRegression):
            raise TypeError("O artefato não contém uma cabeça temporal LogisticRegression compatível")
        return cls(model, artifact_path=artifact, metadata=metadata)

    def predict_window_features(self, features: np.ndarray) -> list[dict]:
        values = np.asarray(features, dtype=np.float32)
        if values.ndim != 2 or values.shape[1] != 19 or not np.isfinite(values).all():
            raise ValueError("As janelas devem conter 19 valores temporais finitos")
        scores = self.model.predict_proba(values)
        positive_index = list(self.model.classes_).index(POSITIVE_LABEL)
        results = []
        for row in scores:
            positive_score = float(row[positive_index])
            results.append({
                "status": "LIBRAS_SIGN_EXAMPLE_CANDIDATE" if positive_score >= 0.5 else "WEAK_NON_SIGN_GESTURE_CANDIDATE",
                "raw_score_uncalibrated": positive_score,
                "score_meaning": "raw class score for preliminary isolated Libras sign examples versus weak ordinary-action/gesture candidates; not language certainty",
                "confidence_status": "UNCALIBRATED",
                "scientific_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            })
        return results

    def predict_video(self, video_path: Path, *, app_root: Path) -> dict:
        """Run experimental recorded-video content inference with source timestamps."""
        from libras_translation.model.activity_detector import ActivityFeatureExtractor
        from libras_translation.model.temporal_activity import build_temporal_windows

        source = Path(video_path).expanduser().resolve()
        if not source.is_file():
            return ContentIdentificationResult(
                schema_version="libras-content-identification.v1", input_id="",
                model={"id": "mdba/libras-temporal-sign-activity-detector",
                       "version": self.artifact_path.stem,
                       "artifact_sha256": self.artifact_sha256,
                       "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                status="ERROR", confidence_status="NOT_AVAILABLE", class_scores={},
                evidence_intervals=[], abstention_reason="INPUT_FILE_NOT_FOUND",
                label_context={"reference_kind": "MODEL_PREDICTION",
                               "validation_reference_available": False},
                limitations=["O arquivo de vídeo não existe no caminho informado."],
            ).to_dict()
        digest = _sha256(source)
        try:
            with ActivityFeatureExtractor(Path(app_root)) as extractor:
                sequence, _, diagnostics = extractor.extract_temporal(source)
            duration = float(diagnostics["duration_seconds"])
            if sequence.extraction_status != "SUCCESS":
                return ContentIdentificationResult(
                    schema_version="libras-content-identification.v1", input_id=digest,
                    model={"id": "mdba/libras-temporal-sign-activity-detector",
                           "version": self.artifact_path.stem,
                           "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                    status="INSUFFICIENT_EVIDENCE", confidence_status="NOT_AVAILABLE",
                    class_scores={}, evidence_intervals=[],
                    abstention_reason="INSUFFICIENT_TEMPORAL_LANDMARK_EVIDENCE",
                    label_context={"reference_kind": "MODEL_PREDICTION",
                                   "validation_reference_available": False},
                    limitations=["O extrator não encontrou evidência temporal suficiente.",
                                 "O resultado não é uma estimativa de ausência de Libras."],
                ).to_dict()
            windows = build_temporal_windows(sequence, video_duration_seconds=duration)
            usable = [window for window in windows
                      if window.features is not None and window.inclusion_status == "INCLUDED"]
            if not usable:
                scores = []
            else:
                scores = self.predict_window_features(
                    np.stack([window.features for window in usable])
                )
            intervals = [
                ContentEvidenceInterval(
                    start_seconds=window.start_seconds, end_seconds=window.end_seconds,
                    evidence_type="PRELIMINARY_LIBRAS_ISOLATED_SIGN_EXAMPLE_CANDIDATE",
                    raw_score_uncalibrated=float(prediction["raw_score_uncalibrated"]),
                )
                for window, prediction in zip(usable, scores, strict=True)
                if prediction["status"] == "LIBRAS_SIGN_EXAMPLE_CANDIDATE"
            ]
            if not scores:
                status, reason = "INSUFFICIENT_EVIDENCE", "NO_USABLE_TEMPORAL_WINDOWS"
                class_scores = {}
            else:
                status = "LIBRAS_EVIDENCE" if intervals else "NO_LIBRAS_EVIDENCE"
                reason = None
                positive = [item["raw_score_uncalibrated"] for item in scores]
                class_scores = {
                    POSITIVE_LABEL: max(positive),
                    self.negative_label: max(1.0 - value for value in positive),
                }
            return ContentIdentificationResult(
                schema_version="libras-content-identification.v1", input_id=digest,
                model={"id": "mdba/libras-temporal-sign-activity-detector",
                       "version": self.artifact_path.stem,
                       "artifact_sha256": self.artifact_sha256,
                       "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                status=status, confidence_status="UNCALIBRATED",
                class_scores=class_scores, evidence_intervals=intervals,
                abstention_reason=reason,
                label_context={"reference_kind": "MODEL_PREDICTION",
                               "validation_reference_available": False,
                               "positive_training_label": "PRELIMINARY_ISOLATED_SIGN_SOURCE_LABEL",
                               "negative_training_labels": "WEAK_ACTION_OR_HCI_GESTURE_CANDIDATES",
                               "class_score_semantics": "RAW_UNCALIBRATED_WINDOW_CLASS_OUTPUT_NOT_CERTAINTY"},
                limitations=[
                    "A saída compara exemplos de sinais isolados com candidatos fracos de ação/gesto; não comprova identidade linguística de Libras.",
                    "Os scores não são calibrados e não representam percentual de certeza.",
                    "As janelas temporais são candidatas e não equivalem a limites semânticos de sinais ou glosas.",
                    "O modelo não verifica alvos textuais nem adequação para tradução gloss-free.",
                ],
            ).to_dict()
        except Exception as exc:
            return ContentIdentificationResult(
                schema_version="libras-content-identification.v1", input_id=digest,
                model={"id": "mdba/libras-temporal-sign-activity-detector",
                       "version": self.artifact_path.stem,
                       "artifact_sha256": self.artifact_sha256,
                       "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                status="ERROR", confidence_status="NOT_AVAILABLE", class_scores={},
                evidence_intervals=[], abstention_reason="PROCESSING_ERROR",
                label_context={"reference_kind": "MODEL_PREDICTION",
                               "validation_reference_available": False},
                limitations=[f"Falha no processamento: {type(exc).__name__}: {exc}"],
            ).to_dict()



class EvolvedTemporalLibrasModel:
    """One model-lineage facade combining activity and Libras-content evidence."""

    def __init__(self, activity_model, activity_metadata: dict, activity_path: Path,
                 content_head: LibrasContentHead):
        self.activity_model = activity_model
        self.activity_metadata = activity_metadata
        self.activity_path = activity_path
        self.content_head = content_head
        self.activity_sha256 = _sha256(activity_path)
        self.version = f"temporal-activity-content-{content_head.artifact_path.stem}"

    @classmethod
    def from_pretrained(cls, *, app_root: Path, content_artifact: Path,
                        activity_artifact: Path | None = None) -> "EvolvedTemporalLibrasModel":
        from libras_translation.model.temporal_activity import load_temporal_model

        activity, metadata, activity_path = load_temporal_model(app_root, activity_artifact)
        content = LibrasContentHead.from_pretrained(content_artifact)
        return cls(activity, metadata, activity_path, content)

    def predict_video(self, video_path: Path, *, app_root: Path) -> dict:
        from libras_translation.model.activity_detector import ActivityFeatureExtractor
        from libras_translation.model.temporal_activity import build_temporal_windows, predict_temporal_windows

        source = Path(video_path).expanduser().resolve()
        if not source.is_file():
            return {"schema_version": "libras-content-identification.v1", "input_id": "",
                    "status": "ERROR", "confidence_status": "NOT_AVAILABLE",
                    "model": {"id": "mdba/libras-temporal-sign-activity-detector", "version": self.version,
                              "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                    "activity_detection": {"status": "ERROR", "intervals": []},
                    "class_scores": {}, "evidence_intervals": [],
                    "abstention_reason": "INPUT_FILE_NOT_FOUND",
                    "label_context": {"reference_kind": "MODEL_PREDICTION", "validation_reference_available": False},
                    "limitations": ["O arquivo de vídeo não existe no caminho informado."], "device_runtime": None}
        digest = _sha256(source)
        try:
            with ActivityFeatureExtractor(Path(app_root)) as extractor:
                sequence, _, diagnostics = extractor.extract_temporal(source)
            duration = float(diagnostics["duration_seconds"])
            if sequence.extraction_status != "SUCCESS":
                return {"schema_version": "libras-content-identification.v1", "input_id": digest,
                        "status": "INSUFFICIENT_EVIDENCE", "confidence_status": "NOT_AVAILABLE",
                        "model": {"id": "mdba/libras-temporal-sign-activity-detector", "version": self.version,
                                  "activity_sha256": self.activity_sha256,
                                  "content_sha256": self.content_head.artifact_sha256,
                                  "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                        "activity_detection": {"status": "INSUFFICIENT_EVIDENCE", "intervals": []},
                        "class_scores": {}, "evidence_intervals": [],
                        "abstention_reason": "INSUFFICIENT_TEMPORAL_LANDMARK_EVIDENCE",
                        "label_context": {"reference_kind": "MODEL_PREDICTION", "validation_reference_available": False},
                        "limitations": ["O extrator não encontrou evidência temporal suficiente."], "device_runtime": None}
            windows = build_temporal_windows(sequence, video_duration_seconds=duration)
            activity_rows = predict_temporal_windows(
                windows, self.activity_model, positive_class="SIGN_ACTIVITY_PRELIMINARY",
                candidate_threshold=float(self.activity_metadata["candidate_activity_threshold_validation_weak_parent_labels"]),
                abstention_margin=float(self.activity_metadata.get("candidate_abstention_margin_validation_weak_labels", 0.0)),
            )
            usable = [(window, row) for window, row in zip(windows, activity_rows, strict=True)
                      if window.features is not None and window.inclusion_status == "INCLUDED"]
            content_predictions = self.content_head.predict_window_features(
                np.stack([window.features for window, _ in usable])
            ) if usable else []
            content_intervals = [
                ContentEvidenceInterval(
                    start_seconds=window.start_seconds, end_seconds=window.end_seconds,
                    evidence_type="PRELIMINARY_LIBRAS_ISOLATED_SIGN_EXAMPLE_CANDIDATE",
                    raw_score_uncalibrated=float(prediction["raw_score_uncalibrated"]),
                )
                for (window, _), prediction in zip(usable, content_predictions, strict=True)
                if prediction["status"] == "LIBRAS_SIGN_EXAMPLE_CANDIDATE"
            ]
            activity_intervals = [
                {"start_seconds": row["start_seconds"], "end_seconds": row["end_seconds"],
                 "prediction_status": row["prediction_status"],
                 "raw_activity_score_uncalibrated": row["activity_probability"],
                 "abstention_reason": row["abstention_reason"]}
                for row in activity_rows if row["prediction_status"] in {"CANDIDATE_ACTIVITY", "ABSTAINED", "INSUFFICIENT_EVIDENCE"}
            ]
            positive_scores = [row["raw_score_uncalibrated"] for row in content_predictions]
            if not content_predictions:
                status, abstention = "INSUFFICIENT_EVIDENCE", "NO_USABLE_TEMPORAL_WINDOWS"
                class_scores = {}
            else:
                status = "LIBRAS_EVIDENCE" if content_intervals else "NO_LIBRAS_EVIDENCE"
                abstention = None
                class_scores = {
                    POSITIVE_LABEL: max(positive_scores),
                    self.content_head.negative_label: max(1.0 - value for value in positive_scores),
                }
            return {
                "schema_version": "libras-content-identification.v1", "input_id": digest,
                "model": {"id": "mdba/libras-temporal-sign-activity-detector", "version": self.version,
                          "activity_sha256": self.activity_sha256,
                          "content_sha256": self.content_head.artifact_sha256,
                          "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                "status": status, "confidence_status": "UNCALIBRATED" if content_predictions else "NOT_AVAILABLE",
                "class_scores": class_scores, "evidence_intervals": [asdict(item) for item in content_intervals],
                "activity_detection": {
                    "status": (
                        "CANDIDATE_ACTIVITY" if any(row["prediction_status"] == "CANDIDATE_ACTIVITY" for row in activity_rows)
                        else "NO_ACTIVITY_CANDIDATE" if any(row["prediction_status"] == "CANDIDATE_INACTIVE" for row in activity_rows)
                        else "INSUFFICIENT_EVIDENCE"
                    ),
                    "confidence_status": "UNCALIBRATED", "intervals": activity_intervals,
                },
                "abstention_reason": abstention,
                "label_context": {"reference_kind": "MODEL_PREDICTION", "validation_reference_available": False,
                                  "content_positive": "PRELIMINARY_ISOLATED_SIGN_SOURCE_LABEL",
                                  "content_negative": "WEAK_ACTION_OR_HCI_GESTURE_CANDIDATES",
                                  "score_semantics": "RAW_UNCALIBRATED_OUTPUT_NOT_CERTAINTY"},
                "limitations": [
                    "A atividade de sinalização e a evidência de conteúdo estão reportadas separadamente.",
                    "O cabeçote de conteúdo compara exemplos preliminares de sinais isolados com candidatos fracos de ações/gestos; não comprova identidade linguística de Libras.",
                    "Scores não são calibrados nem representam percentual de certeza.",
                    "Intervalos são janelas candidatas, não fronteiras semânticas de sinais ou glosas.",
                    "O modelo não verifica alvos textuais nem adequação para tradução gloss-free.",
                ],
                "device_runtime": None,
            }
        except Exception as exc:
            return {"schema_version": "libras-content-identification.v1", "input_id": digest,
                    "status": "ERROR", "confidence_status": "NOT_AVAILABLE",
                    "model": {"id": "mdba/libras-temporal-sign-activity-detector", "version": self.version,
                              "activity_sha256": self.activity_sha256,
                              "content_sha256": self.content_head.artifact_sha256,
                              "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"},
                    "activity_detection": {"status": "ERROR", "intervals": []},
                    "class_scores": {}, "evidence_intervals": [], "abstention_reason": "PROCESSING_ERROR",
                    "label_context": {"reference_kind": "MODEL_PREDICTION", "validation_reference_available": False},
                    "limitations": [f"Falha no processamento: {type(exc).__name__}: {exc}"], "device_runtime": None}

    def predict_folder(
        self, folder: Path, *, app_root: Path, output_path: Path | None = None,
    ) -> dict:
        """Evaluate supported videos in deterministic order and optionally save one JSON report."""
        from libras_translation.model.hub import SUPPORTED_VIDEO_SUFFIXES

        root = Path(folder).expanduser().resolve()
        if not root.is_dir():
            raise NotADirectoryError(root)
        videos = sorted(
            (path for path in root.rglob("*")
             if path.is_file() and path.suffix.lower() in SUPPORTED_VIDEO_SUFFIXES),
            key=lambda path: path.relative_to(root).as_posix().casefold(),
        )
        if not videos:
            raise ValueError("A pasta não contém vídeos suportados")
        results = [self.predict_video(path, app_root=app_root) for path in videos]
        for video, result in zip(videos, results, strict=True):
            result["relative_path"] = video.relative_to(root).as_posix()
        counts = Counter(result.get("status", "UNKNOWN") for result in results)
        report = {
            "schema_version": "libras-content-folder-report.v1",
            "model": {
                "id": "mdba/libras-temporal-sign-activity-detector",
                "version": self.version,
                "activity_sha256": self.activity_sha256,
                "content_sha256": self.content_head.artifact_sha256,
                "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            },
            "input_folder": str(root),
            "video_count": len(results),
            "status_counts": dict(sorted(counts.items())),
            "results": results,
            "interpretation_limit": (
                "Resultados experimentais com rótulos de treino preliminares e negativos fracos; "
                "não comprovam identidade linguística de Libras nem adequação gloss-free."
            ),
        }
        if output_path is not None:
            destination = Path(output_path).expanduser().resolve()
            if destination.exists():
                raise FileExistsError(destination)
            destination.parent.mkdir(parents=True, exist_ok=True)
            temporary = destination.with_name(destination.name + ".tmp")
            if temporary.exists():
                raise FileExistsError(temporary)
            try:
                report["report_path"] = str(destination)
                temporary.write_text(
                    json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
                )
                temporary.replace(destination)
            except Exception:
                temporary.unlink(missing_ok=True)
                raise
        return report

def _software_versions() -> dict:
    from importlib.metadata import PackageNotFoundError, version
    import platform

    values = {"python": platform.python_version()}
    for package in ("numpy", "pandas", "scikit-learn", "joblib", "mediapipe"):
        try:
            values[package] = version(package)
        except PackageNotFoundError:
            values[package] = "NOT_INSTALLED"
    return values


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _pooled_parent_rows(table: pd.DataFrame, positive_probability: np.ndarray) -> pd.DataFrame:
    rows = table[[
        "source_dataset", "source_id", "parent_sha256", "partition", "split_group",
        "supervision_role", "evidence_reliability", "target_label",
    ]].copy()
    rows["positive_score_uncalibrated"] = positive_probability
    return rows.groupby(
        ["source_dataset", "source_id", "parent_sha256", "partition", "split_group", "supervision_role", "evidence_reliability", "target_label"],
        as_index=False, sort=True,
    ).agg(positive_score_uncalibrated=("positive_score_uncalibrated", "max"))


def _predict_labels(
    model: LogisticRegression, table: pd.DataFrame, positive_probability: np.ndarray,
    *, negative_label: str = NEGATIVE_LABEL,
) -> pd.DataFrame:
    pooled = _pooled_parent_rows(table, positive_probability)
    pooled["prediction"] = np.where(
        pooled.positive_score_uncalibrated >= 0.5, POSITIVE_LABEL, negative_label
    )
    pooled["error_against_declared_source_label"] = pooled.prediction != pooled.target_label
    pooled["error_kind"] = np.where(
        pooled.error_against_declared_source_label & pooled.target_label.eq(negative_label),
        "WEAK_NON_SIGN_FALSE_POSITIVE_CANDIDATE",
        np.where(
            pooled.error_against_declared_source_label & pooled.target_label.eq(POSITIVE_LABEL),
            "PRELIMINARY_LIBRAS_FALSE_NEGATIVE_CANDIDATE",
            "NO_ERROR_AGAINST_DECLARED_SOURCE_LABEL",
        ),
    )
    return pooled


def train_libras_content_head(
    *, window_csv: Path, training_inventory_csv: Path, output_dir: Path,
    model_dir: Path, run_id: str,
    negative_label: str = NEGATIVE_LABEL,
    source_balanced_by_dataset: bool = False,
) -> dict:
    """Train/evaluate a content head; source balancing remains an explicit experiment."""
    if output_dir.exists():
        raise FileExistsError(output_dir)
    model_dir.mkdir(parents=True, exist_ok=True)
    model_path = model_dir / f"libras-temporal-content-head-experimental-{run_id}.joblib"
    metadata_path = model_path.with_suffix(".json")
    if model_path.exists() or metadata_path.exists():
        raise FileExistsError(model_path)

    with training_inventory_csv.open("r", encoding="utf-8-sig", newline="") as stream:
        inventory_rows = list(csv.DictReader(stream))
    allowed = {
        (row["source_dataset"], row["source_id"], row["sha256"].casefold(), row["partition"]): row
        for row in inventory_rows
    }
    table = pd.read_csv(window_csv)
    required = {
        "source_dataset", "source_id", "parent_sha256", "partition", "split_group",
        "supervision_role", "evidence_reliability", "inclusion_status", "feature_json",
    }
    if not required.issubset(table.columns):
        raise ValueError(f"Colunas ausentes nas janelas temporais: {sorted(required - set(table.columns))}")
    table = table[table.inclusion_status.eq("INCLUDED") & table.feature_json.notna()].copy()
    role_to_target = {
        "PRELIMINARY_POSITIVE": POSITIVE_LABEL,
        "WEAK_NEGATIVE_CANDIDATE": negative_label,
    }
    keep = []
    target_labels = []
    for row in table.itertuples(index=False):
        key = (row.source_dataset, row.source_id, str(row.parent_sha256).casefold(), row.partition)
        inventory_row = allowed.get(key)
        role = str(row.supervision_role)
        keep.append(inventory_row is not None and role in role_to_target)
        target_labels.append(role_to_target.get(role, "UNKNOWN"))
    table = table.loc[np.asarray(keep, dtype=bool)].copy()
    table["target_label"] = np.asarray(target_labels, dtype=object)[np.asarray(keep, dtype=bool)]
    if table.empty:
        raise ValueError("Nenhuma janela temporal elegível corresponde ao inventário congelado")

    group_partitions = table.groupby("split_group").partition.nunique()
    parent_partitions = table.groupby("parent_sha256").partition.nunique()
    if (group_partitions > 1).any() or (parent_partitions > 1).any():
        raise ValueError("grupo ou fingerprint de vídeo atravessa partições")
    for partition in ("train", "validation", "test"):
        labels = set(table.loc[table.partition.eq(partition), "target_label"])
        if labels != {POSITIVE_LABEL, negative_label}:
            raise ValueError(f"A partição {partition} não contém as duas classes candidatas")

    features = np.stack([np.asarray(json.loads(value), dtype=np.float32) for value in table.feature_json])
    if features.ndim != 2 or features.shape[1] != 19 or not np.isfinite(features).all():
        raise ValueError(f"Matriz temporal incompatível: {features.shape}")
    target = table.target_label.to_numpy(dtype=str)
    train_mask = table.partition.eq("train").to_numpy()
    validation_mask = table.partition.eq("validation").to_numpy()
    sample_weight = _parent_sample_weights(
        table.loc[train_mask], source_balanced_by_dataset=source_balanced_by_dataset,
    )
    test_mask = table.partition.eq("test").to_numpy()
    candidates = []
    best: tuple[float, float] | None = None
    for c_value in (0.01, 0.1, 1.0, 10.0):
        candidate = LogisticRegression(
            C=c_value, class_weight="balanced", max_iter=2000, random_state=20261227
        )
        candidate.fit(features[train_mask], target[train_mask], sample_weight=sample_weight)
        positive_index = list(candidate.classes_).index(POSITIVE_LABEL)
        validation_scores = candidate.predict_proba(features[validation_mask])[:, positive_index]
        pooled = _pooled_parent_rows(table.loc[validation_mask], validation_scores)
        validation_predictions = np.where(
            pooled.positive_score_uncalibrated.to_numpy() >= 0.5, POSITIVE_LABEL, negative_label
        )
        score = float(balanced_accuracy_score(pooled.target_label.to_numpy(), validation_predictions))
        candidates.append({
            "C": c_value,
            "validation_parent_balanced_accuracy_against_weak_labels": score,
            "status": "EXPLORATORY_WEAK_LABEL_CONDITIONAL_NOT_SCIENTIFIC_VALIDATION",
        })
        if best is None or score > best[0]:
            best = (score, c_value)
    assert best is not None
    model = LogisticRegression(
        C=best[1], class_weight="balanced", max_iter=2000, random_state=20261227
    )
    model.fit(features[train_mask], target[train_mask], sample_weight=sample_weight)
    positive_index = list(model.classes_).index(POSITIVE_LABEL)
    validation_scores = model.predict_proba(features[validation_mask])[:, positive_index]
    validation_parent = _predict_labels(
        model, table.loc[validation_mask], validation_scores, negative_label=negative_label
    )
    margins = np.abs(validation_parent.positive_score_uncalibrated.to_numpy() - 0.5) * 2
    abstention_curve = []
    for quantile in (0.0, 0.25, 0.5, 0.75):
        cutoff = float(np.quantile(margins, quantile))
        accepted = margins >= cutoff
        abstention_curve.append({
            "validation_margin_quantile": quantile,
            "candidate_margin_cutoff_uncalibrated": cutoff,
            "coverage": float(accepted.mean()),
            "label": "EXPLORATORY_ONLY_NO_CALIBRATED_ABSTENTION_THRESHOLD",
        })

    test_scores = model.predict_proba(features[test_mask])[:, positive_index]
    test_parent = _predict_labels(
        model, table.loc[test_mask], test_scores, negative_label=negative_label
    )
    test_parent_margins = np.abs(test_parent.positive_score_uncalibrated.to_numpy() - 0.5) * 2
    for candidate in abstention_curve:
        cutoff = candidate["candidate_margin_cutoff_uncalibrated"]
        accepted = test_parent_margins >= cutoff
        accepted_rows = test_parent.loc[accepted]
        candidate.update({
            "cutoff_source": "VALIDATION_PARENT_MARGIN_QUANTILE",
            "test_parent_count": int(len(test_parent)),
            "test_accepted_parent_count": int(accepted.sum()),
            "test_abstained_parent_count": int((~accepted).sum()),
            "test_coverage": float(accepted.mean()) if len(accepted) else None,
            "test_accepted_counts_by_target_label": {
                label: int(accepted_rows.target_label.eq(label).sum())
                for label in (negative_label, POSITIVE_LABEL)
            },
            "test_false_positive_candidates_among_accepted_weak_negatives": int(
                accepted_rows.error_kind.eq("WEAK_NON_SIGN_FALSE_POSITIVE_CANDIDATE").sum()
            ),
            "test_false_negative_candidates_among_accepted_preliminary_positives": int(
                accepted_rows.error_kind.eq("PRELIMINARY_LIBRAS_FALSE_NEGATIVE_CANDIDATE").sum()
            ),
            "test_interpretation": "CONDITIONAL_ON_WEAK_OR_PRELIMINARY_SOURCE_LABELS_NOT_SCIENTIFIC_ERROR_RATES",
        })
    labels = [negative_label, POSITIVE_LABEL]
    matrix = confusion_matrix(test_parent.target_label, test_parent.prediction, labels=labels).tolist()
    denominators = {
        POSITIVE_LABEL: int(test_parent.target_label.eq(POSITIVE_LABEL).sum()),
        negative_label: int(test_parent.target_label.eq(negative_label).sum()),
    }
    errors_by_source = {}
    for source, group in test_parent.groupby("source_dataset", sort=True):
        errors_by_source[str(source)] = {
            "parents": int(len(group)),
            "declared_targets": dict(Counter(group.target_label)),
            "false_positive_candidates": int(group.error_kind.eq("WEAK_NON_SIGN_FALSE_POSITIVE_CANDIDATE").sum()),
            "false_negative_candidates": int(group.error_kind.eq("PRELIMINARY_LIBRAS_FALSE_NEGATIVE_CANDIDATE").sum()),
        }

    output_dir.mkdir(parents=True, exist_ok=False)
    model_dir.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    artifact_hash = _sha256(model_path)
    test_parent.to_csv(output_dir / "test-parent-predictions.csv", index=False, encoding="utf-8")
    model_metadata = {
        "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
        "model_lineage": "libras-temporal-sign-activity-detector",
        "model_version": f"temporal-content-head-{run_id}",
        "task": "preliminary Libras isolated-sign source examples vs weak non-sign action/gesture candidates",
        "feature_schema": "temporal-landmark-flow-v1; 19 values per temporal window",
        "positive_label": POSITIVE_LABEL,
        "negative_label": negative_label,
        "positive_label_reliability": "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE",
        "negative_label_reliability": "WEAK_NON_SIGN_CANDIDATE_NOT_EXPERT_REVIEWED",
        "training_window_rows_by_source": {
            str(source): int(count) for source, count in table.groupby("source_dataset").size().items()
        },
        "training_parent_video_counts_by_source": {
            str(source): int(group.source_id.nunique())
            for source, group in table.groupby("source_dataset", sort=True)
        },
        "source_weighting_policy": (
            "EQUAL_TOTAL_PARENT_WEIGHT_PER_DATASET_WITHIN_SUPERVISION_ROLE"
            if source_balanced_by_dataset else "EQUAL_PARENT_WEIGHT"
        ),
        "source_label_reliability_counts": {
            f"{source}|{role}|{reliability}": int(count)
            for (source, role, reliability), count in table.groupby(
                ["source_dataset", "supervision_role", "evidence_reliability"]
            ).size().items()
        },
        "data_license_review": {
            "ipn-hand-raw": "CC BY 4.0 stated by the official IPN Hand project",
            "HMDB51": "CC BY 4.0 stated by the official acquisition record",
            "v-librasil-raw": "NOT_RECORDED_IN_ACQUISITION_MANIFEST; release review required",
            "minds-libras-raw": "NOT_RECORDED_IN_ACQUISITION_MANIFEST; release review required",
        },
        "software_versions": _software_versions(),
        "scores": "uncalibrated class scores, not probability of certainty",
        "training_inventory": str(training_inventory_csv),
        "training_inventory_sha256": _sha256(training_inventory_csv),
        "window_features": str(window_csv),
        "window_features_sha256": _sha256(window_csv),
        "selected_C_from_validation_weak_labels": best[1],
        "validation_candidate_search": candidates,
        "decision_threshold_status": "DEFAULT_CLASS_ARGMAX_UNVALIDATED",
        "calibration_status": "NOT_CALIBRATED_NO_INDEPENDENT_SPECIALIST_REFERENCES",
        "test_parent_counts_by_target_label": denominators,
        "test_parent_balanced_accuracy_against_weak_source_labels": float(
            balanced_accuracy_score(test_parent.target_label, test_parent.prediction)
        ),
        "test_metric_status": "CONDITIONAL_ON_PRELIMINARY_POSITIVE_AND_WEAK_NEGATIVE_SOURCE_LABELS_NOT_SCIENTIFIC_VALIDATION",
        "test_confusion_labels": labels,
        "test_confusion_matrix_against_weak_labels": matrix,
        "test_source_breakdown": errors_by_source,
        "validation_abstention_curve": abstention_curve,
        "source_confounding": "PRESENT: preliminary positive examples come from V-LIBRASIL/MINDS-Libras; negative candidates come from source-separated action/gesture datasets.",
        "limitations": [
            "Positive source annotations describe isolated sign examples, not continuous Libras references.",
            "HMDB labels are weak action candidates, not reviewed proof of absence of signing.",
            "Held-out groups are not held-out dataset sources; source-independent language identification is not established.",
            "This content head complements the existing temporal activity model and does not alone prove translation suitability.",
        ],
        "weights_path": str(model_path),
        "weights_sha256": artifact_hash,
    }
    metadata_path.write_text(json.dumps(model_metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "run-report.json").write_text(
        json.dumps(model_metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return model_metadata


def evaluate_positive_source_holdout(
    *, window_csv: Path, training_inventory_csv: Path, source_balanced_by_dataset: bool = False,
) -> dict:
    """Measure transfer to each positive dataset source held out from fitting."""
    with training_inventory_csv.open("r", encoding="utf-8-sig", newline="") as stream:
        inventory = list(csv.DictReader(stream))
    allowed = {
        (row["source_dataset"], row["source_id"], row["sha256"].casefold(), row["partition"]): row
        for row in inventory
    }
    table = pd.read_csv(window_csv)
    table = table[table.inclusion_status.eq("INCLUDED") & table.feature_json.notna()].copy()
    keep: list[bool] = []
    target_labels: list[str] = []
    for row in table.itertuples(index=False):
        key = (row.source_dataset, row.source_id, str(row.parent_sha256).casefold(), row.partition)
        inventory_row = allowed.get(key)
        role = str(row.supervision_role)
        keep.append(inventory_row is not None and role in ROLE_TO_TARGET)
        target_labels.append(ROLE_TO_TARGET.get(role, "UNKNOWN"))
    mask = np.asarray(keep, dtype=bool)
    table = table.loc[mask].copy()
    table["target_label"] = np.asarray(target_labels, dtype=object)[mask]
    features = np.stack([np.asarray(json.loads(value), dtype=np.float32) for value in table.feature_json])
    source = table.source_dataset.to_numpy(dtype=str)
    target = table.target_label.to_numpy(dtype=str)
    partition = table.partition.to_numpy(dtype=str)
    groups = table.split_group.to_numpy(dtype=str)
    parent = table.parent_sha256.to_numpy(dtype=str)
    positive_sources = sorted(set(source[target == POSITIVE_LABEL]))
    results = {}
    for heldout_source in positive_sources:
        train_mask = (partition == "train") & (source != heldout_source)
        validation_mask = (partition == "validation") & (source != heldout_source)
        test_mask = (partition == "test") & ((source == heldout_source) | (target == NEGATIVE_LABEL))
        if set(target[train_mask]) != {POSITIVE_LABEL, NEGATIVE_LABEL} or set(target[validation_mask]) != {POSITIVE_LABEL, NEGATIVE_LABEL}:
            raise ValueError(f"Holdout da fonte {heldout_source} não tem as duas classes em treino/validação")
        for other in ("validation", "test"):
            if set(groups[train_mask]) & set(groups[partition == other]):
                raise ValueError(f"grupo de {heldout_source} cruza treino e {other}")
            if set(parent[train_mask]) & set(parent[partition == other]):
                raise ValueError(f"fingerprint cruza treino e {other}")
        best: tuple[float, float] | None = None
        for c_value in (0.01, 0.1, 1.0, 10.0):
            model = LogisticRegression(C=c_value, class_weight="balanced", max_iter=2000, random_state=20261227)
            model.fit(
            features[train_mask], target[train_mask],
            sample_weight=_parent_sample_weights(
                table.loc[train_mask], source_balanced_by_dataset=source_balanced_by_dataset,
            ),
        )
            positive_index = list(model.classes_).index(POSITIVE_LABEL)
            scores = model.predict_proba(features[validation_mask])[:, positive_index]
            validation = table.loc[validation_mask].copy()
            pooled = _pooled_parent_rows(validation, scores)
            predictions = np.where(pooled.positive_score_uncalibrated.to_numpy() >= 0.5, POSITIVE_LABEL, NEGATIVE_LABEL)
            score = float(balanced_accuracy_score(pooled.target_label.to_numpy(), predictions))
            if best is None or score > best[0]:
                best = (score, c_value)
        assert best is not None
        model = LogisticRegression(C=best[1], class_weight="balanced", max_iter=2000, random_state=20261227)
        model.fit(
            features[train_mask], target[train_mask],
            sample_weight=_parent_sample_weights(
                table.loc[train_mask], source_balanced_by_dataset=source_balanced_by_dataset,
            ),
        )
        positive_index = list(model.classes_).index(POSITIVE_LABEL)
        scores = model.predict_proba(features[test_mask])[:, positive_index]
        pooled = _predict_labels(model, table.loc[test_mask], scores)
        labels = [NEGATIVE_LABEL, POSITIVE_LABEL]
        breakdown = {}
        for source_name, group in pooled.groupby("source_dataset", sort=True):
            breakdown[str(source_name)] = {
                "parents": int(len(group)),
                "declared_targets": dict(Counter(group.target_label)),
                "false_positive_candidates": int(group.error_kind.eq("WEAK_NON_SIGN_FALSE_POSITIVE_CANDIDATE").sum()),
                "false_negative_candidates": int(group.error_kind.eq("PRELIMINARY_LIBRAS_FALSE_NEGATIVE_CANDIDATE").sum()),
            }
        results[heldout_source] = {
            "heldout_positive_source": heldout_source,
            "train_positive_sources": sorted(set(source[train_mask & (target == POSITIVE_LABEL)])),
            "test_heldout_source_parents": int(pooled.source_dataset.eq(heldout_source).sum()),
            "selected_C_on_nonheldout_validation_sources": best[1],
            "validation_balanced_accuracy_weak_labels": best[0],
            "test_confusion_labels": labels,
            "test_confusion_matrix_against_source_labels": confusion_matrix(pooled.target_label, pooled.prediction, labels=labels).tolist(),
            "test_source_breakdown": breakdown,
            "status": "SOURCE_HELD_OUT_EXPLORATORY_WEAK_LABEL_GENERALIZATION_NOT_SCIENTIFIC_VALIDATION",
        }
    return {
        "schema_version": "libras-content-positive-source-holdout.v1",
        "window_features_sha256": _sha256(window_csv),
        "training_inventory_sha256": _sha256(training_inventory_csv),
        "source_holdout_experiments": results,
        "interpretation": "A positive dataset source is excluded from train and validation for each fold. HMDB remains a weak negative source, not a reviewed non-sign reference.",
        "limitations": [
            "There are only two existing positive dataset sources, both containing isolated sign examples.",
            "A held-out positive dataset tests source transfer for these data, not language-level performance on natural unseen Libras videos.",
            "No calibration or specialist-reference metrics are estimable from these source labels.",
        ],
    }
