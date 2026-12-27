# Data Model: Synthetic Visual Robustness Experiment

## SourceExample

- `video_id`: MINDS `video_id`; unique under source corpus.
- `source_path`: resolved path under the existing `data/raw/minds-libras-raw/` root.
- `source_sha256`: digest of original bytes, checked before and after processing.
- `class_label`: existing isolated-sign label only.
- `signer_id`: existing `user_id`; grouping variable for split.
- `source_revision`: revision and manifest hash from the canonical local manifest.

## FoldAssignment

- `fold`: deterministic fold identifier.
- `train_signers`: signer IDs used only for clean training.
- `test_signers`: signer IDs held out from every training operation.
- `video_id`: source example assigned to exactly one test fold.
- Invariant: train and test signer sets are disjoint; every video is test exactly once.

## SyntheticDerivative

- `derivative_id`: stable `<video_id>:<condition>` identity.
- `parent_video_id`, `parent_sha256`: immutable source lineage.
- `condition`: `blur`, `illumination`, `occlusion`, or `temporal_rate`.
- `parameters`: complete FFmpeg filter and encoder parameters; no parameter is a validated cutoff.
- `temporary_video_sha256`: digest of the derived encoded temporary video, recorded before deletion.
- `feature_sha256`: digest of the extracted float32 feature vector.
- `provenance_kind`: always `SYNTHETIC_DERIVATIVE`.
- `label_status`: `INHERITED_CLASS_FOR_ROBUSTNESS_PROBE`; not human-reviewed derivative content.
- `processing_status`: `SUCCESS` or explicit error code.

## FoldPrediction

- `video_id`, `fold`, `condition`, `true_class`, `predicted_class`.
- `model_training_source`: original training-fold source IDs only.
- The model never trains on derivatives or a signer in the held-out set.

## RobustnessReport

- Run ID, UTC time, code/feature hashes, library/tool versions, source manifest and annotation hashes.
- Per-condition denominators, accuracy, balanced accuracy, macro-F1, per-signer results and failure counts.
- Limitations: this measures closed-set isolated-sign recognition on synthetic variants; real negative/mixed examples, sign activity, language identity, false positives/negatives, calibration, abstention and readiness are unavailable.

## AcquisitionCandidate

- `name`, `primary_source`, `license_or_access`, `video_count`, `published_size`, `selection_possible`, `scientific_role`, `limitations`, `status`.
- Status is `RESEARCH_ONLY_NOT_ACQUIRED` until a separate acquisition authorization is given.
