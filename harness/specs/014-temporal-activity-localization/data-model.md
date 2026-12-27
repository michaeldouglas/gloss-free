# Data Model: Temporal Sign Activity Evidence

## TemporalFeatureSequence

Represents the ordered movement evidence derived from one fingerprinted source video.

- sequence_id: deterministic identifier derived from parent fingerprint and extractor schema.
- parent_id: source-qualified inventory row.
- parent_sha256: exact source fingerprint.
- partition: frozen value from the canonical feature 011 inventory.
- split_group: source-qualified signer/articulator group.
- timestamps_seconds: strictly increasing source-relative sample times at the existing 10 FPS.
- flow: per-sample 75-point pose/hand motion magnitudes.
- visibility: per-sample visibility/missingness for 75 points.
- extraction_status: SUCCESS, INSUFFICIENT_EVIDENCE, or ERROR.
- feature_schema_version: temporal feature contract.
- extractor_asset_hashes: pinned pose and hand model digests.

Constraint: this entity retains temporal order and does not replace the existing 19-feature video summary contract.

## TemporalWindow

A fixed-duration view over a TemporalFeatureSequence.

- window_id: deterministic identifier from sequence, start, end and window configuration.
- parent_id and parent_sha256: source linkage.
- partition and split_group: inherited unchanged from parent.
- start_seconds and end_seconds: valid source-relative bounds.
- flow_summary: the existing regional motion summary computed from samples in this window.
- visibility_summary: regional visibility and missingness.
- window_duration_seconds: observed duration, including a shorter final window.
- weak_video_label: PRELIMINARY_SIGN_ACTIVITY, WEAK_NEGATIVE_CANDIDATE, or UNLABELED.
- label_reliability: inherited value; never upgraded by windowing.
- synthetic_status: ORIGINAL or SYNTHETIC_DERIVED.
- boundary_status: INTERIOR, MIXED_OR_UNCERTAIN, or UNKNOWN.
- inclusion_status: INCLUDED, EXCLUDED_UNLABELED, EXCLUDED_BOUNDARY, or INSUFFICIENT_EVIDENCE.

Constraint: weak_video_label is inherited as a training signal only. It is not a verified frame/window truth label.

## SyntheticMixture

Represents a controlled concatenation of at least two existing parent video segments.

- mixture_id: deterministic run-local ID.
- derivative_path and derivative_sha256: derived media identity.
- partition: one frozen partition shared by every parent.
- parents: ordered records with source dataset/id, fingerprint, weak label, reliability, source start/end, output start/end and split group.
- splice_offsets_seconds: output positions between parents.
- encoding: command, codec, frame rate, dimensions, pixel format and time base.
- tool_versions: FFmpeg and ffprobe versions.
- validation_status: VERIFIED, INVALID, or PARTIAL.
- nominal_frame_tolerance_seconds: one output-frame duration used only as a construction reference.
- decoded_duration_consistency_deviation_seconds: difference between decoded output duration and frame-count/FPS duration; this does not measure source-to-output alignment error.
- commands: historical invocation arrays; temporary segment paths are not reusable after the run. Stable encoding parameters are recorded separately.

Constraint: reject parents with different partitions. Never edit or replace parent media. Windows intersecting splice offsets receive `MIXED_OR_UNCERTAIN` status.

## TemporalPredictionInterval

Represents a temporal region emitted by the experimental model.

- start_seconds and end_seconds: finite, ordered output-relative times within video duration.
- activity_probability: raw uncalibrated model output, nullable on abstention.
- prediction_status: CANDIDATE_ACTIVITY, CANDIDATE_INACTIVE, ABSTAINED, or INSUFFICIENT_EVIDENCE.
- evidence_reliability: reliability inherited from source/run context.
- evidence_source: model artifact ID, feature schema, model version and parent record.
- abstention_reason: missing pose/hand sequence, insufficient coverage, or other declared reason.
- boundary_origin: MODEL_CANDIDATE, SYNTHETIC_PARENT_SPLICE, or REVIEWED_REFERENCE.

Constraint: MODEL_CANDIDATE boundaries are not gold temporal sign boundaries. The current dataset has no reviewed specialist temporal references.

## TemporalExperimentRun

- run_id and created_at_utc.
- code_revision and code_digest.
- source_inventory_path, inventory digest, selected rows and input fingerprint digest.
- split manifest and group overlap checks.
- feature extractor/model asset hashes and temporal schema.
- weak-label counts and reliability categories.
- training, validation, test and synthetic-mixture design.
- hyperparameters, candidate operating point and label basis.
- predictions, evaluation metrics and denominators.
- baseline and candidate artifact hashes.
- raw input hashes/stat checks, derivative manifests, tool versions and failures.
- limitations and scientific interpretation.

Constraint: an operating point measured against weak validation labels is EXPERIMENTAL_UNVALIDATED. Test data is locked before model/operating-point selection.

