# Feature Specification: Synthetic Visual Robustness Experiment

**Feature Branch**: `feature/009-isolated-sign-classifier`  
**Created**: 2026-12-06  
**Status**: Complete  
**Input**: Global evaluator goal; use existing positive Libras corpora and characterize controlled derivative perturbations without acquiring data.

## Scope

Run a reproducible signer-held-out experiment on the existing MINDS-Libras isolated-sign labels. Train each fold only on original training-signer videos; score all 800 held-out originals once, then evaluate blur, reduced illumination, fixed occlusion, and reduced temporal sampling on the same deterministic class×signer-balanced pilot of 160 originals. Preserve per-example lineage and never modify source videos. This experiment diagnoses robustness of the existing isolated-sign feature/model pipeline; it is not the readiness evaluator and does not produce a sign-activity, language-identity, false-positive, false-negative, or readiness result.

V-LIBRASIL remains part of the positive-source inventory for later activity-model work. It is not mixed into this isolated-class robustness run because its filename labels and signer/class structure are not interchangeable with MINDS-Libras' verified annotation table. No data are downloaded.

## User Scenarios & Testing

### User Story 1 — Evaluate visual and temporal perturbations (Priority: P1)

A researcher wants to measure how a model trained on clean isolated-sign clips behaves on held-out signers when video characteristics are changed in controlled, reproducible ways.

**Independent Test**: Run the experiment with the canonical MINDS annotations and feature cache; confirm each test video is held out by signer, each derivative points to one immutable parent, and metrics are recomputed from saved predictions.

**Acceptance Scenarios**:

1. **Given** the 800 MINDS annotations and resolved source videos, **When** the experiment runs, **Then** folds are grouped by signer, models train only on original clean training folds, and all 800 held-out originals receive clean predictions and a deterministic balanced subset (one per class×signer; 160 total) receives the four paired derived-condition predictions.
2. **Given** a source video and a transformation, **When** its derivative is materialized temporarily, **Then** the original SHA-256 remains unchanged and the manifest records transform parameters, parent hash, derived-video hash, and derived-feature hash.
3. **Given** saved out-of-fold predictions, **When** metrics are reported, **Then** they are labeled as isolated-sign class diagnostics under synthetic perturbations, without readiness thresholds, weights, or approval decisions.

### User Story 2 — Preserve scientific and licensing boundaries (Priority: P1)

A researcher wants to know which conclusions the controlled derivatives support and which real examples remain absent.

**Independent Test**: Inspect the experiment report and candidate inventory; verify synthetic derivatives are never counted as real negatives, no threshold is called validated, and no external corpus/model is downloaded.

**Acceptance Scenarios**:

1. **Given** a visual or temporal transformation, **When** provenance is reviewed, **Then** it is marked `SYNTHETIC_DERIVATIVE` and inherits the source label only for transformations that preserve the clip identity.
2. **Given** no real negative/mixed examples, **When** a false-positive or false-negative metric is requested, **Then** the experiment reports it as unavailable rather than inferring it from synthetic perturbations.
3. **Given** a proposed public dataset, **When** access has not been authorized, **Then** only a source/terms/scale/purpose review is recorded and no download or acceptance occurs.

## Edge Cases

- Missing or changed source videos, duplicate source hashes, incomplete annotations, or source fingerprint mismatch.
- Fold changes between the canonical run and current scikit-learn behavior; fail rather than silently use a different split.
- FFmpeg unavailable, a transform fails, or the derivative cannot be decoded; retain a per-example failure record and do not silently drop it from denominators.
- A crop/cut removes the sign itself; such cases are not included in accuracy metrics without independent segment labels.
- All synthetic conditions preserve the class identity for this bounded experiment, but the transformation levels have no validated perceptual threshold.

## Requirements

### Functional Requirements

- **FR-001**: The experiment MUST use only the existing MINDS-Libras annotation table and locally acquired source videos; it MUST NOT download or alter source data.
- **FR-002**: Folds MUST group by `user_id`; all derivatives of a video MUST remain in that video's held-out fold, and no derivative may enter training.
- **FR-003**: The experiment MUST evaluate clean held-out examples and deterministic blur, illumination, occlusion, and temporal-rate derivatives.
- **FR-004**: Each derived feature row MUST record source ID/hash, transform ID and parameters, temporary derived-video hash, derived-feature hash, fold, inherited class and processing status.
- **FR-005**: Derived artifacts MUST be stored under `app/data/processed/`, with temporary video files removed after feature extraction; raw files MUST remain byte-identical.
- **FR-006**: Metrics MUST be computed only from predictions on held-out signers and MUST be labeled isolated-sign-class performance, not readiness performance.
- **FR-007**: Reports MUST state that real negative/mixed data, Libras activity annotations, language-ID references, task suitability, and human quality judgments are absent from this experiment.
- **FR-008**: No false-positive, false-negative, calibration, abstention, readiness score, threshold, or approval claim may be inferred from these positive-only synthetic derivatives.
- **FR-009**: The feature MUST record candidate public corpora, licenses/access, counts, sizes when published, and intended scientific role before any acquisition; no acquisition is part of this feature.
- **FR-010**: The existing CLI and flat hybrid application structure MUST be preserved; no translation model may be implemented.

### Key Entities

- **Source Example**: Existing MINDS clip, class, signer, repository revision and SHA-256.
- **Synthetic Derivative**: A reproducible FFmpeg transformation with a parent source, parameters, temporary encoded-video digest and feature digest.
- **Fold Prediction**: Clean or transformed prediction by a fold model that did not train on that source signer.
- **Robustness Report**: Metrics, denominators, failures, provenance and limits for each condition.
- **Acquisition Candidate**: External dataset/model reference with verified source, license/access, quantity, size, intended role and unresolved terms.

## Success Criteria

- **SC-001**: Every one of the 800 MINDS examples receives one clean signer-held-out prediction; a deterministic subset of 160 (one per class×signer) receives all four paired synthetic-condition predictions.
- **SC-002**: No source SHA-256 changes; each derivative is linked to a parent and transformation record; raw source paths are never output targets.
- **SC-003**: Every reported accuracy/precision/recall/F1 value can be recomputed from saved held-out predictions with identical denominators.
- **SC-004**: Reports explicitly mark real negative, mixed, calibration, false-positive/false-negative, and readiness evidence as unavailable.
- **SC-005**: The experiment can be reproduced through the existing pinned video-processing image without building/pulling an image or adding dependencies.

## Assumptions

- MINDS `user_id` is the signer grouping variable used in the canonical isolated-sign experiment.
- The pinned `GroupKFold` configuration and canonical fold record remain available; fold identity is checked before execution.
- The four transformations below are synthetic probes only. Their strength is documented as a parameter, not a validated cutoff.
- Existing isolated-sign labels support class-level diagnostics only; they do not provide continuous activity intervals or linguistic validation.


