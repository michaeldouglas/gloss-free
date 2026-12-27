# Feature Specification: Activity Detector Source and Signer Generalization Audit

**Feature Branch**: `feature/012-source-generalization`  
**Created**: 2026-12-08  
**Status**: Complete  
**Input**: Continue the global Libras dataset-readiness goal by investigating the measured signer-group instability in feature 011, using only the already extracted feature cache and current local annotations.

## Scope

Measure how well the feature 011 visible signing-activity detector transfers across held-out signer groups and source datasets. Compare the frozen full-v2 detector with one predeclared group-balanced training candidate using existing training and validation partitions. Keep the final test partition locked until both fixed configurations are frozen; evaluate each configuration once on that test set. Preserve all raw videos, canonical inventories, feature 009/010 experiments and the feature 011 baseline artifact.

All outcomes remain conditional on source labels: Libras vocabulary examples are preliminary positives and HMDB action-mapped examples are weak negative candidates. The work must not call these counts gold-standard errors or claim generalization to Libras video populations. Existing feature vectors may be reused; do not download data, re-extract videos, create derivatives, change labels, calibrate probability thresholds, identify Libras, infer linguistic validity, validate text targets, implement a readiness score or develop translation.

## User Scenarios & Testing

### User Story 1 - Inspect held-out signer behavior (Priority: P1)

A researcher needs to determine whether the v2 detector's apparent performance changes across signer groups when each group is excluded from weight updates.

**Why this priority**: Feature 011 showed materially different conditional error between one MINDS validation signer group and a different held-out test signer group. A mean score hides this instability.

**Independent Test**: Run a deterministic grouped evaluation from the frozen v2 feature cache using the training partition only for leave-one-positive-signer-group-out folds. Verify that no source group or exact video fingerprint crosses each fold, and that every result reports its source and label reliability.

**Acceptance Scenarios**:

1. **Given** the frozen training feature rows, **When** leave-one-signer-group-out evaluation runs, **Then** each held-out signer group is excluded from its fold's fitting data and receives per-group counts and label-conditional metrics.
2. **Given** a fold without one of the classes or without sufficient usable features, **When** metrics are summarized, **Then** the missing metric is marked not estimable and no row is silently dropped from the accounting.
3. **Given** preliminary positive and weak negative candidate labels, **When** errors are reported, **Then** they retain their reliability qualifiers and are not called expert-reference FPR/FNR.

### User Story 2 - Test a group-balanced training candidate (Priority: P2)

A researcher needs a controlled alternative to the frozen baseline that reduces the influence of unequal signer-group sizes without changing the feature representation or labels.

**Why this priority**: The training data has few and unevenly represented signer groups; group-balanced sample weights are a direct, testable response to the observed group instability.

**Independent Test**: Fit the predeclared candidate on training data only, compare the fixed candidate with the frozen baseline using the same folds and label qualifiers. Confirm that no validation/test row influences fitting and no test row influences a decision.

**Acceptance Scenarios**:

1. **Given** the same feature schema and training rows, **When** baseline and group-balanced candidates are evaluated, **Then** the report presents paired per-group results and records the exact weighting rule and model parameters.
2. **Given** the group-balanced candidate results, **When** the comparison is recorded, **Then** no automatic superiority decision or promotion is made; the full-v2 baseline remains the reference.
3. **Given** both configurations are frozen, **When** the locked test set is opened, **Then** each is evaluated once and results do not trigger another round of tuning on that same test set.

### User Story 3 - Preserve an auditable experimental checkpoint (Priority: P3)

A researcher needs to reproduce the comparison and keep any changed detector clearly separate from the feature 011 reference model.

**Why this priority**: Experimental changes must not overwrite the current model or be mistaken for a validated production evaluator.

**Independent Test**: Re-run the recorded command using the existing feature cache and seed, then verify report hashes, model lineage, baseline hash preservation, and `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED` status.

**Acceptance Scenarios**:

1. **Given** the source inventory and feature cache hashes, **When** the comparison finishes, **Then** it records exact input hashes, group assignments, software versions, seed, weighting rule and all per-video held-out predictions.
2. **Given** either candidate is saved, **When** inference metadata is inspected, **Then** the baseline remains byte-identical and candidate artifacts state they do not identify Libras or establish gloss-free readiness.

## Edge Cases

- A held-out signer group has too few examples, only one class, or all examples lack pose features.
- Signer identifiers are source-local and can collide; namespace them by dataset before grouping.
- A source file is absent, its fingerprint changes, or its features do not match the frozen inventory.
- Exact duplicate fingerprints appear under multiple source records or partitions.
- Group-balanced weights are undefined for a group/class combination with no training examples.
- Do not select or promote a winner; preserve the baseline and report descriptive paired results.
- One source dataset is entirely held out and contains only preliminary positive labels; do not infer negative-class generalization within that source.
- Scores are highly separable by source; report this as evidence of domain structure, not proof that the activity model used source identity as a causal shortcut.

## Requirements

### Functional Requirements

- **FR-001**: Reuse only the frozen feature 011 inventory, partition manifests, feature cache and baseline detector; do not download, modify or re-extract raw videos.
- **FR-002**: Implement a deterministic leave-one-signer-group-out diagnostic over feature 011 training rows, namespacing signer IDs by source and checking source-group and exact-fingerprint separation for every fold.
- **FR-003**: Report per-group and per-source support, balanced accuracy when both labels exist, positive recall, weak-candidate rejection/error counts, unavailable-class states, and extraction coverage; qualify each metric by label reliability.
- **FR-004**: Keep feature 011 validation and test rows out of training-group fold fitting. Preserve the existing full-v2 test result as a frozen baseline reference.
- **FR-005**: Implement one predeclared group-balanced sample-weight candidate with the same estimator, `C`, class weighting, feature schema and random seed as the baseline. Within each class, a row receives `class_row_count / (class_group_count × rows_in_its_group)`; do not search arbitrary weighting exponents or thresholds.
- **FR-006**: Compare the fixed baseline and candidate using training-group cross-validation and validation only. Freeze both configurations before evaluating the test partition once; neither model is promoted in this feature.
- **FR-007**: If the candidate lacks adequate group support or comparison evidence is inconclusive, report that limitation; keep the full-v2 model as the sole reference and do not promote a new default.
- **FR-008**: Save comparison manifests, predictions, report and any candidate weights under a new `app/data/processed/signing-activity/<run_id>/` and `app/model/` path without overwriting prior artifacts.
- **FR-009**: Preserve uncalibrated probability status and existing pose-failure abstention behavior; do not create a validated cutoff, source identity rule, Libras identity decision or readiness decision.
- **FR-010**: Add deterministic unit tests for namespaced grouping, fold exclusion, exact duplicates, missing-class metrics, weighting, baseline hash preservation and test-set freeze.
- **FR-011**: Keep code/tests in `app/`, use `uv`, follow the existing flat hybrid architecture and avoid new runtime dependencies unless a concrete need is documented.
- **FR-012**: Record scientific references and distinguish published evidence, local observations and methodological hypotheses.

### Key Entities

- **Signer Group**: source-qualified signer/articulator identity used as an indivisible evaluation group.
- **Evaluation Fold**: training feature rows, one excluded signer group, fold identity, fingerprint checks and reliability-stratified predictions.
- **Training Candidate**: frozen v2 estimator or group-balanced variant, parameters, sample-weight definition, seed and input feature schema.
- **Comparison Run**: frozen input hashes, fold metrics, validation diagnostic record, once-only test metrics, artifacts and limitations.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Every usable training row is accounted for exactly once as a held-out row in its positive signer-group fold or as an explicitly excluded insufficient-evidence row; no held-out signer or exact fingerprint appears in that fold's fitting data.
- **SC-002**: The report provides per-group sample counts and label-qualified outcomes, and marks metrics that cannot be estimated rather than filling them with zero.
- **SC-003**: Baseline and one group-balanced candidate are compared on identical folds, with no test partition use during fitting or validation diagnostics.
- **SC-004**: Both frozen configurations are evaluated once on the locked test partition; source-level limitations and all label-conditional errors are reported, with no test-driven model selection.
- **SC-005**: The feature 011 baseline model hash and canonical source data remain unchanged.
- **SC-006**: All candidate artifacts remain explicitly experimental; no validated accuracy threshold, calibration claim or dataset readiness decision is produced.
- **SC-007**: Focused and full `uv` test suites pass, and the Spec Kit/Graphify convergence check passes.

## Assumptions

- The feature 011 source inventory and partition manifests remain the canonical split contract for this experiment.
- Grouped cross-validation over a small number of signers estimates instability within the available sources; it cannot establish broad population generalization.
- HMDB action-mapped rows remain weak negative candidates, not reviewed non-signing references.
- Group balancing is a methodological candidate, not an assumed improvement; do not promote a candidate in this feature.
- The current full-v2 checkpoint remains the reference until independent evidence justifies a change.



