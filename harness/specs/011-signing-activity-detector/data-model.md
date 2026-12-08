# Data Model: Signing Activity Detector

## VideoExample

One acquired source video, identified within its originating corpus.

- `example_id`: stable source-qualified key.
- `source_dataset`: `v-librasil`, `minds-libras`, or `hmdb51`.
- `source_revision`: pinned repository revision.
- `source_path`: relative source path, never rewritten.
- `source_video_sha256`, `source_size_bytes`: source identity/fingerprint.
- `source_label`: original vocabulary label, original HMDB action, or null when unknown.
- `signer_group`: dataset-qualified signer ID when available; null must remain unknown.
- `technical_metadata`: source FPS, duration, dimensions, codec where available.

## SupervisionRecord

Stores evidence separately from the target used by an experiment.

- `evidence_id`, `example_id`.
- `evidence_kind`: `SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE`, `SOURCE_ACTION_LABEL`, `WEAK_NEGATIVE_CANDIDATE`, `RESEARCHER_REVIEWED`, `SPECIALIST_REFERENCE`, `UNKNOWN_OR_AMBIGUOUS`.
- `training_role`: `PRELIMINARY_POSITIVE`, `WEAK_NEGATIVE`, `EXCLUDED`, or null.
- `original_label`, `derived_training_label`: separate values.
- `class_selection_rule_version`: required for HMDB weak candidates.
- `reviewer_id`, `review_protocol`, `review_timestamp`, `reviewed_intervals`, `adjudication_status`: nullable; required for human review/reference records.
- `limitations`: source/domain/task boundaries and unresolved ambiguity.

The initial inventory must not fabricate `RESEARCHER_REVIEWED` or `SPECIALIST_REFERENCE` rows. HMDB action labels remain `SOURCE_ACTION_LABEL` even when a second weak training role is recorded.

## PartitionAssignment

- `example_id`, `partition`: `train`, `validation`, `test`, or `excluded`.
- `group_key`: signer, source-video identity, or exact-content identity.
- `split_version`, `seed`, `assignment_timestamp`.
- `source_split`: optional HMDB original split name.
- `exclusion_reason`: required when excluded.

All frames, windows, and derivatives of one `example_id` inherit the source partition. No identity/content group may occur in more than one partition.

## PoseSequence

- `example_id`, `extractor_name`, `extractor_version`, `pose_model_sha256`.
- `timestamps_ms`, `landmarks`, `visibility/confidence`, `sequence_status`.
- landmark schema/version and coordinate space.
- per-frame and per-video failure details. Missing landmarks do not become negative evidence.

## DetectorRun and Prediction

`DetectorRun` records pretrained source/revision/license, initialization hash, trainable layers, hyperparameters, software/device versions, split and input-contract hashes, seed and artifact hashes.

`Prediction` records source/window identity, model version, activity probability/logit, confidence status, abstention/reason, evidence status, decode/pose failures and source-domain metadata for reporting. Model output must not contain a claim of Libras identity or translation readiness.
