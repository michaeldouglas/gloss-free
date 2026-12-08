# Feature Specification: Hybrid Gloss-Free Readiness Evidence Integration

**Feature Branch**: `feature/013-hybrid-readiness-integration`  
**Created**: 2026-12-08  
**Status**: Draft  
**Input**: Integrate the existing technical preflight, candidate visual observations, experimental activity detector, and human-reference exchange into Portuguese per-video and folder readiness assessments.

## User Scenarios & Testing

### User Story 1 - Inspect one video (Priority: P1)

A researcher assesses one video and receives technical observations, optional candidate visual measurements, experimental signing-activity evidence, task context, and a conservative decision.

**Why this priority**: These signals currently live in separate services; combining them avoids treating activity detection as Libras identification or task suitability.

**Independent Test**: Use deterministic fakes for video tools and model inference. Check evidence provenance, decision rationale, limitations, and no score.

**Acceptance Scenarios**:

1. **Given** a readable video, **When** assessed, **Then** available evidence is combined and model predictions remain experimental and uncalibrated.
2. **Given** activity is detected but Libras identity or target text is unknown, **When** assessed, **Then** the result is insufficient or requires review and is never accepted.
3. **Given** ffmpeg or ffprobe is unavailable, **When** assessed, **Then** those observations are unavailable without suppressing other evidence or fabricating values.

### User Story 2 - Inspect a folder (Priority: P1)

A researcher receives one independent assessment per supported video and a descriptive count summary.

**Why this priority**: Dataset summaries must preserve per-video differences and failures.

**Independent Test**: Assess a temporary folder through fakes; verify sorted output, one result per video, no cross-video evidence joining, and unchanged source bytes.

**Acceptance Scenarios**:

1. Every supported video receives one record, including item-level failures.
2. Failure on one item does not prevent later videos from being processed.
3. Existing outputs and paths beneath raw data are rejected without modification.

### User Story 3 - Apply task and annotation semantics (Priority: P2)

A researcher supplies a declared task profile and optional reference exchange to distinguish target absent, unknown, and not applicable.

**Why this priority**: Libras presence alone does not establish suitability for supervised gloss-free translation.

**Independent Test**: Supply fixtures for PRESENT, ABSENT, UNKNOWN, and NOT_APPLICABLE target evidence and verify task-conditional outcomes.

**Acceptance Scenarios**:

1. Reviewed proof of missing target in a task requiring supervised translation fails that requirement.
2. Unknown target status remains insufficient evidence.
3. A proven task not requiring text marks it NOT_APPLICABLE and cannot approve a translation task.
4. Structural annotation validity remains distinct from expert review and scientific validity.

## Edge Cases

- Missing or invalid profile; conflicting target records; unreviewed annotation claims.
- Missing/mismatched model artifact; abstention or unavailable pose; uncalibrated probability.
- Missing ffmpeg/ffprobe; empty folder; corrupt video; mixed successes and failures.
- Activity is present but language, continuity, domain, target, or linguistic quality is unknown.

## Requirements

### Functional Requirements

- **FR-001**: Combine existing technical, optional visual, activity, task-profile, and reference-validation evidence without changing their individual contracts.
- **FR-002**: Keep signing activity, Libras identity, and gloss-free task suitability separate.
- **FR-003**: Preserve evidence source, method/version, reliability, and interval when available; weak HMDB and preliminary Libras labels stay qualified.
- **FR-004**: Use exactly ACCEPTED, REVIEW_REQUIRED, REJECTED, or INSUFFICIENT_EVIDENCE, rendered as ACEITO, REVISÃO NECESSÁRIA, REJEITADO, or EVIDÊNCIAS INSUFICIENTES.
- **FR-005**: For supervised text tasks, reviewed target absence fails; unknown stays insufficient; a proven non-text task is NOT_APPLICABLE.
- **FR-006**: Model output, filename, metadata, or a structurally valid annotation file alone cannot prove Libras identity, linguistic validity, target correctness, or readiness.
- **FR-007**: The current experimental model cannot produce ACCEPTED. Required unknown or unsupported constructs prevent acceptance.
- **FR-008**: Unavailable/conflicting evidence or a need for linguistic judgment triggers review or insufficient evidence; uncalibrated probabilities receive no cutoff.
- **FR-009**: Folder output is deterministically ordered, isolates each video's evidence, reports per-item failures, and has no dataset-level verdict.
- **FR-010**: Versioned Portuguese output explains each decision with evidence, limitations, and recommendations; no score, weights, or unvalidated thresholds.
- **FR-011**: Video/profile inputs are read-only; derived output is outside data/raw and never overwrites existing files.
- **FR-012**: Reuse the Python CLI and flat hybrid architecture; application source/tests remain under app/, use uv, and add no unjustified dependency.

### Key Entities

- **Task Profile**: Declared task and required constructs, marked unverified.
- **Video Evidence Bundle**: Fingerprinted source and its technical, visual, model, profile, and reference claims.
- **Readiness Decision**: State, rule, evidence, limitations, and recommendations.
- **Folder Assessment**: Ordered video results and descriptive counts, with no aggregate readiness verdict.

## Success Criteria

- **SC-001**: Every supported folder video appears exactly once, including failures.
- **SC-002**: Every decision cites its evidence, reliability, limits, and next action.
- **SC-003**: Tests cover all four states and all three task-conditional target semantics.
- **SC-004**: The experimental detector alone never produces ACEITO; unknown language identity or required target cannot be accepted.
- **SC-005**: Tests prove source bytes stay unchanged and output cannot overwrite existing/raw files.
- **SC-006**: Output contains no score, invented weights, or unvalidated confidence threshold.

## Assumptions

- Features 006–008 provide technical, candidate visual, and annotation-reference contracts; features 011–012 provide the activity model and generalization audit.
- The activity model remains EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED.
- Human annotation is needed for scientific validation, but future runtime review need not be mandatory for every video after independent validation.
- This increment requires no new data, splits, training, or translation model.
- Current artifacts may produce no ACEITO decisions.
