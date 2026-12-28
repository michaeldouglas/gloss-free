# Data Model: Libras Content Identification

## SourceExample

Represents an original or derived video used in training/evaluation.

| Field | Type | Rule |
|---|---|---|
| `example_id` | string | Stable within the feature inventory; derived from source identity, not a transient row number |
| `source_dataset` | string | Original dataset or `DERIVED:<method>` |
| `source_id` | string | Original source identifier and relative filename where available |
| `path` | path | Points to immutable raw input or a derived file under processed data |
| `sha256` | hex string | Required for a present file before it can enter a frozen split |
| `parent_ids` | list[string] | Empty for originals; all parents are present for derivatives |
| `signer_or_source_group` | string | Stable group used to prevent leakage; `UNKNOWN` must be preserved rather than guessed |
| `source_label` | string | Label exactly as supplied by the source |
| `target_label` | enum/string | Task-specific derived target, never overwrites `source_label` |
| `supervision_reliability` | enum | `SPECIALIST_REFERENCE`, `RESEARCHER_REVIEWED`, `SOURCE_TASK_PRELIMINARY`, `WEAK_ACTION_CANDIDATE`, `SYNTHETIC_WEAK`, `UNKNOWN` |
| `review_status` | enum | `NOT_REVIEWED`, `RESEARCHER_REVIEWED`, `SPECIALIST_REVIEWED`, `CONFLICTING`, `NOT_APPLICABLE` |
| `partition` | enum | `train`, `validation`, `test`; frozen before model selection |
| `license_or_access` | string/object | Source terms and review reference; missing terms are not interpreted as permission |
| `exclusion_reason` | string/null | Required for any source row excluded from the usable table |

### Rules

- A model prediction is never used to populate `source_label` or specialist `review_status`.
- Video-level labels inherited by windows remain weak video-level supervision; they are not human frame/interval labels.
- Original and derivative examples share a parent group and partition. Exact duplicates with conflicting labels or partitions are excluded from scored evaluation.
- Another sign language may be labelled as such only when the source itself reliably identifies it; otherwise retain `UNKNOWN`.

## ContentPrediction

Represents the result for a recorded video or a live analysis window.

| Field | Type | Rule |
|---|---|---|
| `schema_version` | string | Versioned contract identifier |
| `input_id` | string | Stable local identifier or privacy-safe fingerprint |
| `model_id` / `model_version` | string | Identifies an actually trained artifact |
| `status` | enum | `LIBRAS_EVIDENCE`, `NO_LIBRAS_EVIDENCE`, `OTHER_SIGN_LANGUAGE_EVIDENCE`, `UNKNOWN`, `INSUFFICIENT_EVIDENCE`, `ERROR` |
| `class_scores` | map[string, number] | Optional raw model outputs in [0,1]; each field reports `UNCALIBRATED` unless empirical calibration was validated |
| `confidence_status` | enum | `UNCALIBRATED`, `CALIBRATED_ON_REVIEWED_REFERENCE`, `NOT_AVAILABLE` |
| `evidence_intervals` | list[IntervalEvidence] | Ordered candidate intervals with timestamps and evidence source |
| `abstention_reason` | string/null | Present for unknown/insufficient decisions when available |
| `limitations` | list[string] | Includes experimental status and distinctions from linguistic validation/translation readiness |
| `device_runtime` | object/null | Required for live Android performance reports; records device/runtime/build and measured timing configuration |

No single output is a gloss-free readiness decision. Activity evidence, language evidence, translation targets, and human review are separate signals.

## IntervalEvidence

- `start_seconds`, `end_seconds`: finite numbers, `start_seconds >= 0`, `end_seconds > start_seconds`, in source-media coordinates.
- `evidence_type`: `SIGN_LIKE_ACTIVITY`, `LIBRAS_CONTENT_CANDIDATE`, `UNKNOWN`, or `INSUFFICIENT`.
- `reliability`: inherits actual model/reference provenance; never defaults to expert-validated.
- `raw_score`: optional uncalibrated model output; not called a probability of certainty.

## TrainingRun

- `run_id`, input inventory/fingerprint hashes, frozen split identifier, model/configuration, software versions, training source/reliability counts, validation-only selection details, checkpoint/metadata hashes, test predictions and report locations.
- Source/label conditional metrics and independently reviewed metrics are kept separate.
- A run cannot report scientific expert false-positive/false-negative rates when no suitable independent reviewed reference denominator exists.

## DeviceEvaluation

- `device_model`, device SoC if available, Android version, app/runtime version, delegate/device target, model and feature-extractor hashes, camera resolution and stream conditions.
- Records warm-up, steady-state latency distribution, throughput, memory observation, frame skips, failures, and thermal/sustained behavior when measurable.
- If the device or runtime is unavailable, status is `NOT_MEASURED` with a reason; it is never synthesized from emulator or desktop timings.
