# Data Model: Visual Video Evidence

## VisualInspection

One assessment of a single explicitly selected video.

- `schema_version`: required versioned string.
- `assessment_id`: stable identifier for the generated assessment.
- `source`: resolved file provenance, size, modification time and SHA-256; source must remain unchanged.
- `method`: method identifier/version, FFmpeg executable/version, filter chain and configuration.
- `sampling`: deterministic `fps` value, timestamp basis, duplicate/drop behavior note and sampled frame count.
- `visual_observations`: optional result object containing status, scientific validation label, tool/method provenance, sampling configuration, `frames` list of `FrameObservation` records, error code when applicable, and interpretation limits. Null when not requested.
- `dimensions`: current candidate statuses and explicit non-evaluated states; no global decision field.
- `interpretation_limits`: required list stating no validated threshold, score, visibility, content or task decision exists.

## FrameObservation

A measurement record for one sampled frame. Frames are nested under their source video and are not independent statistical units.

- `frame_index`: non-negative sampled output index when present.
- `timestamp_seconds`: finite presentation time in seconds or null with an explicit missing-timestamp status.
- `blur_candidate`: raw numeric `lavfi.blur` observation or null; never a class label.
- `luma`: raw FFmpeg `signalstats` fields `YMIN`, `YLOW`, `YAVG`, `YHIGH`, `YMAX`; absent values remain null.
- Timestamp, blur, and luma each carry an explicit field status. Present but malformed values are `INVALID`; missing values remain null. Partial luma availability is `PARTIAL`.
- `method_ref`: filter name/version/parameters and luma scale/range for the record.

## Dimension states

- Technical per-frame blur/luma: `OBSERVED_CANDIDATE`, which explicitly means measured but not scientifically validated for readiness.
- `perceptual_quality`, `framing`, `regional_visibility`, `occlusion`, `visual_continuity`: `NOT EVALUATED` / `INSUFFICIENT EVIDENCE`; candidate values remain separately visible as observations.
- Signing activity, language identity, domain, text target, gloss-free suitability, leakage and model compatibility: inherit feature 006's `NOT EVALUATED` / `INSUFFICIENT EVIDENCE` semantics.
- Score and decision: absent from the schema.

## Invariants

1. A report describes one video and a recorded sampling policy.
2. Metric values never imply validated perceptual quality or readiness.
3. No unsupported value is replaced by a default, zero or pass status.
4. Source video is read-only; scratch/output paths cannot resolve to `data/raw` or the source.
5. Any visual failure remains visible in `visual_observations.status` and field-level status; it does not manufacture a readiness decision.
