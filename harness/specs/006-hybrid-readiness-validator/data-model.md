# Data Model — Per-Video Readiness Preflight

## `VideoInspection`

One inspection of one explicitly selected input file.

| Field | Type | Meaning |
|---|---|---|
| `schema_version` | string | Version of the output contract. |
| `assessment_id` | string | Stable identifier for this output. |
| `method_id` | string | Name/version of deterministic preflight. |
| `source.path` | string | Resolved local input path needed to locate the inspected file. |
| `source.sha256` | string | SHA-256 of the selected file, computed read-only. |
| `source.size_bytes` | integer/null | File size observed before inspection. |
| `inspection.status` | enum | `SUCCESS`, `PARTIAL`, or `ERROR` for technical inspection only. |
| `inspection.started_at` | timestamp | Execution provenance; excluded from equality comparisons of deterministic content. |
| `probe.executable` | string | Executable name/configuration used. |
| `probe.exit_code` | integer/null | External probe status. |
| `probe.video_stream_count` | integer/null | Number of detected video streams, when available. |
| `probe.multiple_video_streams` | boolean | Whether more than one video stream was detected. |
| `probe.stream_index` | integer/null | Index of the selected first video stream, when available. |
| `probe.error` | object/null | Error code and sanitized message, without secrets. |
| `technical_fields` | map | Raw/normalized technical values with field-level status, unit, and source. |
| `dimension_status` | map | Contextual status for technical evidence, perceptual quality, temporal suitability, sign-language content, text target, leakage and model compatibility. |
| `interpretation_limits` | string[] | Statements that the observation does not prove linguistic or training readiness. |

## `EvidenceField`

| Field | Type | Meaning |
|---|---|---|
| `raw_value` | JSON value/null | Value returned by the probe, when present. |
| `value` | string/number/boolean/null | Normalized value; null if unavailable or invalid. |
| `unit` | string/null | Unit such as pixels, seconds, frames/second, bytes, or null. |
| `status` | enum | `AVAILABLE`, `MISSING`, `INVALID`, `ERROR`, or `NOT_SUPPORTED`. |
| `source` | enum | `FILESYSTEM`, `FFPROBE`, or `NOT_OBSERVED`. |

## `DimensionStatus`

- Technical metadata can be `EVIDENCE AVAILABLE`, `PARTIAL`, or `INSUFFICIENT EVIDENCE` based on field completeness; this is not a scientific threshold.
- Perceptual quality, language activity, language identity, domain and gloss-free task suitability default to `NOT EVALUATED` or `INSUFFICIENT EVIDENCE`.
- A deterministic technical failure may indicate a file/probe issue. It cannot independently assign `ABSENT` for sign activity or `OTHER_SIGN_LANGUAGE`.
- No numeric score, threshold, weight or aggregate decision is represented.

## Invariants

- Exactly one source video per assessment.
- Input path resolves to a regular readable file.
- Output path resolves outside the input file and outside `data/raw/`.
- No entity represents a training split, model prediction, human gold annotation, or translation target that was not supplied and verified.
- Paths, hashes and timestamps are provenance; temporary probe argv and secrets are not persisted.
