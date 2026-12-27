# Contract: Per-Video Readiness JSON

## Purpose

Machine-readable output for the deterministic single-video preflight. This contract records observations and uncertainty. It does not assign global dataset readiness. Schema version 1.1 adds the optional feature 007 visual observation section.

## Top-level schema (version 1)

```json
{
  "schema_version": "1.1",
  "assessment_id": "<stable-id>",
  "method_id": "video-metadata-preflight-v1",
  "source": {
    "path": "<resolved-local-path>",
    "sha256": "<64-hex-digest>",
    "size_bytes": 0
  },
  "inspection": {
    "status": "SUCCESS | PARTIAL | ERROR",
    "started_at": "<ISO-8601 timestamp>",
    "probe": {
      "executable": "ffprobe",
      "exit_code": 0,
      "video_stream_count": 1,
      "multiple_video_streams": false,
      "stream_index": 0,
      "error": null
    }
  },
  "technical_fields": {
    "actual_width": {"raw_value": 1920, "value": 1920, "unit": "pixels", "status": "AVAILABLE", "source": "FFPROBE"},
    "actual_height": {"raw_value": 1080, "value": 1080, "unit": "pixels", "status": "AVAILABLE", "source": "FFPROBE"},
    "actual_fps": {"raw_value": "30000/1001", "value": 29.97002997, "unit": "frames/second", "status": "AVAILABLE", "source": "FFPROBE"},
    "actual_duration_seconds": {"raw_value": "12.5", "value": 12.5, "unit": "seconds", "status": "AVAILABLE", "source": "FFPROBE"},
    "actual_frame_count": {"raw_value": "375", "value": 375, "unit": "frames", "status": "AVAILABLE", "source": "FFPROBE"},
    "codec": {"raw_value": "h264", "value": "h264", "unit": null, "status": "AVAILABLE", "source": "FFPROBE"},
    "format_name": {"raw_value": "mov,mp4,m4a,3gp,3g2,mj2", "value": "mov,mp4,m4a,3gp,3g2,mj2", "unit": null, "status": "AVAILABLE", "source": "FFPROBE"}
  },
  "visual_observations": null,
  "dimension_status": {
    "technical_metadata": {"state": "EVIDENCE AVAILABLE | PARTIAL | INSUFFICIENT EVIDENCE", "label_pt": "evidência disponível | parcial | evidências insuficientes"},
    "perceptual_quality": {"state": "NOT EVALUATED", "label_pt": "não avaliada"},
    "framing": {"state": "NOT EVALUATED", "label_pt": "não avaliada"},
    "regional_visibility": {"state": "NOT EVALUATED", "label_pt": "não avaliada"},
    "occlusion": {"state": "NOT EVALUATED", "label_pt": "não avaliada"},
    "visual_continuity": {"state": "NOT EVALUATED", "label_pt": "não avaliada"},
    "temporal_suitability": {"state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes"},
    "sign_activity": {"state": "NOT EVALUATED", "label_pt": "não avaliada"},
    "language_identity": {"state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes"},
    "domain_status": {"state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes"},
    "text_target": {"state": "INSUFFICIENT EVIDENCE | NOT APPLICABLE", "label_pt": "evidências insuficientes | não aplicável"},
    "gloss_free_task_suitability": {"state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes"},
    "leakage": {"state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes"},
    "model_compatibility": {"state": "NOT EVALUATED", "label_pt": "não avaliada"}
  },
  "interpretation_limits": []
}
```

Angle-bracket strings above are schema metavariables, not unresolved values in generated artifacts. They MUST be substituted in output. The example values illustrate shape only and MUST NOT be used as defaults or thresholds.

## Localização

Códigos canônicos de state permanecem estáveis em inglês para interoperabilidade de máquina. label_pt, texto de terminal, ajuda e erros apresentados à pessoa usuária MUST estar em português.

## Estados de campo

- `AVAILABLE`: an actual value was observed.
- `MISSING`: probe did not provide the field.
- `INVALID`: probe supplied an unparseable or invalid field.
- `ERROR`: inspection failed for the field or video.
- `NOT_SUPPORTED`: the probe/format cannot provide that value.

## Constraints

- The output MUST retain raw and normalized values for supported technical fields.
- Null values MUST be accompanied by a non-available status.
- `inspection.status=SUCCESS` means the technical probe completed, not that the video is ready for training.
- `dimension_status.sign_activity` and `language_identity` MUST NOT be assigned a positive linguistic label by this deterministic command.
- Version 1.1 optionally adds `visual_observations` with candidate blur/luma measurements. These do not update dimension states or provide regional/perceptual assessment.
- No global GO, readiness score, weight or threshold is in schema version 1.1.
- Error details MUST be sanitized and MUST NOT contain credentials or full command environment.
- The report file MUST be created atomically in a derived location, never by overwriting the input. If the requested output path already exists, the command MUST fail without replacing it.
- Each primary or fallback `ffprobe` subprocess MUST have a bounded 60-second timeout. A timeout is an inspection error or partial result as appropriate and MUST NOT be interpreted as a content/readiness decision.
- The selected input's size, modification time, and SHA-256 MUST be checked across the probe. If the file changes during inspection, no report is written.
- The derived report MUST NOT be written beneath `app/data/raw/`.
- The report MUST preserve the probe's video stream count, multiple-stream indicator, and selected stream index when available; these are technical observations and MUST NOT determine sign-language identity or task suitability.



