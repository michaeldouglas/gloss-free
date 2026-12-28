"""Temporal activity evidence structures and utilities.

This module deliberately keeps weak source labels and missing observations
explicit. It does not identify a sign language or determine dataset readiness.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath

import numpy as np


TEMPORAL_FEATURE_SCHEMA = "temporal-landmark-flow-v1"
TEMPORAL_WINDOW_SECONDS = 1.0  # provisional implementation parameter; not scientifically validated
TEMPORAL_ASSESSMENT_SCHEMA = "temporal-assessment.v1"
TEMPORAL_MODEL_VERSION = "temporal-window-activity-v1"


@dataclass(frozen=True)
class TemporalFeatureSequence:
    timestamps_seconds: np.ndarray
    flow: np.ndarray
    visibility: np.ndarray
    extraction_status: str = "SUCCESS"
    feature_schema_version: str = TEMPORAL_FEATURE_SCHEMA

    @classmethod
    def from_arrays(
        cls,
        *,
        timestamps_seconds: np.ndarray,
        flow: np.ndarray,
        visibility: np.ndarray,
        extraction_status: str = "SUCCESS",
        feature_schema_version: str = TEMPORAL_FEATURE_SCHEMA,
    ) -> "TemporalFeatureSequence":
        timestamps = np.asarray(timestamps_seconds, dtype=np.float64)
        motion = np.asarray(flow, dtype=np.float32)
        observed = np.asarray(visibility, dtype=np.float32)
        if timestamps.ndim != 1:
            raise ValueError("timestamps_seconds deve ser um vetor")
        if motion.ndim != 2 or observed.ndim != 2 or motion.shape[1:] != (75,) or observed.shape != motion.shape:
            raise ValueError("flow e visibility devem ter largura 75 e formas pareadas")
        if len(timestamps) != len(motion):
            raise ValueError("timestamps e características devem ter o mesmo comprimento")
        if not np.isfinite(timestamps).all() or not np.isfinite(motion).all() or not np.isfinite(observed).all():
            raise ValueError("timestamps e características devem ser finitas")
        if len(timestamps) > 1 and not np.all(np.diff(timestamps) > 0):
            raise ValueError("timestamps devem ser estritamente crescentes")
        if np.any(timestamps < 0):
            raise ValueError("timestamps não podem ser negativos")
        if np.any((observed < 0) | (observed > 1)):
            raise ValueError("visibility deve permanecer no intervalo [0, 1]")
        if extraction_status not in {"SUCCESS", "INSUFFICIENT_EVIDENCE", "ERROR"}:
            raise ValueError(f"Estado de extração desconhecido: {extraction_status}")
        return cls(timestamps, motion, observed, extraction_status, feature_schema_version)


def flow_timestamps(frame_timestamps_seconds: np.ndarray) -> np.ndarray:
    """Return midpoint timestamps for pairwise flow between decoded frames."""
    timestamps = np.asarray(frame_timestamps_seconds, dtype=np.float64)
    if timestamps.ndim != 1 or not np.isfinite(timestamps).all():
        raise ValueError("timestamps dos frames devem ser um vetor finito")
    if len(timestamps) > 1 and not np.all(np.diff(timestamps) > 0):
        raise ValueError("timestamps dos frames devem ser estritamente crescentes")
    return ((timestamps[:-1] + timestamps[1:]) / 2.0).astype(np.float64)


@dataclass(frozen=True)
class TemporalWindow:
    start_seconds: float
    end_seconds: float
    features: np.ndarray | None
    duration_seconds: float
    boundary_status: str = "INTERIOR"
    inclusion_status: str = "INCLUDED"


def build_temporal_windows(
    sequence: TemporalFeatureSequence,
    *,
    video_duration_seconds: float,
    window_seconds: float = TEMPORAL_WINDOW_SECONDS,
    splice_offsets_seconds: tuple[float, ...] = (),
) -> list[TemporalWindow]:
    """Build deterministic non-overlapping windows, retaining a partial tail."""
    from libras_translation.model.activity_detector import _video_feature_vector

    if not np.isfinite(video_duration_seconds) or video_duration_seconds < 0:
        raise ValueError("duração do vídeo deve ser finita e não negativa")
    if not np.isfinite(window_seconds) or window_seconds <= 0:
        raise ValueError("duração candidata da janela deve ser positiva e finita")
    if any(not np.isfinite(value) or value < 0 or value > video_duration_seconds for value in splice_offsets_seconds):
        raise ValueError("offset de splice fora da duração do vídeo")
    windows: list[TemporalWindow] = []
    start = 0.0
    while start < video_duration_seconds:
        end = min(start + window_seconds, video_duration_seconds)
        indexes = (sequence.timestamps_seconds >= start) & (sequence.timestamps_seconds < end)
        boundary = any(start < offset < end for offset in splice_offsets_seconds)
        enough = bool(indexes.any()) and sequence.extraction_status == "SUCCESS"
        features = _video_feature_vector(sequence.flow[indexes], sequence.visibility[indexes]) if enough else None
        inclusion = "EXCLUDED_BOUNDARY" if boundary else ("INCLUDED" if enough else "INSUFFICIENT_EVIDENCE")
        windows.append(TemporalWindow(
            start_seconds=float(start), end_seconds=float(end), features=features,
            duration_seconds=float(end - start),
            boundary_status="MIXED_OR_UNCERTAIN" if boundary else ("INTERIOR" if enough else "UNKNOWN"),
            inclusion_status=inclusion,
        ))
        start = end
    return windows


def temporal_cache_key(
    *, parent_sha256: str, partition: str, pose_sha256: str, hand_sha256: str,
    sample_fps: float, schema_version: str = TEMPORAL_FEATURE_SCHEMA,
) -> str:
    payload = {
        "parent_sha256": parent_sha256, "partition": partition,
        "pose_sha256": pose_sha256, "hand_sha256": hand_sha256,
        "sample_fps": float(sample_fps), "schema_version": schema_version,
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def resolve_inventory_video_path(path_value: str, app_root: Path) -> Path:
    """Resolve a host-recorded inventory path inside the app's read-only raw mount."""
    raw_root = (app_root / "data" / "raw").resolve()
    candidate = Path(path_value)
    if candidate.is_file():
        resolved = candidate.resolve()
        try:
            resolved.relative_to(raw_root)
        except ValueError as exc:
            raise ValueError("inventário aponta para fora da pasta data/raw") from exc
        return resolved
    windows_parts = PureWindowsPath(path_value).parts
    lower_parts = [part.casefold() for part in windows_parts]
    for index in range(len(lower_parts) - 1):
        if lower_parts[index:index + 2] == ["data", "raw"]:
            relative = Path(*windows_parts[index + 2:])
            if ".." in relative.parts:
                raise ValueError("caminho do inventário contém traversal")
            resolved = (raw_root / relative).resolve()
            try:
                resolved.relative_to(raw_root)
            except ValueError as exc:
                raise ValueError("inventário aponta para fora da pasta data/raw") from exc
            return resolved
    raise ValueError("caminho do inventário não pode ser mapeado para o mount data/raw")


def write_temporal_cache(
    cache_root: Path, *, key: str, sequence: TemporalFeatureSequence, provenance: dict,
    duration_seconds: float | None = None,
) -> Path:
    """Write a content-addressed cache entry without replacing existing evidence."""
    cache_root.mkdir(parents=True, exist_ok=True)
    output = cache_root / f"{key}.json"
    if output.exists():
        raise FileExistsError(output)
    if duration_seconds is not None and (not np.isfinite(duration_seconds) or duration_seconds <= 0):
        raise ValueError("duração do cache temporal deve ser positiva e finita")
    payload = {
        "feature_schema_version": sequence.feature_schema_version,
        "extraction_status": sequence.extraction_status,
        "timestamps_seconds": sequence.timestamps_seconds.tolist(),
        "flow": sequence.flow.tolist(), "visibility": sequence.visibility.tolist(),
        "provenance": provenance,
        "duration_seconds": float(duration_seconds) if duration_seconds is not None else None,
    }
    temporary = output.with_suffix(".json.tmp")
    if temporary.exists():
        raise FileExistsError(temporary)
    temporary.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    # A hard link is an atomic create-if-absent operation on the same volume;
    # it cannot overwrite a concurrent or pre-existing cache artifact.
    os.link(temporary, output)
    temporary.unlink()
    return output


def read_temporal_cache(path: Path, *, expected_provenance: dict) -> tuple[TemporalFeatureSequence, dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("provenance") != expected_provenance:
        raise ValueError("proveniência do cache temporal não corresponde à fonte esperada")
    sequence = TemporalFeatureSequence.from_arrays(
        timestamps_seconds=np.asarray(payload["timestamps_seconds"], dtype=np.float64),
        flow=np.asarray(payload["flow"], dtype=np.float32),
        visibility=np.asarray(payload["visibility"], dtype=np.float32),
        extraction_status=payload["extraction_status"],
        feature_schema_version=payload["feature_schema_version"],
    )
    return sequence, payload["provenance"]


def extract_temporal_inventory(inventory_csv: Path, app_root: Path, *, run_id: str) -> dict:
    """Extract temporal sequences from the frozen labelled inventory, without touching raw data."""
    import pandas as pd

    from libras_translation.model.activity_detector import (
        HAND_TASK, POSE_TASK, SAMPLE_FPS, ActivityFeatureExtractor, _sha,
    )

    inventory = pd.read_csv(inventory_csv)
    required = {
        "source_dataset", "source_id", "source_label", "path", "sha256", "partition",
        "supervision_role", "evidence_reliability", "split_group", "file_status", "split_status",
    }
    if not required.issubset(inventory.columns):
        raise ValueError(f"Colunas ausentes no inventário: {sorted(required - set(inventory.columns))}")
    selected = inventory[
        inventory.supervision_role.isin(["PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"])
        & inventory.file_status.eq("PRESENT")
        & inventory.split_status.eq("INCLUDED")
    ].copy()
    if selected.source_id.duplicated().any():
        raise ValueError("source_id duplicado no inventário selecionado")
    if selected.sha256.duplicated().any():
        raise ValueError("fingerprint duplicado no inventário selecionado; resolver identidade antes do cache")
    output_root = app_root / "data" / "processed" / "signing-activity-temporal" / run_id
    if output_root.exists():
        raise FileExistsError(output_root)
    output_root.mkdir(parents=True)
    cache_root = app_root / "data" / "processed" / "signing-activity-temporal" / "feature-cache"
    rows: list[dict] = []
    errors: dict[str, int] = {}
    cache_hits = 0
    pose_path = app_root / "model" / POSE_TASK
    hand_path = app_root / "model" / HAND_TASK
    pose_sha, hand_sha = _sha(pose_path), _sha(hand_path)
    with ActivityFeatureExtractor(app_root) as extractor:
        for index, source in enumerate(selected.to_dict("records"), 1):
            path = resolve_inventory_video_path(str(source["path"]), app_root)
            provenance = {
                "source_dataset": source["source_dataset"], "source_id": source["source_id"],
                "source_label": source["source_label"], "parent_sha256": source["sha256"],
                "partition": source["partition"], "supervision_role": source["supervision_role"],
                "evidence_reliability": source["evidence_reliability"], "split_group": source["split_group"],
            }
            key = temporal_cache_key(
                parent_sha256=source["sha256"], partition=source["partition"],
                pose_sha256=pose_sha, hand_sha256=hand_sha, sample_fps=SAMPLE_FPS,
            )
            cache_path = cache_root / f"{key}.json"
            try:
                if not path.is_file() or _sha(path) != source["sha256"]:
                    raise ValueError("fonte ausente ou fingerprint divergente do inventário congelado")
                if cache_path.is_file():
                    sequence, _ = read_temporal_cache(cache_path, expected_provenance=provenance)
                    cache_hits += 1
                    cached_payload = json.loads(cache_path.read_text(encoding="utf-8"))
                    duration = cached_payload.get("duration_seconds")
                    if duration is None:
                        # Legacy feature caches predate duration persistence. Recover
                        # metadata from the fingerprint-verified source without rerunning
                        # pose/hand inference or modifying the existing cache entry.
                        duration = _probe_media(path)["duration_seconds"]
                    diagnostics = {"cache_hit": True, "duration_seconds": float(duration)}
                else:
                    sequence, _, diagnostics = extractor.extract_temporal(path)
                    write_temporal_cache(
                        cache_root, key=key, sequence=sequence, provenance=provenance,
                        duration_seconds=diagnostics.get("duration_seconds"),
                    )
                    diagnostics = {**diagnostics, "cache_hit": False}
                rows.append({
                    **provenance, "cache_key": key, "cache_path": str(cache_path),
                    "feature_schema_version": sequence.feature_schema_version,
                    "extraction_status": sequence.extraction_status,
                    "sample_count": len(sequence.timestamps_seconds),
                    "duration_seconds": diagnostics.get("duration_seconds"),
                    "diagnostics_json": json.dumps(diagnostics, ensure_ascii=False, separators=(",", ":")),
                    "error": None,
                })
            except Exception as exc:
                error_type = type(exc).__name__
                errors[error_type] = errors.get(error_type, 0) + 1
                rows.append({**provenance, "cache_key": key, "cache_path": None,
                    "feature_schema_version": TEMPORAL_FEATURE_SCHEMA, "extraction_status": "ERROR",
                    "sample_count": 0, "duration_seconds": None, "diagnostics_json": "{}",
                    "error": f"{error_type}: {exc}"})
            if index % 25 == 0 or index == len(selected):
                print(f"Extração temporal: {index}/{len(selected)}", flush=True)
    sequence_table = pd.DataFrame(rows)
    sequence_path = output_root / "sequences.csv"
    sequence_table.to_csv(sequence_path, index=False)
    manifest = {
        "run_id": run_id, "input_inventory": str(inventory_csv), "selected_rows": len(selected),
        "success_count": int(sequence_table.extraction_status.eq("SUCCESS").sum()),
        "insufficient_evidence_count": int(sequence_table.extraction_status.eq("INSUFFICIENT_EVIDENCE").sum()),
        "error_count": int(sequence_table.extraction_status.eq("ERROR").sum()), "error_types": errors,
        "cache_hits": cache_hits, "sequence_manifest": str(sequence_path),
        "cache_root": str(cache_root), "pose_sha256": pose_sha, "hand_sha256": hand_sha,
        "sample_fps": SAMPLE_FPS, "feature_schema_version": TEMPORAL_FEATURE_SCHEMA,
        "raw_sources_written": False,
    }
    manifest_path = output_root / "run-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"run_root": output_root, "sequences": sequence_path, "manifest": manifest_path, "summary": manifest}


def predict_temporal_windows(
    windows: list[TemporalWindow], classifier, *, positive_class: str,
    candidate_threshold: float, abstention_margin: float,
) -> list[dict]:
    """Emit uncalibrated per-window candidates; excluded/missing windows abstain."""
    if not np.isfinite(candidate_threshold) or not 0 <= candidate_threshold <= 1:
        raise ValueError("limiar candidato deve permanecer em [0, 1]")
    if not np.isfinite(abstention_margin) or not 0 <= abstention_margin <= 1:
        raise ValueError("margem exploratória de abstenção deve permanecer em [0, 1]")
    classes = list(getattr(classifier, "classes_", []))
    if positive_class not in classes or len(classes) != 2:
        raise ValueError("o modelo temporal deve declarar exatamente duas classes, incluindo a classe positiva")
    positive_index = classes.index(positive_class)
    predictions: list[dict] = []
    for window in windows:
        base = {
            "start_seconds": window.start_seconds, "end_seconds": window.end_seconds,
            "evidence_reliability": "WEAK", "source_interval": "ORIGINAL",
            "boundary_origin": "MODEL_CANDIDATE", "probability_status": "UNAVAILABLE",
            "activity_probability": None, "recommendation": "Revisar outras evidências; atividade candidata não confirma Libras nem prontidão gloss-free.",
        }
        if window.inclusion_status == "EXCLUDED_BOUNDARY" or window.boundary_status == "MIXED_OR_UNCERTAIN":
            predictions.append({**base, "prediction_status": "ABSTAINED", "abstention_reason": "MIXED_OR_UNCERTAIN_BOUNDARY"})
            continue
        if window.features is None or window.inclusion_status != "INCLUDED":
            predictions.append({**base, "prediction_status": "INSUFFICIENT_EVIDENCE", "abstention_reason": "TEMPORAL_FEATURES_UNAVAILABLE"})
            continue
        probabilities = np.asarray(classifier.predict_proba(np.asarray(window.features, dtype=np.float32).reshape(1, -1))[0], dtype=np.float64)
        if probabilities.shape != (2,) or not np.isfinite(probabilities).all():
            predictions.append({**base, "prediction_status": "INSUFFICIENT_EVIDENCE", "abstention_reason": "MODEL_OUTPUT_INVALID"})
            continue
        probability = float(probabilities[positive_index])
        margin = float(np.max(probabilities) - np.partition(probabilities, -2)[-2])
        if margin < abstention_margin:
            status, reason = "ABSTAINED", "BELOW_EXPLORATORY_VALIDATION_MARGIN"
            activity_probability = None
            probability_status = "UNAVAILABLE"
        elif probability >= candidate_threshold:
            status, reason = "CANDIDATE_ACTIVITY", None
            activity_probability = probability
            probability_status = "UNCALIBRATED"
        else:
            status, reason = "CANDIDATE_INACTIVE", None
            activity_probability = probability
            probability_status = "UNCALIBRATED"
        predictions.append({
            **base, "prediction_status": status, "abstention_reason": reason,
            "activity_probability": activity_probability, "probability_status": probability_status,
            "confidence_margin_uncalibrated": margin,
        })
    return predictions


def temporal_assessment_record(
    *, input_path: Path, input_sha256: str, duration_seconds: float | None,
    artifact_id: str, artifact_sha256: str | None, model_status: str,
    feature_schema: str, intervals: list[dict],
) -> dict:
    """Validate and serialize the conservative Portuguese CLI evidence contract."""
    previous_end = -1.0
    summary = {key: 0 for key in ("CANDIDATE_ACTIVITY", "CANDIDATE_INACTIVE", "ABSTAINED", "INSUFFICIENT_EVIDENCE")}
    for interval in intervals:
        start, end = interval.get("start_seconds"), interval.get("end_seconds")
        if not isinstance(start, (float, int)) or not isinstance(end, (float, int)) or not np.isfinite([start, end]).all():
            raise ValueError("intervalo temporal deve ter limites finitos")
        if start < 0 or end <= start or start < previous_end or (duration_seconds is not None and end > duration_seconds + 1e-6):
            raise ValueError("intervalo temporal inválido, fora de ordem ou além da duração")
        previous_end = float(end)
        status = interval.get("prediction_status")
        if status not in summary:
            raise ValueError("estado de predição temporal não reconhecido")
        summary[status] += 1
        if interval.get("probability_status") not in {"UNCALIBRATED", "UNAVAILABLE"}:
            raise ValueError("probabilidade deve permanecer explicitamente não calibrada ou indisponível")
        if status in {"ABSTAINED", "INSUFFICIENT_EVIDENCE"} and interval.get("activity_probability") is not None:
            raise ValueError("intervalo abstido/insuficiente não deve publicar uma probabilidade decisória")
        probability = interval.get("activity_probability")
        if probability is not None and (not isinstance(probability, (int, float)) or not np.isfinite(probability) or not 0 <= probability <= 1):
            raise ValueError("probabilidade de atividade deve ser finita e permanecer em [0, 1]")
    return {
        "schema_version": TEMPORAL_ASSESSMENT_SCHEMA,
        "input_path": str(input_path.resolve()), "input_sha256": input_sha256,
        "video_duration_seconds": duration_seconds,
        "model": {"artifact_id": artifact_id, "sha256": artifact_sha256, "status": model_status, "feature_schema": feature_schema},
        "evidence_reliability": "WEAK",
        "intervals": intervals,
        "evidence_summary": summary,
        "limitations": [
            "Probabilidades e estados são experimentais e não calibrados.",
            "Rótulos de treino são positivos preliminares e candidatos negativos fracos; não equivalem a referência humana.",
            "Atividade candidata não identifica Libras nem valida conteúdo linguístico ou alvo textual.",
            "Atividade isolada não pode aprovar adequação para treinamento de tradução gloss-free.",
        ],
        "readiness_effect": "SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO",
    }


def prepare_temporal_window_table(
    sequence_manifest: Path, output_csv: Path, *, window_seconds: float = TEMPORAL_WINDOW_SECONDS,
) -> dict:
    """Materialize weakly supervised window rows from cached sequences only."""
    import pandas as pd

    manifest = pd.read_csv(sequence_manifest)
    required = {
        "source_dataset", "source_id", "source_label", "parent_sha256", "partition",
        "supervision_role", "evidence_reliability", "split_group", "cache_path",
        "extraction_status", "duration_seconds",
    }
    if not required.issubset(manifest.columns):
        raise ValueError(f"Colunas ausentes no manifesto temporal: {sorted(required - set(manifest.columns))}")
    if output_csv.exists():
        raise FileExistsError(output_csv)
    rows: list[dict] = []
    excluded: dict[str, int] = {}
    for source in manifest.to_dict("records"):
        if source["extraction_status"] != "SUCCESS" or not isinstance(source["cache_path"], str):
            status = "PARENT_SEQUENCE_UNAVAILABLE"
            excluded[status] = excluded.get(status, 0) + 1
            continue
        cache_path = Path(source["cache_path"])
        payload = json.loads(cache_path.read_text(encoding="utf-8"))
        provenance = payload.get("provenance", {})
        if provenance.get("parent_sha256") != source["parent_sha256"] or provenance.get("partition") != source["partition"] or provenance.get("split_group") != source["split_group"]:
            raise ValueError(f"proveniência divergente para {source['source_id']}")
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=np.asarray(payload["timestamps_seconds"], dtype=np.float64),
            flow=np.asarray(payload["flow"], dtype=np.float32),
            visibility=np.asarray(payload["visibility"], dtype=np.float32),
            extraction_status=payload["extraction_status"],
            feature_schema_version=payload["feature_schema_version"],
        )
        windows = build_temporal_windows(
            sequence, video_duration_seconds=float(source["duration_seconds"]), window_seconds=window_seconds,
        )
        if source["supervision_role"] == "PRELIMINARY_POSITIVE":
            target = "SIGN_ACTIVITY_PRELIMINARY"
        elif source["source_dataset"] == "HMDB51":
            target = "HMDB_WEAK_NEGATIVE_CANDIDATE"
        else:
            target = f"{source['source_dataset'].upper()}_WEAK_NEGATIVE_CANDIDATE"
        for ordinal, window in enumerate(windows):
            rows.append({
                **{key: source[key] for key in (
                    "source_dataset", "source_id", "source_label", "parent_sha256", "partition",
                    "supervision_role", "evidence_reliability", "split_group",
                )},
                "window_ordinal": ordinal, "start_seconds": window.start_seconds,
                "end_seconds": window.end_seconds, "window_duration_seconds": window.duration_seconds,
                "window_seconds_candidate": float(window_seconds),
                "weak_video_label": target, "label_reliability": source["evidence_reliability"],
                "boundary_status": window.boundary_status, "inclusion_status": window.inclusion_status,
                "feature_json": json.dumps(window.features.tolist(), separators=(",", ":")) if window.features is not None else None,
            })
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    table = pd.DataFrame(rows)
    table.to_csv(output_csv, index=False)
    return {
        "window_table": str(output_csv), "window_rows": len(table),
        "included_windows": int(table.inclusion_status.eq("INCLUDED").sum()) if len(table) else 0,
        "excluded_windows": int((~table.inclusion_status.eq("INCLUDED")).sum()) if len(table) else 0,
        "excluded_parent_reasons": excluded,
        "window_seconds_candidate": window_seconds,
        "window_duration_status": "PROVISIONAL_NOT_SCIENTIFICALLY_VALIDATED",
        "label_status": "INHERITED_WEAK_VIDEO_LABEL_NOT_WINDOW_GOLD_TRUTH",
    }


def select_synthetic_mixture_pairs(inventory_csv: Path) -> list[dict]:
    """Choose deterministic, one-use, same-partition pairs from frozen weak roles."""
    import pandas as pd

    table = pd.read_csv(inventory_csv)
    required = {
        "source_dataset", "source_id", "source_label", "path", "sha256", "partition",
        "supervision_role", "evidence_reliability", "split_group", "file_status", "split_status",
    }
    if not required.issubset(table.columns):
        raise ValueError(f"Colunas ausentes no inventário: {sorted(required - set(table.columns))}")
    eligible = table[
        table.supervision_role.isin(["PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"])
        & table.file_status.eq("PRESENT") & table.split_status.eq("INCLUDED")
    ].copy()
    if eligible.sha256.duplicated().any():
        raise ValueError("fingerprints de pais duplicados impedem a seleção segura de misturas")
    pairs: list[dict] = []
    for partition in ("train", "validation", "test"):
        current = eligible[eligible.partition.eq(partition)]
        positives = current[current.supervision_role.eq("PRELIMINARY_POSITIVE")].sort_values(["split_group", "source_id"])
        negatives = current[current.supervision_role.eq("WEAK_NEGATIVE_CANDIDATE")].sort_values(["source_label", "source_id"])
        if positives.empty or negatives.empty:
            continue
        # Round-robin group/action queues avoid exhausting one signer group or
        # one HMDB action label before another eligible group is represented.
        positive_queues = [group.to_dict("records") for _, group in positives.groupby("split_group", sort=True)]
        negative_queues = [group.to_dict("records") for _, group in negatives.groupby("source_label", sort=True)]
        ordered_positives: list[dict] = []
        ordered_negatives: list[dict] = []
        for queues, output in ((positive_queues, ordered_positives), (negative_queues, ordered_negatives)):
            while any(queues):
                for queue in queues:
                    if queue:
                        output.append(queue.pop(0))
        pair_count = min(len(ordered_positives), len(ordered_negatives))
        for index in range(pair_count):
            positive, negative = ordered_positives[index], ordered_negatives[index]
            ordered = [positive, negative] if index % 2 == 0 else [negative, positive]
            digest = hashlib.sha256(f"{partition}:{ordered[0]['sha256']}:{ordered[1]['sha256']}".encode()).hexdigest()[:20]
            parents = []
            for ordinal, parent in enumerate(ordered):
                parents.append({
                    "ordinal": ordinal, "source_dataset": parent["source_dataset"], "source_id": parent["source_id"],
                    "source_label": parent["source_label"], "source_path": parent["path"],
                    "parent_sha256": parent["sha256"], "partition": partition,
                    "supervision_role": parent["supervision_role"], "evidence_reliability": parent["evidence_reliability"],
                    "split_group": parent["split_group"],
                })
            pairs.append({"mixture_id": f"mix-{digest}", "partition": partition, "parents": parents})
    seen = [parent["parent_sha256"] for pair in pairs for parent in pair["parents"]]
    if len(seen) != len(set(seen)):
        raise ValueError("um pai não pode ser reutilizado dentro do run de misturas")
    return pairs


def _probe_media(path: Path) -> dict:
    completed = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,format_name:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_frames,duration,time_base",
         "-of", "json", str(path)],
        check=True, capture_output=True, text=True, timeout=120,
    )
    payload = json.loads(completed.stdout)
    video_streams = [stream for stream in payload.get("streams", []) if stream.get("codec_type") == "video"]
    if not video_streams:
        raise ValueError(f"ffprobe não encontrou stream de vídeo: {path}")
    duration = float(video_streams[0].get("duration") or payload.get("format", {}).get("duration") or 0)
    if not np.isfinite(duration) or duration <= 0:
        raise ValueError(f"duração de vídeo ausente ou inválida: {path}")
    return {"duration_seconds": duration, "video_stream": video_streams[0], "format": payload.get("format", {})}


def evaluate_synthetic_boundary_agreement(
    mixture_records: list[dict], prediction_records: list[dict], *, tolerance_seconds: float,
) -> dict:
    """Compare candidate interval edges with known synthetic splices, not sign boundaries."""
    if not np.isfinite(tolerance_seconds) or tolerance_seconds < 0:
        raise ValueError("tolerância candidata deve ser finita e não negativa")
    predictions_by_hash = {
        prediction.get("input_sha256"): prediction
        for prediction in prediction_records if prediction.get("input_sha256")
    }
    boundary_rows = []
    missing_predictions = 0
    for mixture in mixture_records:
        if mixture.get("status") != "VERIFIED":
            continue
        prediction = predictions_by_hash.get(mixture.get("derivative_sha256"))
        if prediction is None:
            missing_predictions += 1
            continue
        candidate_edges = [
            float(value)
            for interval in prediction.get("intervals", [])
            if interval.get("prediction_status") == "CANDIDATE_ACTIVITY"
            for value in (interval.get("start_seconds"), interval.get("end_seconds"))
            if isinstance(value, (int, float)) and np.isfinite(value)
        ]
        for splice in mixture.get("splice_offsets_seconds", []):
            nearest = min((abs(edge - float(splice)) for edge in candidate_edges), default=None)
            boundary_rows.append({
                "mixture_id": mixture.get("mixture_id"), "derivative_sha256": mixture.get("derivative_sha256"),
                "known_synthetic_splice_seconds": float(splice), "nearest_candidate_activity_edge_error_seconds": nearest,
                "within_candidate_tolerance": nearest is not None and nearest <= tolerance_seconds,
            })
    comparable = [row for row in boundary_rows if row["nearest_candidate_activity_edge_error_seconds"] is not None]
    return {
        "status": "DESCRIPTIVE_SYNTHETIC_BOUNDARY_DIAGNOSTIC",
        "candidate_tolerance_seconds": tolerance_seconds,
        "tolerance_validation_status": "NOT_SCIENTIFICALLY_VALIDATED",
        "known_splice_count": len(boundary_rows), "comparable_splice_count": len(comparable),
        "missing_prediction_count": missing_predictions,
        "candidate_edges_within_tolerance": sum(row["within_candidate_tolerance"] for row in comparable),
        "candidate_edge_agreement_rate": (
            sum(row["within_candidate_tolerance"] for row in comparable) / len(comparable) if comparable else None
        ),
        "boundaries": boundary_rows,
        "interpretation_limit": "Splices são limites artificiais conhecidos entre pais; não são anotações de limites de Libras ou verdade-terreno linguística. As bordas candidatas compartilham a grade fixa de janelas e esse diagnóstico não mede localização temporal independente.",
    }


def invalid_synthetic_mixture_ids(manifest_path: Path) -> set[str]:
    """Return exact mixture IDs recorded INVALID in an append-only run manifest."""
    invalid: set[str] = set()
    with Path(manifest_path).open(encoding="utf-8") as manifest:
        for line_number, line in enumerate(manifest, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"linha JSON inválida no manifesto de misturas: {line_number}") from exc
            if record.get("status") == "INVALID":
                mixture_id = record.get("mixture_id")
                if not isinstance(mixture_id, str) or not mixture_id:
                    raise ValueError(f"falha sem mixture_id no manifesto, linha {line_number}")
                invalid.add(mixture_id)
    return invalid


def derive_synthetic_mixtures(
    inventory_csv: Path, app_root: Path, *, run_id: str, retry_invalid_from: Path | None = None,
) -> dict:
    """Enforce fixed container and volume boundaries before deriving mixtures."""
    if Path.cwd().as_posix() != "/workspace/app":
        raise RuntimeError("misturas de vídeo só podem ser derivadas dentro do container video-processing fixado")
    root = Path(app_root).resolve()
    if root != Path("/workspace/app"):
        raise RuntimeError("app_root precisa ser exatamente /workspace/app no container video-processing fixado")
    inventory_path = Path(inventory_csv).resolve()
    try:
        inventory_path.relative_to((root / "data" / "processed").resolve())
    except ValueError as exc:
        raise ValueError("inventário precisa estar sob /workspace/app/data/processed") from exc
    retry_path = Path(retry_invalid_from).resolve() if retry_invalid_from is not None else None
    return _derive_synthetic_mixtures_validated(
        inventory_path, root, run_id=run_id, retry_invalid_from=retry_path,
    )


def _derive_synthetic_mixtures_validated(
    inventory_csv: Path, app_root: Path, *, run_id: str, retry_invalid_from: Path | None = None,
) -> dict:
    """Internal worker; public callers must pass through the container guard."""
    from libras_translation.model.activity_detector import SAMPLE_FPS, _sha

    if not run_id or any(character not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-" for character in run_id):
        raise ValueError("run_id contém caracteres fora do identificador permitido")
    root = Path(app_root).resolve()
    raw_root = (root / "data" / "raw").resolve()
    processed_root = (root / "data" / "processed" / "signing-activity-temporal").resolve()
    inventory_path = Path(inventory_csv).resolve()
    output_root = processed_root / run_id / "synthetic-mixtures"
    try:
        output_root.resolve().relative_to(processed_root)
    except ValueError as exc:
        raise ValueError("destino de misturas fora de processed/signing-activity-temporal") from exc
    if output_root.exists():
        raise FileExistsError(output_root)
    output_root.mkdir(parents=True)
    pairs = select_synthetic_mixture_pairs(inventory_path)
    retry_manifest_sha256 = None
    if retry_invalid_from is not None:
        retry_path = Path(retry_invalid_from).resolve()
        try:
            retry_path.relative_to(processed_root)
        except ValueError as exc:
            raise ValueError("manifesto de falhas precisa estar em processed/signing-activity-temporal") from exc
        if not retry_path.is_file():
            raise FileNotFoundError(retry_path)
        retry_ids = invalid_synthetic_mixture_ids(retry_path)
        available_ids = {pair["mixture_id"] for pair in pairs}
        unknown_ids = retry_ids - available_ids
        if unknown_ids:
            raise ValueError("manifesto contém IDs de mistura que não correspondem ao inventário congelado")
        pairs = [pair for pair in pairs if pair["mixture_id"] in retry_ids]
        if not pairs:
            raise ValueError("manifesto de origem não contém misturas INVALID para repetir")
        retry_manifest_sha256 = hashlib.sha256(retry_path.read_bytes()).hexdigest()
    import pandas as pd
    inventory = pd.read_csv(inventory_path)
    eligible = inventory[
        inventory.supervision_role.isin(["PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"])
        & inventory.file_status.eq("PRESENT") & inventory.split_status.eq("INCLUDED")
    ]
    used_hashes = {parent["parent_sha256"] for pair in pairs for parent in pair["parents"]}
    unmatched = [] if retry_invalid_from is not None else [
        {"source_dataset": row.source_dataset, "source_id": row.source_id, "parent_sha256": row.sha256,
         "partition": row.partition, "supervision_role": row.supervision_role, "split_group": row.split_group,
         "reason": "UNPAIRED_ROLE_COUNT_AFTER_BALANCED_SELECTION"}
        for row in eligible.itertuples(index=False) if row.sha256 not in used_hashes
    ]
    manifest_path = output_root / "mixture-manifest.jsonl"
    with manifest_path.open("x", encoding="utf-8", newline="\n"):
        pass
    def append_event(payload: dict) -> None:
        with manifest_path.open("a", encoding="utf-8", newline="\n") as manifest:
            manifest.write(json.dumps(payload, ensure_ascii=False, sort_keys=True) + "\n")
            manifest.flush()
            os.fsync(manifest.fileno())
    append_event({
        "event": "RUN_STARTED", "run_id": run_id, "requested_pairs": len(pairs),
        "input_inventory": str(inventory_path), "unmatched_eligible_parents": unmatched,
        "selection_mode": "RETRY_INVALID_ONLY" if retry_invalid_from is not None else "FULL_DETERMINISTIC_PAIRING",
        "retry_source_manifest": str(retry_invalid_from) if retry_invalid_from is not None else None,
        "retry_source_manifest_sha256": retry_manifest_sha256,
    })
    try:
        ffmpeg_version = subprocess.run(["ffmpeg", "-version"], check=True, capture_output=True, text=True, timeout=30).stdout.splitlines()[0]
        ffprobe_version = subprocess.run(["ffprobe", "-version"], check=True, capture_output=True, text=True, timeout=30).stdout.splitlines()[0]
    except Exception as exc:
        append_event({"event": "RUN_FAILED", "run_id": run_id, "failure_stage": "TOOL_VERSION_DISCOVERY", "error": f"{type(exc).__name__}: {exc}"})
        raise
    verified_count = 0
    invalid_count = 0
    for pair_index, pair in enumerate(pairs, 1):
        output_path = output_root / f"{pair['mixture_id']}.mp4"
        partial_path = output_root / f"{pair['mixture_id']}.partial.mp4"
        resolved_parents: list[dict] = [
            {**parent, "preflight_status": "NOT_REACHED"} for parent in pair["parents"]
        ]
        record = {"mixture_id": pair["mixture_id"], "partition": pair["partition"], "parents": resolved_parents, "status": "INVALID"}
        stage = "PARENT_PREFLIGHT"
        segment_commands = []
        try:
            for parent in resolved_parents:
                try:
                    path = resolve_inventory_video_path(parent["source_path"], root)
                    path.relative_to(raw_root)
                    parent["resolved_source_path"] = str(path)
                    sha_before = _sha(path)
                    parent["sha256_before"] = sha_before
                    if sha_before != parent["parent_sha256"]:
                        raise ValueError(f"fingerprint divergente: {parent['source_id']}")
                    parent["source_probe"] = _probe_media(path)
                    parent["preflight_status"] = "VERIFIED"
                except Exception as exc:
                    parent["preflight_status"] = "FAILED"
                    parent["preflight_error"] = f"{type(exc).__name__}: {exc}"
                    raise
            if len({parent["partition"] for parent in resolved_parents}) != 1 or resolved_parents[0]["partition"] != pair["partition"]:
                raise ValueError("pais de partições diferentes")
            with tempfile.TemporaryDirectory(prefix="libras-temporal-mix-") as temporary:
                work = Path(temporary)
                normalized = []
                stage = "NORMALIZE_PARENTS"
                for index, parent in enumerate(resolved_parents):
                    segment = work / f"segment-{index}.mp4"
                    command = [
                        "ffmpeg", "-nostdin", "-v", "error", "-i", parent["resolved_source_path"], "-an",
                        "-vf", f"fps={SAMPLE_FPS:g},scale=640:640:force_original_aspect_ratio=decrease:flags=area,pad=640:640:(ow-iw)/2:(oh-ih)/2:color=black,format=yuv420p,setsar=1",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-r", f"{SAMPLE_FPS:g}",
                        "-video_track_timescale", "90000", "-n", str(segment),
                    ]
                    segment_commands.append(command.copy())
                    subprocess.run(command, check=True, capture_output=True, timeout=1800)
                    normalized_probe = _probe_media(segment)
                    frames = normalized_probe["video_stream"].get("nb_frames")
                    if frames is None:
                        raise ValueError("ffprobe não forneceu contagem exata de frames do segmento normalizado")
                    parent["normalized_frames"] = int(frames)
                    parent["normalized_probe"] = normalized_probe
                    parent["decoded_duration_consistency_deviation_seconds"] = abs(
                        float(normalized_probe["duration_seconds"]) - int(frames) / SAMPLE_FPS
                    )
                    normalized.append(segment)
                stage = "CONCATENATE"
                concat_filter = "".join(f"[{index}:v]" for index in range(len(normalized))) + f"concat=n={len(normalized)}:v=1:a=0,format=yuv420p[outv]"
                concat_command = ["ffmpeg", "-nostdin", "-v", "error"]
                for segment in normalized:
                    concat_command.extend(["-i", str(segment)])
                concat_command.extend([
                    "-filter_complex", concat_filter, "-map", "[outv]", "-an", "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "18", "-r", f"{SAMPLE_FPS:g}",
                    "-video_track_timescale", "90000", "-n", str(partial_path),
                ])
                subprocess.run(concat_command, check=True, capture_output=True, timeout=3600)
            stage = "VALIDATE_OUTPUT"
            output_probe = _probe_media(partial_path)
            output_frames_value = output_probe["video_stream"].get("nb_frames")
            if output_frames_value is None:
                raise ValueError("ffprobe não forneceu contagem exata de frames do vídeo derivado")
            output_frames = int(output_frames_value)
            expected_frames = sum(parent["normalized_frames"] for parent in resolved_parents)
            if output_frames != expected_frames:
                raise ValueError(f"contagem de frames divergente: esperado {expected_frames}, obtido {output_frames}")
            frame_offset = resolved_parents[0]["normalized_frames"]
            resolved_parents[0].update({"source_start_seconds": 0.0, "source_end_seconds": resolved_parents[0]["source_probe"]["duration_seconds"], "output_start_seconds": 0.0, "output_end_seconds": frame_offset / SAMPLE_FPS})
            resolved_parents[1].update({"source_start_seconds": 0.0, "source_end_seconds": resolved_parents[1]["source_probe"]["duration_seconds"], "output_start_seconds": frame_offset / SAMPLE_FPS, "output_end_seconds": output_frames / SAMPLE_FPS})
            measured_duration_deviation = max(
                abs(float(output_probe["duration_seconds"]) - output_frames / SAMPLE_FPS),
                *(parent["decoded_duration_consistency_deviation_seconds"] for parent in resolved_parents),
            )
            os.link(partial_path, output_path)
            partial_path.unlink()
            record.update({
                "status": "VERIFIED", "derivative_path": str(output_path), "derivative_sha256": _sha(output_path),
                "output_probe": output_probe, "output_frames": output_frames,
                "splice_offsets_seconds": [frame_offset / SAMPLE_FPS], "splice_offset_frame": frame_offset,
                "nominal_frame_tolerance_seconds": 1.0 / SAMPLE_FPS,
                "decoded_duration_consistency_deviation_seconds": measured_duration_deviation,
                "encoding": {"codec": "libx264", "preset": "veryfast", "crf": 18, "fps": SAMPLE_FPS, "size": [640, 640], "pixel_format": "yuv420p", "audio": "removed"},
                "tool_versions": {"ffmpeg": ffmpeg_version, "ffprobe": ffprobe_version},
                "commands": {"segments": segment_commands, "concat": concat_command},
                "command_record_note": "Comandos históricos; os caminhos dos segmentos pertenciam a diretório temporário e não são reexecutáveis após a execução.",
                "encoding_parameters_without_temporary_paths": {"sample_fps": SAMPLE_FPS, "scale": "640x640 force_original_aspect_ratio=decrease", "pixel_format": "yuv420p", "sample_aspect_ratio": "1:1", "codec": "libx264", "preset": "veryfast", "crf": 18, "audio": "removed", "concat_filter": concat_filter},
                "windows_crossing_splice": "MIXED_OR_UNCERTAIN", "raw_sources_written": False,
            })
        except Exception as exc:
            record["failure_stage"] = stage
            record["error"] = f"{type(exc).__name__}: {exc}"
            if partial_path.exists():
                record["partial_artifact"] = {"path": str(partial_path), "sha256": _sha(partial_path), "size_bytes": partial_path.stat().st_size, "status": "INVALID_NOT_FOR_TRAINING"}
        raw_integrity = {}
        for parent in resolved_parents:
            if not parent.get("resolved_source_path") or not parent.get("sha256_before"):
                raw_integrity[parent["source_id"]] = "NOT_RECHECKED:PRECHECK_NOT_COMPLETED"
                continue
            try:
                current_sha = _sha(Path(parent["resolved_source_path"]))
                raw_integrity[parent["source_id"]] = "UNCHANGED" if current_sha == parent["sha256_before"] else "CHANGED"
                parent["sha256_after"] = current_sha
            except Exception as exc:
                raw_integrity[parent["source_id"]] = f"NOT_RECHECKED:{type(exc).__name__}"
        record["parents"] = resolved_parents
        record["raw_source_integrity"] = raw_integrity
        if record["status"] == "VERIFIED" and any(value != "UNCHANGED" for value in raw_integrity.values()):
            record["status"] = "INVALID"
            record["error"] = "integridade pós-processamento de um ou mais pais não confirmada"
        if record["status"] == "VERIFIED":
            verified_count += 1
        else:
            invalid_count += 1
        append_event(record)
        if pair_index % 10 == 0 or pair_index == len(pairs):
            print(f"Misturas sintéticas: {pair_index}/{len(pairs)}", flush=True)
    append_event({"event": "RUN_FINISHED", "run_id": run_id, "requested_pairs": len(pairs), "verified_count": verified_count, "invalid_count": invalid_count})
    return {"run_id": run_id, "requested_pairs": len(pairs), "verified_count": verified_count, "invalid_count": invalid_count, "manifest": str(manifest_path), "output_root": str(output_root)}


def train_temporal_classifier(
    window_csv: Path, app_root: Path, *, run_id: str,
    baseline_feature_csv: Path | None = None, baseline_artifact: Path | None = None,
) -> dict:
    """Fit one grouped temporal window candidate; select exploratory settings on validation only."""
    import joblib
    import pandas as pd
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import balanced_accuracy_score, confusion_matrix, precision_recall_fscore_support

    table = pd.read_csv(window_csv)
    required = {
        "source_dataset", "source_id", "parent_sha256", "partition", "supervision_role",
        "evidence_reliability", "split_group", "weak_video_label", "inclusion_status", "feature_json",
        "window_seconds_candidate",
    }
    if not required.issubset(table.columns):
        raise ValueError(f"Colunas ausentes na tabela temporal: {sorted(required - set(table.columns))}")
    table = table[table.inclusion_status.eq("INCLUDED") & table.feature_json.notna()].copy()
    for partition in ("train", "validation", "test"):
        if table.loc[table.partition.eq(partition), "weak_video_label"].nunique() != 2:
            raise ValueError(f"A partição {partition} requer ambas as classes sob seus rótulos declarados")
    split_sets = {part: set(table.loc[table.partition.eq(part), "split_group"]) for part in ("train", "validation", "test")}
    parent_sets = {part: set(table.loc[table.partition.eq(part), "parent_sha256"]) for part in ("train", "validation", "test")}
    if any(split_sets[a] & split_sets[b] or parent_sets[a] & parent_sets[b] for a, b in (("train", "validation"), ("train", "test"), ("validation", "test"))):
        raise ValueError("grupos ou fingerprints de pais atravessam partições")
    X = np.stack([np.asarray(json.loads(value), dtype=np.float32) for value in table.feature_json])
    y = table.weak_video_label.to_numpy()
    train_mask = table.partition.eq("train").to_numpy()
    validation_mask = table.partition.eq("validation").to_numpy()
    test_mask = table.partition.eq("test").to_numpy()
    counts_per_parent = table.groupby("source_id").source_id.transform("size").to_numpy(dtype=np.float64)
    sample_weight = 1.0 / np.maximum(counts_per_parent, 1.0)

    c_candidates = (0.01, 0.1, 1.0, 10.0)
    candidates = []
    chosen = None
    for c_value in c_candidates:
        classifier = LogisticRegression(C=c_value, class_weight="balanced", max_iter=2000, random_state=20261206)
        classifier.fit(X[train_mask], y[train_mask], sample_weight=sample_weight[train_mask])
        validation_probability = classifier.predict_proba(X[validation_mask])[:, list(classifier.classes_).index("SIGN_ACTIVITY_PRELIMINARY")]
        validation_rows = table.loc[validation_mask, ["source_id", "weak_video_label"]].copy()
        validation_rows["probability"] = validation_probability
        pooled = validation_rows.groupby("source_id", sort=True).agg(
            probability=("probability", "max"), label=("weak_video_label", "first"),
        )
        best_threshold = None
        for threshold in (0.25, 0.5, 0.75):
            predicted = np.where(pooled.probability.to_numpy() >= threshold, "SIGN_ACTIVITY_PRELIMINARY", "HMDB_WEAK_NEGATIVE_CANDIDATE")
            score = float(balanced_accuracy_score(pooled.label, predicted))
            candidates.append({"C": c_value, "video_candidate_threshold": threshold, "validation_parent_balanced_accuracy_on_weak_labels": score})
            if best_threshold is None or score > best_threshold["score"]:
                best_threshold = {"score": score, "threshold": threshold}
        if chosen is None or best_threshold["score"] > chosen["score"]:
            chosen = {"C": c_value, **best_threshold}
    assert chosen is not None
    classifier = LogisticRegression(C=chosen["C"], class_weight="balanced", max_iter=2000, random_state=20261206)
    classifier.fit(X[train_mask], y[train_mask], sample_weight=sample_weight[train_mask])
    validation_probabilities = classifier.predict_proba(X[validation_mask])
    validation_margins = np.max(validation_probabilities, axis=1) - np.partition(validation_probabilities, -2, axis=1)[:, -2]
    candidate_abstention_margin = float(np.quantile(validation_margins, 0.25))
    validation_correct = classifier.predict(X[validation_mask]) == y[validation_mask]
    abstention_curve = []
    for quantile in (0.0, 0.25, 0.5, 0.75):
        margin_cutoff = float(np.quantile(validation_margins, quantile))
        accepted = validation_margins >= margin_cutoff
        abstention_curve.append({
            "validation_margin_quantile": quantile,
            "candidate_margin_cutoff_uncalibrated": margin_cutoff,
            "coverage": float(accepted.mean()),
            "conditional_accuracy_against_inherited_weak_window_labels": float(validation_correct[accepted].mean()) if accepted.any() else None,
            "status": "EXPLORATORY_WEAK_LABEL_CONDITIONAL_NOT_CALIBRATED",
        })
    test_probabilities = classifier.predict_proba(X[test_mask])
    positive_index = list(classifier.classes_).index("SIGN_ACTIVITY_PRELIMINARY")
    test_rows = table.loc[test_mask, ["source_dataset", "source_id", "parent_sha256", "partition", "supervision_role", "evidence_reliability", "split_group", "weak_video_label"]].copy()
    test_rows["activity_probability_uncalibrated"] = test_probabilities[:, positive_index]
    test_rows["confidence_margin_uncalibrated"] = np.max(test_probabilities, axis=1) - np.partition(test_probabilities, -2, axis=1)[:, -2]
    test_rows["window_candidate_prediction"] = np.where(test_rows.activity_probability_uncalibrated >= chosen["threshold"], "SIGN_ACTIVITY_PRELIMINARY", "HMDB_WEAK_NEGATIVE_CANDIDATE")
    test_rows["abstained_at_validation_candidate_margin"] = test_rows.confidence_margin_uncalibrated < candidate_abstention_margin
    pooled_test = test_rows.groupby(["source_dataset", "source_id", "parent_sha256", "supervision_role", "evidence_reliability", "split_group"], as_index=False).agg(
        probability=("activity_probability_uncalibrated", "max"), weak_video_label=("weak_video_label", "first"),
    )
    pooled_test["candidate_prediction"] = np.where(pooled_test.probability >= chosen["threshold"], "SIGN_ACTIVITY_PRELIMINARY", "HMDB_WEAK_NEGATIVE_CANDIDATE")
    pooled_test["error_against_weak_label"] = pooled_test.candidate_prediction != pooled_test.weak_video_label
    pooled_test["error_kind"] = np.where(
        pooled_test.error_against_weak_label & pooled_test.weak_video_label.eq("HMDB_WEAK_NEGATIVE_CANDIDATE"), "WEAK_NEGATIVE_FALSE_POSITIVE_CANDIDATE",
        np.where(pooled_test.error_against_weak_label & pooled_test.weak_video_label.eq("SIGN_ACTIVITY_PRELIMINARY"), "PRELIMINARY_POSITIVE_FALSE_NEGATIVE_CANDIDATE", "NO_ERROR_AGAINST_DECLARED_LABEL"),
    )
    labels = ["HMDB_WEAK_NEGATIVE_CANDIDATE", "SIGN_ACTIVITY_PRELIMINARY"]
    matrix = confusion_matrix(pooled_test.weak_video_label, pooled_test.candidate_prediction, labels=labels).tolist()
    precision, recall, f1, support = precision_recall_fscore_support(pooled_test.weak_video_label, pooled_test.candidate_prediction, labels=labels, zero_division=0)
    per_source_reliability = {}
    for keys, group in pooled_test.groupby(["source_dataset", "supervision_role", "evidence_reliability"], dropna=False):
        key = "|".join(str(part) for part in keys)
        per_source_reliability[key] = {
            "parents": int(len(group)),
            "weak_label_false_positive_candidates": int(group.error_kind.eq("WEAK_NEGATIVE_FALSE_POSITIVE_CANDIDATE").sum()),
            "preliminary_positive_false_negative_candidates": int(group.error_kind.eq("PRELIMINARY_POSITIVE_FALSE_NEGATIVE_CANDIDATE").sum()),
            "correct_against_declared_weak_video_label": int((~group.error_against_weak_label).sum()),
            "interpretation": "Contagens condicionais aos rótulos da fonte; não são taxas contra referência humana.",
        }
    per_group = {}
    for keys, group in pooled_test.groupby(["split_group", "supervision_role", "evidence_reliability"], dropna=False):
        key = "|".join(str(part) for part in keys)
        per_group[key] = {
            "parents": int(len(group)), "weak_label_false_positive_candidates": int(group.error_kind.eq("WEAK_NEGATIVE_FALSE_POSITIVE_CANDIDATE").sum()),
            "preliminary_positive_false_negative_candidates": int(group.error_kind.eq("PRELIMINARY_POSITIVE_FALSE_NEGATIVE_CANDIDATE").sum()),
            "classes_present": sorted(group.weak_video_label.unique().tolist()),
        }
    test_accepted = ~test_rows.abstained_at_validation_candidate_margin.to_numpy()
    test_window_correct = test_rows.window_candidate_prediction.to_numpy() == test_rows.weak_video_label.to_numpy()
    abstention_test = {
        "expected_windows": int(len(test_rows)), "accepted_windows": int(test_accepted.sum()),
        "abstained_windows": int((~test_accepted).sum()),
        "coverage": float(test_accepted.mean()) if len(test_accepted) else 0.0,
        "conditional_accuracy_against_inherited_weak_window_labels": float(test_window_correct[test_accepted].mean()) if test_accepted.any() else None,
        "status": "LOCKED_TEST_DESCRIPTIVE_ONLY_UNCALIBRATED_WEAK_LABELS",
    }
    baseline_comparison = None
    baseline_comparison_table = None
    baseline_hash_before = None
    if baseline_feature_csv is not None and baseline_artifact is not None:
        from libras_translation.model.activity_detector import _sha, load_activity_model

        baseline_classifier, baseline_metadata, baseline_path = load_activity_model(Path(app_root), baseline_artifact)
        baseline_hash_before = _sha(baseline_path)
        baseline_table = pd.read_csv(baseline_feature_csv)
        baseline_test = baseline_table[
            baseline_table.partition.eq("test") & baseline_table.feature_status.eq("SUCCESS")
        ].copy()
        if baseline_test.source_id.duplicated().any():
            raise ValueError("source_id duplicado nas features do baseline feature 011")
        temporal_test = pooled_test[[
            "source_dataset", "source_id", "parent_sha256", "supervision_role", "evidence_reliability",
            "split_group", "weak_video_label", "probability", "candidate_prediction",
        ]].rename(columns={"probability": "temporal_probability_uncalibrated", "candidate_prediction": "temporal_prediction"})
        matched = temporal_test.merge(
            baseline_test[["source_dataset", "source_id", "sha256", "feature_json", "source_label", "partition"]],
            left_on=["source_dataset", "source_id", "parent_sha256"],
            right_on=["source_dataset", "source_id", "sha256"], how="inner", validate="one_to_one",
        )
        if matched.empty:
            raise ValueError("nenhum pai temporal do teste corresponde às features congeladas do baseline")
        baseline_X = np.stack([np.asarray(json.loads(value), dtype=np.float32) for value in matched.feature_json])
        baseline_prediction = baseline_classifier.predict(baseline_X)
        baseline_probabilities = baseline_classifier.predict_proba(baseline_X)
        baseline_positive_index = list(baseline_classifier.classes_).index("SIGN_ACTIVITY_PRELIMINARY")
        matched["baseline_prediction"] = baseline_prediction
        matched["baseline_probability_uncalibrated"] = baseline_probabilities[:, baseline_positive_index]
        baseline_comparison_table = matched[[
            "source_dataset", "source_id", "parent_sha256", "source_label", "partition",
            "supervision_role", "evidence_reliability", "split_group", "weak_video_label",
            "baseline_prediction", "baseline_probability_uncalibrated", "temporal_prediction",
            "temporal_probability_uncalibrated",
        ]].copy()
        baseline_comparison = {
            "baseline_model": str(baseline_path), "baseline_model_sha256_before": baseline_hash_before,
            "baseline_model_sha256_after": _sha(baseline_path),
            "baseline_model_version": baseline_metadata.get("model_version"),
            "baseline_features": str(baseline_feature_csv), "matched_test_parents": int(len(matched)),
            "temporal_test_parents_available": int(len(temporal_test)),
            "baseline_test_parents_with_features": int(len(baseline_test)),
            "baseline_balanced_accuracy_on_same_weak_labeled_parents": float(balanced_accuracy_score(matched.weak_video_label, matched.baseline_prediction)),
            "temporal_balanced_accuracy_on_same_weak_labeled_parents": float(balanced_accuracy_score(matched.weak_video_label, matched.temporal_prediction)),
            "comparison_status": "PAIRED_HELD_OUT_WEAK_LABEL_CONDITIONAL_NOT_SCIENTIFICALLY_VALIDATED",
        }
    artifact = app_root / "model" / f"signing-activity-temporal-experimental-{run_id}.joblib"
    metadata_path, model_card = artifact.with_suffix(".json"), artifact.with_suffix(".md")
    if any(path.exists() for path in (artifact, metadata_path, model_card)):
        raise FileExistsError("Um artefato temporal com este run_id já existe")
    artifact.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(classifier, artifact, compress=3)
    def sha(path: Path) -> str:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    metadata = {
        "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED", "model_version": "temporal-window-activity-v1",
        "run_id": run_id, "feature_schema_version": TEMPORAL_FEATURE_SCHEMA,
        "window_seconds_candidate": float(table.window_seconds_candidate.iloc[0]),
        "window_duration_status": "PROVISIONAL_NOT_SCIENTIFICALLY_VALIDATED",
        "class_order": list(classifier.classes_), "selected_C_validation_weak_labels": chosen["C"],
        "candidate_activity_threshold_validation_weak_parent_labels": chosen["threshold"],
        "candidate_threshold_status": "UNVALIDATED_PENDING_INDEPENDENT_SCIENTIFIC_VALIDATION",
        "candidate_search_validation_only": candidates,
        "candidate_abstention_margin_validation_weak_labels": candidate_abstention_margin,
        "abstention_curve_validation_weak_windows": abstention_curve,
        "abstention_test_windows": abstention_test,
        "feature011_baseline_comparison": baseline_comparison or "NOT_RUN",
        "training_windows": int(train_mask.sum()), "validation_windows": int(validation_mask.sum()),
        "test_windows": int(test_mask.sum()), "test_parents": int(len(pooled_test)),
        "test_parent_confusion_matrix_labels": labels, "test_parent_confusion_matrix_against_weak_video_labels": matrix,
        "test_parent_balanced_accuracy_against_weak_video_labels": float(balanced_accuracy_score(pooled_test.weak_video_label, pooled_test.candidate_prediction)),
        "test_parent_per_label": {label: {"precision": float(precision[i]), "recall": float(recall[i]), "f1": float(f1[i]), "support": int(support[i])} for i, label in enumerate(labels)},
        "held_out_test_metrics_by_source_reliability": per_source_reliability,
        "held_out_test_metrics_by_group": per_group,
        "weak_label_false_positive_candidates": int(((pooled_test.weak_video_label == labels[0]) & (pooled_test.candidate_prediction == labels[1])).sum()),
        "preliminary_positive_false_negative_candidates": int(((pooled_test.weak_video_label == labels[1]) & (pooled_test.candidate_prediction == labels[0])).sum()),
        "expert_reference_false_positive_rate": "NOT_ESTIMABLE_NO_SPECIALIST_REFERENCES",
        "expert_reference_false_negative_rate": "NOT_ESTIMABLE_NO_SPECIALIST_REFERENCES",
        "calibration_status": "NOT_CALIBRATED",
        "source_domain_confound": {
            "status": "UNRESOLVED",
            "weak_negative_source": "HMDB51",
            "preliminary_positive_sources": ["minds-libras-raw", "v-librasil-raw"],
            "interpretation": "The frozen inventory does not cross source dataset with the weak class label; held-out signer/source groups do not establish cross-domain generalization or rule out camera, resolution, scene, and acquisition shortcuts.",
        },
        "window_labels": "INHERITED_WEAK_VIDEO_LABEL_NOT_WINDOW_GOLD_TRUTH",
        "feature_table": str(window_csv), "feature_table_sha256": sha(window_csv),
        "model_sha256": sha(artifact), "random_seed": 20261206,
        "readiness_score": "NOT_IMPLEMENTED_NOT_VALIDATED",
        "claim_limit": "Experimental activity candidates do not identify Libras, validate text targets, or determine gloss-free readiness.",
    }
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    model_card.write_text(
        f"# {artifact.stem}\n\nStatus: `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`.\n\n"
        "Window-level labels inherit weak video labels and are not frame-level ground truth. HMDB classes are weak negative candidates, not verified absence of signing. The frozen inventory confounds source dataset with weak class: HMDB51 supplies the negative candidates, while V-LIBRASIL and MINDS-Libras supply preliminary positives. Held-out groups within these sources do not establish cross-domain generalization or rule out camera, resolution, scene, and acquisition shortcuts. The validation-selected activity operating point is unvalidated. Expert-reference false-positive and false-negative rates are not estimable without specialist-reviewed examples. The model detects candidate activity only: it does not identify Libras, judge linguistic content, validate translation targets, or decide gloss-free readiness.\n\n"
        f"Weights: `{artifact.name}`\nMetadata: `{metadata_path.name}`\n",
        encoding="utf-8",
    )
    predictions_path = app_root / "data" / "processed" / "signing-activity-temporal" / run_id / "test-parent-predictions.csv"
    predictions_path.parent.mkdir(parents=True, exist_ok=True)
    window_predictions_path = predictions_path.with_name("test-window-predictions.csv")
    if predictions_path.exists() or window_predictions_path.exists():
        raise FileExistsError(predictions_path)
    pooled_test.to_csv(predictions_path, index=False)
    test_rows.to_csv(window_predictions_path, index=False)
    baseline_comparison_path = None
    if baseline_comparison_table is not None:
        baseline_comparison_path = predictions_path.with_name("feature011-baseline-comparison.csv")
        if baseline_comparison_path.exists():
            raise FileExistsError(baseline_comparison_path)
        baseline_comparison_table.to_csv(baseline_comparison_path, index=False)
    return {"model": artifact, "metadata": metadata_path, "model_card": model_card, "predictions": predictions_path, "window_predictions": window_predictions_path, "baseline_comparison": baseline_comparison_path, "summary": metadata}


def load_temporal_model(app_root: Path, artifact_path: Path | None = None) -> tuple[object, dict, Path]:
    import joblib

    if artifact_path is None:
        candidates = sorted((app_root / "model").glob("signing-activity-temporal-experimental-*.joblib"), reverse=True)
        if not candidates:
            raise FileNotFoundError("Modelo temporal experimental não encontrado em app/model/")
        artifact_path = candidates[0]
    metadata_path = artifact_path.with_suffix(".json")
    if not artifact_path.is_file() or not metadata_path.is_file():
        raise FileNotFoundError("Pesos ou metadados do modelo temporal estão ausentes")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata.get("status") != "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED" or metadata.get("model_version") != TEMPORAL_MODEL_VERSION:
        raise ValueError("Contrato do modelo temporal incompatível")
    return joblib.load(artifact_path), metadata, artifact_path


def assess_temporal_paths(video_paths: list[Path], app_root: Path, artifact_path: Path) -> list[dict]:
    """Run optional temporal inference without changing readiness decisions."""
    from libras_translation.model.activity_detector import ActivityFeatureExtractor, _sha

    try:
        classifier, metadata, artifact = load_temporal_model(app_root, artifact_path)
        model_sha = _sha(artifact)
        load_error = None
    except Exception as exc:
        classifier = metadata = artifact = model_sha = None
        load_error = f"{type(exc).__name__}: {exc}"
    results = []
    if classifier is None:
        for path in video_paths:
            source = Path(path).expanduser().resolve()
            source_sha = _sha(source) if source.is_file() else ""
            results.append(temporal_assessment_record(
                input_path=source, input_sha256=source_sha, duration_seconds=None,
                artifact_id=str(artifact_path), artifact_sha256=None,
                model_status="UNAVAILABLE", feature_schema=TEMPORAL_FEATURE_SCHEMA, intervals=[],
            ) | {"error": load_error})
        return results
    with ActivityFeatureExtractor(Path(app_root)) as extractor:
        for path in video_paths:
            source = Path(path).expanduser().resolve()
            try:
                sequence, _, diagnostics = extractor.extract_temporal(source)
                duration = float(diagnostics["duration_seconds"])
                windows = build_temporal_windows(sequence, video_duration_seconds=duration,
                    window_seconds=float(metadata["window_seconds_candidate"]))
                intervals = predict_temporal_windows(
                    windows, classifier, positive_class="SIGN_ACTIVITY_PRELIMINARY",
                    candidate_threshold=float(metadata["candidate_activity_threshold_validation_weak_parent_labels"]),
                    abstention_margin=float(metadata.get("candidate_abstention_margin_validation_weak_labels", 0.0)),
                )
                results.append(temporal_assessment_record(
                    input_path=source, input_sha256=diagnostics["input_sha256"], duration_seconds=duration,
                    artifact_id=artifact.name, artifact_sha256=model_sha,
                    model_status=metadata["status"], feature_schema=metadata["feature_schema_version"],
                    intervals=intervals,
                ))
            except Exception as exc:
                results.append(temporal_assessment_record(
                    input_path=source, input_sha256=_sha(source) if source.is_file() else "",
                    duration_seconds=None, artifact_id=artifact.name, artifact_sha256=model_sha,
                    model_status=metadata["status"], feature_schema=metadata["feature_schema_version"],
                    intervals=[],
                ) | {"error": f"{type(exc).__name__}: {exc}"})
    return results
