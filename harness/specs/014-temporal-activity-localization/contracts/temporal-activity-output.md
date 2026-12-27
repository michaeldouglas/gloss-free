# Contract: Temporal Activity Evidence v1

## Purpose

Define the optional temporal activity evidence added to the existing Portuguese per-video readiness output. This contract reports candidate visible activity intervals only. It does not identify Libras, judge linguistic validity, validate translation text, or determine dataset readiness.

## CLI integration

Existing entrypoint remains:

- libras modelo validar --video <path>
- libras modelo validar --pasta <directory>

Optional selection of the experimental temporal detector must be explicit. The existing video-level model remains independently identifiable and byte-identical. Folder processing emits one assessment per video; it does not emit a dataset-level readiness verdict.

## Per-video temporal evidence

The output record contains:

- schema_version: temporal-assessment.v1
- input_path: resolved supported video path
- input_sha256: source fingerprint computed before analysis
- video_duration_seconds: measured duration, nullable when unavailable
- model: artifact ID, SHA-256, status and feature schema
- evidence_reliability: PRELIMINARY, WEAK, REVIEWED, or UNKNOWN
- intervals: ordered list of candidate temporal intervals
- evidence_summary: successful, insufficient, abstained and failed window counts
- limitations: explicit list
- readiness_effect: activity evidence alone cannot produce ACEITO

Each interval contains:

- start_seconds
- end_seconds
- prediction_status: CANDIDATE_ACTIVITY, CANDIDATE_INACTIVE, ABSTAINED, or INSUFFICIENT_EVIDENCE
- activity_probability: raw model output or null
- probability_status: UNCALIBRATED or UNAVAILABLE
- evidence_reliability
- source_interval: ORIGINAL or SYNTHETIC_DERIVED
- boundary_origin: MODEL_CANDIDATE, SYNTHETIC_PARENT_SPLICE, or REVIEWED_REFERENCE
- abstention_reason: null or a machine-readable reason
- recommendation: Portuguese explanation of the next evidence/action needed

## Run manifest

The run manifest records:

- run_id and timestamp
- code revision and digest
- frozen source inventory and inventory digest
- source row IDs, SHA-256 values, source datasets, reliability roles, signer/source groups and partitions
- extractor assets and hashes, sampling rate, feature schema and window parameters
- model configuration, seed, sample weighting, validation-selected operating point and the label basis for that choice
- train/validation/test parent counts and group/fingerprint overlap results
- synthetic mixture parent order and per-parent preflight state (including parents not reached after an earlier failure), parent source intervals/fingerprints, output offsets, splice offsets, historical command arrays, stable encoding parameters, codec, tool versions and derivative hash
- synthetic splice diagnostics must be labelled as construction-boundary checks, not sign-language boundary ground truth; decoded-duration consistency is not source alignment tolerance
- per-video predictions, denominators, metric definitions, availability failures and exclusions
- baseline artifact hash before/after and raw-source hashes before/after
- explicit uncalibrated, weak-label and synthetic-evidence limitations

## Evaluation metrics

The run report computes only metrics supported by the current weak/synthetic references and states the denominator and label basis for every value:

- Parent-video balanced accuracy, precision, recall and confusion counts against PRELIMINARY_SIGN_ACTIVITY and WEAK_NEGATIVE_CANDIDATE labels.
- Window-level confusion counts and balanced accuracy against inherited weak video labels, qualified as weak-label-conditional and reported with parent counts.
- Coverage as windows with an evaluable model output divided by expected windows; abstention rate as abstained windows divided by expected windows.
- A descriptive risk/coverage curve over candidate probability operating points using weak validation labels. Any selected candidate operating point is UNVALIDATED and cannot be treated as a scientific threshold.
- Interval intersection-over-union and start/end absolute error only against known synthetic parent-splice intervals, labeled SYNTHETIC_BOUNDARY_AGREEMENT.
- Per-source and per-signer/source-group counts and metrics, including missing-class and insufficient-evidence states.

No metric computed from these labels is called an expert-reference false-positive/false-negative rate, real-world localization accuracy, or readiness score.
## Required interpretation

- Preliminary Libras example labels remain preliminary positive evidence.
- HMDB action rows remain weak negative candidates; the original action label is preserved.
- Temporal windows inherit weak video-level labels only as a training signal.
- Synthetic parent boundaries are exact construction references within recorded encoding tolerance, not expert judgments of signing boundaries.
- Errors on weak labels are reported as label-conditional observations, not expert-reference false-positive/false-negative rates.
- Probabilities and coverage-risk curves remain uncalibrated. No scientifically validated operating threshold is emitted. An exploratory value selected on validation remains explicitly unvalidated.
- Activity detection is distinct from Libras identification and gloss-free translation suitability.
- Required unknown identity, target-text or linguistic evidence keeps the hybrid readiness decision at review or insufficient evidence.
- No aggregate dataset score or readiness verdict is permitted.

## Failure behavior

- A changed or unavailable source fingerprint fails closed for that source.
- Parents with mixed partitions, missing provenance, invalid time spans or duplicate content are rejected from synthetic construction.
- Missing video tools or failed decoding produce an error/insufficient evidence record and do not suppress other folder items.
- Invalid, reversed, non-finite or out-of-duration intervals fail schema validation.
- A failed temporal model load does not silently substitute the feature 011 model under the temporal artifact ID.
- Existing outputs are never overwritten.


