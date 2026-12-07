"""Deterministic, read-only readiness preflight for one selected video."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from .config import Settings
from .video_metadata import probe_video

METHOD_ID = "video-metadata-preflight-v1"
SCHEMA_VERSION = "1.1"
Probe = Callable[..., dict[str, Any]]
VisualInspector = Callable[..., dict[str, Any]]


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _field_status(value: Any, status: str | None) -> str:
    normalized = (status or "").lower()
    if normalized == "available":
        return "AVAILABLE"
    if normalized in {"missing", "unavailable", "none"}:
        return "MISSING"
    if normalized == "invalid":
        return "INVALID"
    if normalized == "error":
        return "ERROR"
    if value is None:
        return "MISSING"
    return "NOT_SUPPORTED"


def _evidence_field(raw: Any, value: Any, unit: str | None, status: str | None) -> dict[str, Any]:
    field_state = _field_status(value, status)
    return {
        "raw_value": raw,
        "value": value if field_state == "AVAILABLE" else None,
        "unit": unit,
        "status": field_state,
        "source": "FFPROBE" if field_state != "MISSING" else "NOT_OBSERVED",
    }


def _dimension(state: str, label: str, note: str) -> dict[str, str]:
    return {"state": state, "label_pt": label, "interpretation_limit": note}


def _build_report(
    video_path: Path,
    *,
    file_size: int,
    digest: str,
    probe_result: dict[str, Any],
    assessment_id: str,
    probe_executable: str,
    visual_observations: dict[str, Any] | None = None,
) -> dict[str, Any]:
    field_status = probe_result.get("field_status") or {}
    raw = probe_result.get("raw") or {}
    actual_fps_source = probe_result.get("actual_fps_source")
    actual_frame_count_source = probe_result.get("actual_frame_count_source")
    width = probe_result.get("actual_width")
    height = probe_result.get("actual_height")
    fps_raw = raw.get("avg_frame_rate") if actual_fps_source == "avg_frame_rate" else raw.get("r_frame_rate")
    frame_raw = raw.get("nb_frames") if actual_frame_count_source == "nb_frames" else raw.get("nb_read_frames")

    technical_fields = {
        "actual_width": _evidence_field(raw.get("width", width), width, "pixels", field_status.get("width")),
        "actual_height": _evidence_field(raw.get("height", height), height, "pixels", field_status.get("height")),
        "actual_fps": _evidence_field(fps_raw, probe_result.get("actual_fps"), "frames/second", field_status.get("fps")),
        "actual_frame_count": _evidence_field(frame_raw, probe_result.get("actual_frame_count"), "frames", field_status.get("frame_count")),
        "actual_duration_seconds": _evidence_field(raw.get("duration"), probe_result.get("actual_duration_seconds"), "seconds", field_status.get("duration")),
        "codec": _evidence_field(raw.get("codec_name", probe_result.get("codec")), probe_result.get("codec"), None, field_status.get("codec")),
        "format_name": _evidence_field(raw.get("format_name", probe_result.get("format_name")), probe_result.get("format_name"), None, "available" if probe_result.get("format_name") else "missing"),
    }
    available = sum(field["status"] == "AVAILABLE" for field in technical_fields.values())
    if available == len(technical_fields):
        technical_state, technical_label = "EVIDENCE AVAILABLE", "evidência técnica disponível"
    elif available:
        technical_state, technical_label = "PARTIAL", "evidência técnica parcial"
    else:
        technical_state, technical_label = "INSUFFICIENT EVIDENCE", "evidências técnicas insuficientes"

    probe_status = probe_result.get("status")
    video_stream_count = probe_result.get("video_stream_count", 0)
    probe_error = None
    if probe_status == "error":
        inspection_status = "ERROR"
        error_code = "VIDEO_STREAM_MISSING" if video_stream_count == 0 and probe_result.get("exit_code") == 0 else "PROBE_FAILED"
        message = "O arquivo não contém uma trilha de vídeo reconhecida." if error_code == "VIDEO_STREAM_MISSING" else "Não foi possível concluir a inspeção técnica do vídeo."
        probe_error = {"code": error_code, "message_pt": message}
    elif probe_status == "partial" or probe_result.get("error"):
        inspection_status = "PARTIAL"
        probe_error = {"code": "PROBE_PARTIAL", "message_pt": "A inspeção foi parcial; alguns metadados podem estar indisponíveis."}
    elif video_stream_count == 0:
        inspection_status = "ERROR"
        probe_error = {"code": "VIDEO_STREAM_MISSING", "message_pt": "O arquivo não contém uma trilha de vídeo reconhecida."}
    else:
        inspection_status = "SUCCESS"

    not_evaluated = _dimension("NOT EVALUATED", "não avaliada", "Esta feature não inspeciona conteúdo visual/perceptual.")
    insufficient = _dimension("INSUFFICIENT EVIDENCE", "evidências insuficientes", "A inspeção técnica não fornece referência linguística ou de tarefa.")
    return {
        "schema_version": SCHEMA_VERSION,
        "assessment_id": assessment_id,
        "method_id": METHOD_ID,
        "source": {"path": str(video_path), "sha256": digest, "size_bytes": file_size},
        "inspection": {
            "status": inspection_status,
            "started_at": datetime.now(timezone.utc).isoformat(),
            "probe": {
                "executable": Path(probe_executable).name,
                "exit_code": probe_result.get("exit_code"),
                "video_stream_count": probe_result.get("video_stream_count"),
                "multiple_video_streams": bool(probe_result.get("multiple_video_streams", False)),
                "stream_index": probe_result.get("stream_index"),
                "error": probe_error,
            },
        },
        "technical_fields": technical_fields,
        "dimension_status": {
            "technical_metadata": _dimension(technical_state, technical_label, "Disponibilidade descritiva não equivale a threshold de readiness."),
            "perceptual_quality": _dimension("NOT EVALUATED", "não avaliada", "Observações candidatas não foram validadas como qualidade perceptual."),
            "framing": not_evaluated,
            "regional_visibility": not_evaluated,
            "occlusion": not_evaluated,
            "visual_continuity": not_evaluated,
            "temporal_suitability": insufficient,
            "sign_activity": not_evaluated,
            "language_identity": insufficient,
            "domain_status": insufficient,
            "text_target": insufficient,
            "gloss_free_task_suitability": insufficient,
            "leakage": insufficient,
            "model_compatibility": not_evaluated,
        },
        "visual_observations": visual_observations,
        "interpretation_limits": [
            "Metadados técnicos não medem iluminação, enquadramento, oclusão, visibilidade ou continuidade visual.",
            "Observações candidatas de blur e luminância, quando solicitadas, não equivalem a qualidade perceptual validada.",
            "Atividade de sinalização e identidade de Libras não foram avaliadas.",
            "Presença de Libras não demonstra sequência contínua nem adequação para tradução gloss-free.",
            "Nenhum alvo textual, protocolo de leakage ou perfil de modelo foi verificado nesta inspeção.",
            "Não foi calculado score nem emitida decisão global de readiness.",
        ],
    }


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def _write_json_atomic_no_overwrite(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as output:
            json.dump(payload, output, ensure_ascii=False, indent=2, sort_keys=True)
            output.write("\n")
            output.flush()
            os.fsync(output.fileno())
        os.link(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def inspect_video(
    video_path: Path,
    output_root: Path,
    *,
    ffprobe_executable: str = "ffprobe",
    probe_timeout_seconds: float = 60.0,
    assessment_id: str | None = None,
    probe: Probe = probe_video,
    visual_candidates: bool = False,
    sample_fps: float = 1.0,
    ffmpeg_executable: str = "ffmpeg",
    visual_inspector: VisualInspector | None = None,
) -> dict[str, Any]:
    """Inspect one explicit video and write an atomic derived JSON report."""
    source = Path(video_path).expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError("O caminho informado não é um arquivo de vídeo legível.")
    if not os.access(source, os.R_OK):
        raise PermissionError("Não há permissão de leitura para o arquivo informado.")

    destination_root = Path(output_root).expanduser().resolve()
    raw_root = Settings().raw_data_dir.resolve()
    if _is_within(destination_root, raw_root):
        raise ValueError("O relatório derivado não pode ser salvo em data/raw/.")
    if destination_root == source:
        raise ValueError("O diretório de saída não pode ser o arquivo de entrada.")

    run_id = assessment_id or uuid.uuid4().hex
    if not run_id or any(char not in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_" for char in run_id):
        raise ValueError("O identificador da avaliação contém caracteres inválidos.")
    report_path = destination_root / run_id / "video_readiness.json"
    if report_path.exists():
        raise FileExistsError("O relatório já existe e não será sobrescrito.")

    before_stat = source.stat()
    digest = _sha256_file(source)
    probe_result = probe(source, ffprobe_executable=ffprobe_executable, timeout_seconds=probe_timeout_seconds)
    visual_result = None
    if visual_candidates:
        if visual_inspector is None:
            from .video_visual_quality import inspect_visual_video
            visual_inspector = inspect_visual_video
        visual_result = visual_inspector(
            source,
            ffmpeg_executable=ffmpeg_executable,
            sample_fps=sample_fps,
        )
    after_stat = source.stat()
    if before_stat.st_size != after_stat.st_size or before_stat.st_mtime_ns != after_stat.st_mtime_ns or digest != _sha256_file(source):
        raise RuntimeError("O arquivo de entrada mudou durante a inspeção; o relatório não foi gravado.")
    report = _build_report(
        source,
        file_size=before_stat.st_size,
        digest=digest,
        probe_result=probe_result,
        assessment_id=run_id,
        probe_executable=ffprobe_executable,
        visual_observations=visual_result,
    )
    _write_json_atomic_no_overwrite(report_path, report)
    report["report_path"] = str(report_path)
    return report
