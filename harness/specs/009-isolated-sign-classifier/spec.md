# Feature Specification: Experimental Isolated-Sign Classifier

**Feature Branch**: `feature/009-isolated-sign-classifier`  
**Created**: 2026-12-06  
**Status**: Complete  
**Input**: Global goal authorization to implement and experimentally evaluate a first executable component using existing labels, preserving data and separating experimental results from scientific readiness validation.

## Scope

This increment trains and packages a closed-set classifier for the 20 isolated sign classes in the already acquired MINDS-Libras corpus. It exercises a real video feature pipeline, training, signer-independent evaluation, artifact provenance, and Portuguese CLI inference on a file or directory. It is an experimental component of the future hybrid dataset evaluator, not the readiness evaluator itself.

It does not detect signing activity, identify Libras among languages, determine suitability for gloss-free translation, validate sentence-level targets, emit readiness decisions or scores, create negative/mixed examples, train a translation system, acquire data, or modify the existing 4,886 videos and canonical Stage 1/2 artifacts. V-LIBRASIL is not pooled into this first experiment because its current label coverage is far more sparse by class and signer than MINDS.

## User Scenarios & Testing

### User Story 1 — Reproduce a signer-independent experiment (Priority: P1)
A researcher trains an isolated-sign baseline using existing MINDS labels and obtains predictions only for held-out signers in grouped cross-validation.

**Independent Test**: Execute the real feature extraction and training in the pinned local video container; verify each source clip receives one out-of-fold prediction, no signer overlaps train/test within folds, and raw inputs remain unchanged.

**Acceptance Scenarios**:
1. **Given** the canonical MINDS annotations and all referenced videos, **When** the training command runs, **Then** it records the fixed configuration, source fingerprints, split assignments and per-video out-of-fold predictions.
2. **Given** a held-out signer fold, **When** metrics are computed, **Then** only that fold's unseen signers contribute test predictions and metrics are labeled isolated-sign classification metrics.
3. **Given** an unreadable/missing video or malformed annotation, **When** training starts, **Then** it stops with a precise diagnostic and does not silently change class labels or the corpus.

### User Story 2 — Inspect and run the experimental classifier (Priority: P1)
A researcher loads the trained artifact to predict a known isolated sign label for one video or every supported video in a directory.

**Independent Test**: Load the saved model from `app/model/`, invoke the Portuguese CLI on a single video and directory, and verify stable Portuguese output with experimental scope limitations.

**Acceptance Scenarios**:
1. **Given** one decodable MP4, **When** inference runs, **Then** it reports the predicted closed-set label and model confidence without claiming signing activity, Libras identity, translation adequacy or readiness.
2. **Given** a directory, **When** inference runs, **Then** each supported video gets a separate result and unsupported files are reported safely.
3. **Given** a model/input schema mismatch, **When** inference runs, **Then** the command exits nonzero and explains the failure in Portuguese.

### User Story 3 — Review empirical limits (Priority: P2)
A researcher reviews measured generalization across unseen signers before deciding which additional data and references are needed.

**Independent Test**: Inspect a machine-generated report containing pooled out-of-fold and per-signer/per-class metrics, fold composition, uncertainty interval, limitations, and model/data provenance.

**Acceptance Scenarios**:
1. **Given** valid out-of-fold predictions, **When** the report is generated, **Then** it records accuracy, balanced accuracy, macro-F1, per-class recall, confusion matrix, and signer-level variation from actual predictions.
2. **Given** uncertain scientific claims about significance, thresholds or readiness, **When** results are reported, **Then** no unsupported claim, readiness score, validated threshold, or dataset approval is emitted.

### Edge Cases

- Missing annotations or absent referenced files; duplicate IDs; unknown classes; corrupted or zero-frame MP4s.
- A class missing from a training fold; metric definitions for absent classes; highly variable signer results.
- No videos in an inference directory, nested directories, output collision, unreadable model, and unsupported extension.
- Confidence is not calibrated unless separately calibrated and evaluated; no calibration claim is allowed in this increment.
- Predictions on non-MINDS domains are out of distribution and must not be interpreted as valid readiness evidence.

## Requirements

### Functional Requirements

- **FR-001**: Training MUST use only existing MINDS-Libras `annotations.csv` labels and source videos; it MUST NOT download or alter source data.
- **FR-002**: The primary evaluation MUST group by `user_id` so no signer appears on both sides of any fold; assignments MUST be reproducible and persisted.
- **FR-003**: Each video MUST receive exactly one out-of-fold prediction before the final all-data artifact is fit; OOF predictions MUST be the sole input to reported generalization metrics.
- **FR-004**: The training report MUST identify the experiment as closed-set isolated-sign recognition and MUST explicitly state that activity detection, Libras identification, gloss-free translation suitability and readiness are not assessed.
- **FR-005**: Model code MUST live under `app/dataset/src/libras_translation/model/`; the reusable trained model and metadata MUST be saved under `app/model/`.
- **FR-006**: Feature extraction MUST be deterministic, documented, preserve aspect ratio, and retain temporal information across sampled frames; it MUST not infer unsupported linguistic or body-region claims.
- **FR-007**: The report MUST include real pooled OOF accuracy, balanced accuracy, macro-F1, per-class metrics, confusion matrix, signer-level results, and uncertainty intervals where defined; metric definitions and fold design MUST be recorded.
- **FR-008**: The CLI MUST expose Portuguese commands for training, single-video inference and directory inference while labeling the model experimental.
- **FR-009**: Inference MUST use the same versioned feature pipeline and class mapping as training and MUST fail closed for invalid inputs or incompatible model artifacts.
- **FR-010**: Tests MUST exercise deterministic feature/model behavior and CLI error paths with synthetic fixtures; scientific performance MUST be evidenced by actual grouped OOF evaluation, never unit tests.
- **FR-011**: Raw videos, manifests/fingerprints, Stage 1/2 results, existing 4,886 video count, and canonical EDA run MUST remain unchanged.
- **FR-012**: The experiment MUST NOT emit readiness score, weights, thresholds, GO/NO-GO decision, translation, or scientific-validation status.
- **FR-013**: The final model fit on all 800 clips MAY be used for later exploratory inference, but MUST be distinguished from cross-validated OOF metrics and never evaluated on its own training predictions.
- **FR-014**: Training and video extraction MUST run through the existing pinned local processing image with raw media read-only and no network; do not build/pull images or add dependencies without need.

### Key Entities

- **Video Example**: Existing MINDS video identifier, isolated class label, signer ID and declared source metadata.
- **Fold Assignment**: Deterministic mapping of each signer and example to one held-out fold.
- **OOF Prediction**: Prediction from a model whose training fold excludes that video's signer.
- **Model Artifact**: Fitted all-data classifier, label map, feature contract, configuration and hashes.
- **Experiment Report**: Computed results and limitations from OOF predictions, distinct from readiness evidence.

## Success Criteria

### Measurable Outcomes

- **SC-001**: All 800 existing annotated MINDS clips are resolved to exactly one file before training; zero raw files are changed.
- **SC-002**: The chosen signer-grouped folds cover all 8 signers and each of the 800 examples exactly once as held-out OOF data.
- **SC-003**: The actual training command creates a nonempty loadable model artifact and per-video OOF predictions with complete provenance.
- **SC-004**: The report's metrics recompute from the saved OOF prediction table and report per-signer variation; no training predictions enter the metric calculation.
- **SC-005**: The Portuguese CLI completes functional prediction for one video and a directory and names all interpretation limits.
- **SC-006**: Tests, dataset inventory checks and graph refresh complete without modifying canonical data or existing results.

## Assumptions

- `user_id` is the dataset's signer grouping identifier and existing class labels refer to isolated sign examples as documented by the dataset maintainer.
- Eight signers and five repetitions per class/signer permit a bounded exploratory grouped cross-validation experiment but do not establish population-wide generalization or scientific readiness validity.
- Model probability-like outputs are uncalibrated decision scores unless an independent calibration study is added later.
- The current pinned container's scikit-learn/Pillow/FFmpeg stack suffices; no neural weights or new packages are downloaded.
- Negative, mixed, language-identity, task-purpose, translation-target and expert-reference evidence remain separate requirements for future readiness decisions.
