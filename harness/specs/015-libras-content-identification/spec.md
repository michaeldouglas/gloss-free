# Feature Specification: Libras Content Identification and Live Feasibility

**Feature Branch**: `015-libras-content-identification`
**Created**: 2026-12-27
**Status**: Draft
**Input**: User direction to make the current model identify Libras itself, distinguish it from ordinary gestures, and assess whether a future Android app can evaluate a live camera stream.

## User Scenarios & Testing

### User Story 1 - Check whether a video contains evidence of Libras (Priority: P1)

A researcher or app user submits a recorded video and receives an evidence-based result that distinguishes observed Libras signing from ordinary gestures, another sign language when evidence permits, unknown content, and insufficient evidence. The result explains what the model detected and its limitations.

**Why this priority**: The current temporal model detects sign-like activity. Its next version must add testable evidence about Libras content before its output can support that interpretation.

**Independent Test**: Run an experimental candidate on frozen, signer-disjoint videos with documented reference reliability. Report per-class outcomes, source/domain breakdown, abstentions, and errors without treating source-task labels as specialist ground truth.

**Acceptance Scenarios**:

1. **Given** a video with reviewed Libras evidence, **When** the evaluator processes it, **Then** the result reports Libras evidence with the model version, observed evidence, confidence status, and limitations.
2. **Given** a video of ordinary gestures or daily activity, **When** the evaluator processes it, **Then** it does not identify the video as Libras solely because it contains hand or body motion.
3. **Given** a video that may contain another sign language or unfamiliar content, **When** the evaluator lacks evidence to distinguish it, **Then** it reports unknown or insufficient evidence and may abstain.
4. **Given** an isolated-sign source label without a continuous-language reference, **When** the result is interpreted, **Then** the system preserves that source-label limitation and does not claim linguistic validity or continuous Libras identification from it alone.

### User Story 2 - Train and evaluate a genuine content-identification candidate (Priority: P1)

A researcher reuses the acquired Libras videos and eligible complementary examples to prepare an experimental candidate that separates Libras evidence from common gesture, non-sign, other-sign-language, and unknown cases where the available supervision supports those distinctions.

**Why this priority**: The current activity detector cannot answer whether a movement is Libras. The next model needs supervision and evaluation aligned with that question rather than further optimization of the existing activity-only output.

**Independent Test**: Reproduce an actual training run and infer on held-out signer/source groups. Preserve parentage and label reliability, report source-stratified confusion and abstention, and distinguish weak-label observations from results on independently reviewed references.

**Acceptance Scenarios**:

1. **Given** existing or newly authorized source examples, **When** a training inventory is prepared, **Then** every record retains source, label meaning, reliability, signer/source group, fingerprint, and partition.
2. **Given** labels that only indicate an isolated vocabulary item or a generic human action, **When** they are used for training, **Then** their supervision is marked preliminary or weak and is not upgraded to specialist confirmation.
3. **Given** parent videos and derived versions, **When** data are split, **Then** all derivatives remain with their parent group and no parent or exact duplicate crosses training, validation, and test partitions.
4. **Given** a test set without adequate independent human references, **When** performance is reported, **Then** expert-reference rates and scientific calibration are marked not estimable rather than inferred from weak labels.
5. **Given** a candidate model is trained, **When** it is delivered, **Then** weights, metadata, source lineage, software versions, inference contract, and experimental limitations are saved as a usable artifact without overwriting the existing activity model.

### User Story 3 - Assess live Android use (Priority: P2)

A developer evaluates whether the content-identification candidate can process camera frames on an Android device and present an understandable, conservative result during use.

**Why this priority**: A live application is a desired use, but its feasibility depends on real device performance and on whether the model can distinguish Libras from ordinary motion with evidence appropriate to that use.

**Independent Test**: On a named Android device, exercise a live or recorded camera stream through the candidate runtime and record the actual runtime, latency, frame throughput, memory use, dropped or skipped frames, and abstention behavior. If no device is available, leave device performance unmeasured and state the dependency.

**Acceptance Scenarios**:

1. **Given** an Android device and a compatible experimental artifact, **When** a camera stream is evaluated, **Then** the user can see whether the current window has Libras evidence, no detected Libras evidence, or insufficient evidence, with a clear experimental-status notice.
2. **Given** unstable camera input, occlusion, missing landmarks, or unsupported hardware, **When** the model cannot decide, **Then** the application reports insufficient evidence rather than asserting that the video is not Libras.
3. **Given** measured device performance, **When** feasibility is reported, **Then** the report names the device, runtime and test conditions and reports observed values without inventing a real-time acceptance threshold.
4. **Given** no representative device or scientific language-reference set is available, **When** the feature closes, **Then** those limits remain explicit and no production-ready or scientifically validated claim is made.

## Edge Cases

- Isolated vocabulary recordings are labeled as Libras source tasks but do not establish natural continuous Libras or general language identity.
- A person uses emphatic or conversational gestures, signs another language, fingerspells, or mixes signing with unrelated activity.
- A clip contains a signer only in part of the video, transitions, pauses, another person, a screen overlay, or a small/occluded signing region.
- A signer, camera, room, dataset, compression style, or recording setup appears in only one class and creates a source shortcut.
- A new signer or visual domain differs from all training data.
- Video orientation, frame rate, resolution, lighting, occlusion, or dropped frames impair evidence.
- A pretrained model or candidate dataset has a license, access condition, or redistribution term that does not permit the planned use.
- Model confidence is high but the class is outside the known training scope.
- Runtime conversion changes model outputs or makes feature-extractor assets unavailable on Android.
- A target device, camera permission, or Android runtime is unavailable for a live measurement.

## Requirements

### Functional Requirements

- **FR-001**: The system MUST distinguish the task of detecting sign-like activity from identifying evidence of Libras and from deciding whether a video is suitable for translation training.
- **FR-002**: The system MUST provide an experimental content-identification result for recorded video, including Libras evidence, no detected Libras evidence, other sign language when supported, unknown, and insufficient evidence as distinct outcomes.
- **FR-003**: The system MUST evolve the feature 014 temporal model lineage to add Libras-content evidence while preserving the existing activity-only checkpoint as a versioned baseline; the prior activity output MUST NOT be relabeled as Libras identification.
- **FR-004**: The system MUST reuse the existing 4,886 acquired V-LIBRASIL and MINDS-Libras videos without re-downloading or altering originals; existing labels remain preliminary positives for the task they document.
- **FR-005**: The system MUST distinguish real reviewed references, source-task labels, weak supervision, model predictions, deterministic video properties, and automated decisions in data and reports.
- **FR-006**: The system MUST preserve source, label semantics, reliability, signer/source group, exact fingerprint, partition, and provenance for each training, validation, test, and derived example.
- **FR-007**: Data splitting MUST keep each signer/source group and its derivatives in one partition and MUST prevent exact-duplicate leakage across partitions.
- **FR-008**: The training and evaluation pipeline MUST permit experimental use of available labels without implying they are human-reviewed ground truth; missing specialist references MUST limit claims but MUST NOT automatically block legitimate exploratory training.
- **FR-009**: The system MUST evaluate and report class-specific and source/domain-specific false positives, false negatives, precision, recall, confusion, coverage, abstention, and uncertainty with denominators and label reliability.
- **FR-010**: The system MUST evaluate generalization on held-out signer/source groups and identify cases that differ by source or visual domain; performance on the existing 20 isolated-sign classes alone MUST NOT satisfy content-identification criteria.
- **FR-011**: The system MUST keep calibration, operating thresholds, class weights, and any aggregate score explicitly pending scientific validation until supported by suitable independent evidence.
- **FR-012**: The system MUST support unknown or out-of-scope content and MUST abstain when measured evidence is insufficient; a lack of detected evidence MUST NOT be reported as proof that a video is not Libras.
- **FR-013**: Before any new dataset acquisition, the work MUST present its source, license/access terms, clip count, approximate size, and scientific use; no unapproved acquisition, cost, or additional terms may be accepted.
- **FR-014**: If an Android runtime prototype is feasible with available resources, it MUST process camera input without requiring the terminal CLI and MUST report conservative, understandable results in Brazilian Portuguese.
- **FR-015**: Android performance MUST be measured on a named device and runtime, including observed latency, throughput, and resource use; the system MUST NOT claim real-time suitability without measured evidence and an explicitly defined target.
- **FR-016**: The application MUST save an actually trained experimental new version of the existing temporal-model lineage, with weights, metadata, license/provenance, and a standalone inference interface in the project model artifact location, without replacing prior model artifacts.
- **FR-017**: The system MUST NOT implement sign translation, gloss generation, or translation-target generation.
- **FR-018**: The feature MUST use the current Python/uv application and existing hybrid Flat Architecture; Android-specific work MUST be isolated to the minimum needed to measure the stated use and MUST NOT restructure the Python application into a different architecture.

### Key Entities

- **Content Reference**: A video or interval label with provenance, label meaning, reviewer status, and evidence reliability.
- **Content Example**: A source or derived clip tied to a fingerprint, signer/source group, partition, and supervision type.
- **Content Prediction**: A model output for Libras, ordinary gesture/non-sign, another sign language, unknown, or insufficient evidence, with interval evidence and abstention reason.
- **Device Evaluation**: A repeatable Android device/runtime record containing model artifact hash, input conditions, latency, frame throughput, resource observations, and failures.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Every example used in training or evaluation has traceable source, label meaning, reliability, signer/source group, partition, and fingerprint; all exceptions have a recorded exclusion reason.
- **SC-002**: Every reported content-identification result is tied to a versioned trained artifact and includes the evidence source and uncertainty/abstention status.
- **SC-003**: Evaluation reports class-specific confusion, false-positive and false-negative counts, rates where estimable, denominators, and source/domain breakdowns on held-out groups.
- **SC-004**: No source-task-only result is presented as specialist-validated Libras identification, and no expert-reference rate is reported when independent references are unavailable.
- **SC-005**: The candidate is evaluated on videos and signer/source groups not used for model fitting or model selection, with all original/derived relationships kept within one partition.
- **SC-006**: The live feasibility report either contains measured Android device/runtime observations or explicitly states that device performance was not measured and why.
- **SC-007**: The evolved content-identification version and the prior feature 014 activity-only checkpoint remain versioned and loadable within one model lineage; neither activity evidence nor an unvalidated content prediction alone is represented as proof of gloss-free training suitability.

## Assumptions

- The existing 4,886 V-LIBRASIL and MINDS-Libras videos and feature 011–014 artifacts remain intact and reusable.
- Existing isolated-vocabulary annotations can support preliminary experiments but do not by themselves establish continuous Libras identification.
- HMDB51 labels remain weak action labels, not verified non-sign references.
- Exploratory training may proceed with available labels while all results retain their actual reliability level.
- New dataset downloads remain subject to the user’s existing acquisition authorization and license conditions.
- A suitable Android target device may not be available; if absent, the feature can report the missing measurement but cannot claim live-device readiness.
- This feature identifies evidence that content is Libras; it does not translate signing into text or determine dataset readiness by a score.
