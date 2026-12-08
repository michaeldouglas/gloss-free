# Data Model: Activity Detector Generalization Audit

## FrozenFeatureRow

A row from feature 011's v2 cache joined to the frozen inventory by `(source_dataset, source_id)`.

- `sha256`: exact source video fingerprint; immutable identity used to check leakage.
- `source_dataset`: source namespace (`minds-libras-raw`, `v-librasil-raw`, `HMDB51`).
- `source_id`: source-local identifier.
- `partition`: canonical `train`, `validation`, or `test` assignment.
- `split_group`: original source-video/duplicate group from feature 011.
- `signer_group`: namespaced signer/articulator ID for positive examples; HMDB source-video group for weak-negative candidates.
- `supervision_role`: preliminary-positive, weak-negative-candidate, or other inventory role.
- `evidence_reliability`: source label reliability state; never replaced by the model prediction.
- `feature_status`: `SUCCESS` or insufficient-evidence/error state.
- `feature_vector`: fixed 19-value v2 pose/hand motion summary when successful.

## GeneralizationFold

- `fold_id`: deterministic source-qualified held-out signer group.
- `fit_rows`: successful feature rows from the feature 011 training partition excluding `fold_id`.
- `heldout_rows`: successful rows from the excluded positive signer group only.
- `excluded_rows`: rows with unusable features, separately accounted for.
- `leakage_checks`: signer, `split_group`, and `sha256` overlap counts; all must be zero for the fold.
- `metrics`: per-group support, positive recall, and any metric with the required class support; undefined metrics are null with a reason.

## GroupBalancedCandidate

- Same logistic regression, `C=10`, `class_weight="balanced"`, random seed, and v2 feature schema as baseline.
- Per-row sample weight is `class_row_count / (class_group_count × rows_in_group)`, computed from the fold's fitting rows only.
- Positive groups use source-qualified signer IDs; HMDB candidate groups use source-video group IDs.
- Candidate artifact is experimental, distinct from the feature 011 baseline and never the default CLI model in this feature.

## ComparisonRun

- `run_id`, software and implementation versions.
- Inventory, partition, feature-cache, baseline-model and candidate-model hashes.
- Exact train-group fold assignments and per-video predictions.
- Paired baseline/candidate metrics, validation diagnostics, once-only test diagnostics, and evidence reliability.
- Execution limitations and `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED` status.
