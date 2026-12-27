from __future__ import annotations

import math
import re
import subprocess
from pathlib import Path
from typing import Any, Callable, TypedDict


_FRAME_HEADER = re.compile(
    r"^frame:\s*(?P<index>\d+)\s+pts:\s*(?P<pts>\S+)\s+pts_time:\s*(?P<time>\S+)\s*$"
)
_LUMA_KEYS = {
    "lavfi.signalstats.YMIN": "ymin",
    "lavfi.signalstats.YLOW": "ylow",
    "lavfi.signalstats.YAVG": "yavg",
    "lavfi.signalstats.YHIGH": "yhigh",
    "lavfi.signalstats.YMAX": "ymax",
}
class FrameObservation(TypedDict):
    frame_index: int
    timestamp_seconds: float | None
    timestamp_status: str
    blur_candidate: dict[str, Any]
    luma: dict[str, Any]


_INTERPRETATION_LIMITS = [
    "Blur e luminância são observações candidatas; não foram validadas como qualidade perceptual ou readiness para Libras.",
    "A amostragem registrada pode omitir eventos breves e não mede continuidade de sinalização.",
    "Enquadramento, visibilidade regional, oclusão, atividade de sinalização, identidade Libras, domínio e adequação gloss-free não foram avaliados.",
]


def _finite_number(value: str | None) -> float | None:
    if value is None:
        return None
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if math.isfinite(parsed) else None


def parse_visual_metadata(metadata_text: str) -> list[FrameObservation]:
    """Parse metadata=mode=print output without converting missing values to zero."""
    frames: list[FrameObservation] = []
    current: dict[str, Any] | None = None

    def finish_frame(frame: dict[str, Any]) -> FrameObservation:
        values = frame.pop("_values", {})
        blur = _finite_number(values.get("lavfi.blur"))
        luma = {field: _finite_number(values.get(key)) for key, field in _LUMA_KEYS.items()}
        luma_count = sum(value is not None for value in luma.values())
        luma_fields_present = sum(key in values for key in _LUMA_KEYS)
        if luma_count == len(_LUMA_KEYS):
            luma_status = "OBSERVED_CANDIDATE"
        elif luma_count:
            luma_status = "PARTIAL"
        elif luma_fields_present:
            luma_status = "INVALID"
        else:
            luma_status = "UNAVAILABLE"
        timestamp_raw = frame.pop("_timestamp_raw", None)
        timestamp = _finite_number(timestamp_raw)
        frame["timestamp_seconds"] = timestamp
        if timestamp is not None:
            frame["timestamp_status"] = "AVAILABLE"
        elif timestamp_raw in {None, "", "N/A", "NOPTS"}:
            frame["timestamp_status"] = "INSUFFICIENT_EVIDENCE"
        else:
            frame["timestamp_status"] = "INVALID"
        blur_status = (
            "OBSERVED_CANDIDATE"
            if blur is not None
            else "INVALID"
            if "lavfi.blur" in values
            else "UNAVAILABLE"
        )
        blur_status = (
            "OBSERVED_CANDIDATE"
            if blur is not None
            else "INVALID"
            if "lavfi.blur" in values
            else "UNAVAILABLE"
        )
        frame["blur_candidate"] = {
            "value": blur,
            "status": blur_status,
            "method": "FFmpeg blurdetect (lavfi.blur)",
        }
        frame["luma"] = {
            **luma,
            "unit": "Y code value [0,255]",
            "status": luma_status,
            "method": "FFmpeg signalstats",
        }
        return frame

    for raw_line in metadata_text.splitlines():
        line = raw_line.strip()
        header = _FRAME_HEADER.match(line)
        if header:
            if current is not None:
                frames.append(finish_frame(current))
            current = {
                "frame_index": int(header.group("index")),
                "_timestamp_raw": header.group("time"),
                "_values": {},
            }
            continue
        if current is None or "=" not in line:
            continue
        key, value = line.split("=", 1)
        if key == "lavfi.blur" or key in _LUMA_KEYS:
            current["_values"][key] = value.strip()

    if current is not None:
        frames.append(finish_frame(current))
    return frames


def _error_result(code: str, message_pt: str, *, version: str | None = None) -> dict[str, Any]:
    return {
        "status": "ERROR",
        "scientific_validation": "NOT_VALIDATED_FOR_LIBRAS_READINESS",
        "tool": {"executable": "ffmpeg", "version": version},
        "method": {
            "id": "ffmpeg-frame-visual-candidates-v1",
            "filter_chain": ["fps", "blurdetect", "signalstats", "metadata"],
        },
        "sampling": {"fps": None, "basis": "ffmpeg_fps_filter"},
        "frames": [],
        "error": {"code": code, "message_pt": message_pt},
        "interpretation_limits": list(_INTERPRETATION_LIMITS),
    }


def inspect_visual_video(
    video_path: Path,
    *,
    ffmpeg_executable: str = "ffmpeg",
    sample_fps: float = 1.0,
    timeout_seconds: float = 60.0,
    runner: Callable[..., Any] = subprocess.run,
) -> dict[str, Any]:
    """Collect raw candidate blur/luma observations from one explicit video."""
    sample_rate = float(sample_fps)
    if not math.isfinite(sample_rate) or sample_rate <= 0:
        raise ValueError("A taxa de amostragem visual deve ser um número positivo e finito.")
    if not math.isfinite(timeout_seconds) or timeout_seconds <= 0:
        raise ValueError("O timeout do FFmpeg deve ser um número positivo e finito.")

    try:
        version_result = runner(
            [ffmpeg_executable, "-version"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_seconds,
            shell=False,
            check=False,
        )
    except FileNotFoundError:
        return _error_result("FFMPEG_UNAVAILABLE", "O executável FFmpeg não está disponível.")
    except subprocess.TimeoutExpired:
        return _error_result("FFMPEG_VERSION_TIMEOUT", "A consulta da versão do FFmpeg excedeu o tempo limite.")

    version_text = (version_result.stdout or version_result.stderr or "").splitlines()
    version = version_text[0].strip() if version_text else None
    if version_result.returncode != 0 or not version:
        return _error_result("FFMPEG_VERSION_UNAVAILABLE", "Não foi possível confirmar a versão do FFmpeg.", version=version)

    filter_chain = f"fps=fps={sample_rate:g},blurdetect,signalstats,metadata=mode=print:file=-"
    command = [
        ffmpeg_executable,
        "-hide_banner",
        "-nostdin",
        "-loglevel",
        "error",
        "-i",
        str(video_path),
        "-map",
        "0:v:0",
        "-vf",
        filter_chain,
        "-an",
        "-sn",
        "-dn",
        "-f",
        "null",
        "-",
    ]
    try:
        process = runner(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_seconds,
            shell=False,
            check=False,
        )
    except FileNotFoundError:
        return _error_result("FFMPEG_UNAVAILABLE", "O executável FFmpeg não está disponível.", version=version)
    except subprocess.TimeoutExpired:
        return _error_result("FFMPEG_TIMEOUT", "A leitura das observações visuais excedeu o tempo limite.", version=version)
    except OSError:
        return _error_result("FFMPEG_EXECUTION_FAILED", "Não foi possível executar o FFmpeg.", version=version)

    if process.returncode != 0:
        return _error_result("FFMPEG_FILTER_FAILED", "O FFmpeg não concluiu os filtros de observação visual.", version=version)

    frames = parse_visual_metadata(process.stdout or "")
    if not frames:
        return {
            **_error_result(
                "VISUAL_METADATA_UNAVAILABLE",
                "O FFmpeg não retornou metadados visuais por frame.",
                version=version,
            ),
            "status": "INSUFFICIENT_EVIDENCE",
            "sampling": {"fps": sample_rate, "basis": "ffmpeg_fps_filter"},
        }

    complete = all(
        frame["timestamp_seconds"] is not None
        and frame["blur_candidate"]["value"] is not None
        and frame["luma"]["status"] == "OBSERVED_CANDIDATE"
        for frame in frames
    )
    return {
        "status": "COMPLETE" if complete else "PARTIAL",
        "scientific_validation": "NOT_VALIDATED_FOR_LIBRAS_READINESS",
        "tool": {"executable": Path(ffmpeg_executable).name, "version": version},
        "method": {
            "id": "ffmpeg-frame-visual-candidates-v1",
            "filter_chain": ["fps", "blurdetect", "signalstats", "metadata"],
            "blur_metric": "lavfi.blur",
            "luma_metrics": ["YMIN", "YLOW", "YAVG", "YHIGH", "YMAX"],
        },
        "sampling": {
            "fps": sample_rate,
            "basis": "ffmpeg_fps_filter",
            "temporal_interpretation": "sampling configuration only; not a validated resolution for signing content",
        },
        "frames": frames,
        "error": None,
        "interpretation_limits": list(_INTERPRETATION_LIMITS),
    }
