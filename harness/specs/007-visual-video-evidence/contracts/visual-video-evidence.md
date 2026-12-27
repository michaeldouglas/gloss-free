# Contract: Visual Video Evidence

## CLI

Extend the explicit single-video command; do not add recursive or dataset-wide modes:

```text
libras video inspect --input CAMINHO_VIDEO --visual-candidates [--sample-fps 1.0] [--output DIRETORIO_DERIVADO]
```

`--visual-candidates` requests the versioned candidate observations. `--sample-fps` is a deterministic processing rate; 1.0 is the engineering default, not a readiness cutoff or validated temporal resolution.

## JSON contract

The report extends feature 006's versioned `video_readiness.json` without removing existing fields. The additive contract version is `1.1`. `visual_observations` is `null` unless requested; when enabled it contains:

- method id/version, FFmpeg version, active filter chain, configured sample rate and declared luma range;
- one record per emitted sampled frame with sample index, presentation timestamp, candidate blur value, luma `YMIN`, `YLOW`, `YAVG`, `YHIGH`, `YMAX`, and per-metric status;
- explicit interpretation limits.

The values are measurement outputs only. No summary `quality_score`, readiness threshold, hand/face/body visibility state, sign-language identity, task-fit result, or `GO` decision may be emitted.

## Status behavior

- Filter/tool missing or execution failure: visual section status `ERROR`; the technical preflight may still be present. No raw stderr or command environment is persisted.
- Filter returns no metadata for a frame: value 
ull`, status `INSUFFICIENT_EVIDENCE`.
- Decode or process failure: top-level visual section status `ERROR`/`PARTIAL` as defined by feature 006, no success-shaped empty metric result.
- Framing/occlusion/region visibility/continuity and language/task dimensions: remain `NOT_EVALUATED`/`INSUFFICIENT_EVIDENCE`.
- Output errors: non-zero exit and no partial report presented as complete.

## Example shape (illustrative, not observed data)

```json
{
  "schema_version": "1.1",
  "visual_observations": {
    "status": "CANDIDATE_MEASUREMENTS",
    "scientific_validation": "NOT_VALIDATED_FOR_LIBRAS_READINESS",
    "sampling": { "fps": 1.0, "basis": "ffmpeg_fps_filter" },
    "frames": [
      {
        "frame_index": 0,
        "timestamp_seconds": 0.0,
        "blur_candidate": { "value": null, "status": "UNAVAILABLE" },
        "luma": { "ymin": null, "ylow": null, "yavg": null, "yhigh": null, "ymax": null, "status": "UNAVAILABLE" }
      }
    ]
  },
  "dimension_status": {
    "perceptual_quality": { "state": "NOT EVALUATED", "label_pt": "não avaliada" },
    "framing": { "state": "NOT EVALUATED", "label_pt": "não avaliada" },
    "regional_visibility": { "state": "NOT EVALUATED", "label_pt": "não avaliada" },
    "occlusion": { "state": "NOT EVALUATED", "label_pt": "não avaliada" },
    "visual_continuity": { "state": "NOT EVALUATED", "label_pt": "não avaliada" },
    "temporal_suitability": { "state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes" },
    "sign_activity": { "state": "NOT EVALUATED", "label_pt": "não avaliada" },
    "language_identity": { "state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes" },
    "gloss_free_task_suitability": { "state": "INSUFFICIENT EVIDENCE", "label_pt": "evidências insuficientes" }
  }
}
```
