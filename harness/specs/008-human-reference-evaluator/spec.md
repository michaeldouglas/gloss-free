# Feature Specification: Human Reference Intake for Readiness Evaluation

**Feature Branch**: `feature/008-human-reference-evaluator`  
**Created**: 2026-12-06  
**Status**: Draft  
**Input**: Prepare a versioned, auditable intake and structural validation path for specialist human reference annotations needed to train and scientifically evaluate the hybrid Libras dataset-readiness evaluator. Preserve the accepted Stage 3 content-validity protocol. This increment does not create annotations or train a model.

## User Scenarios & Testing

### User Story 1 — Validate an annotation exchange file (Priority: P1)

A researcher receives a versioned annotation exchange file and wants to know whether its records are structurally complete, refer to identified source videos and follow the agreed vocabulary before it can enter a research workflow.

**Why this priority**: A training/evaluation pipeline cannot treat arbitrary or malformed records as reference evidence.

**Independent Test**: Validate temporary JSONL files with valid and invalid records; confirm line-level findings, no source mutation, and no claim of scientific validity.

**Acceptance Scenarios**:

1. **Given** a structurally valid file, **When** it is validated, **Then** the tool reports structural validity and explicitly leaves expert approval and scientific validity unverified.
2. **Given** malformed, incomplete, duplicate, or unsupported records, **When** they are validated, **Then** the report identifies record/field errors without silently correcting labels or combining judgments.

### User Story 2 — Preserve independent human judgments and uncertainty (Priority: P1)

A specialist team needs each annotator's construct-specific decision, temporal interval, uncertainty and adjudication provenance preserved separately so that disagreement remains inspectable.

**Why this priority**: The accepted method requires human references and treats disagreement/uncertainty as evidence rather than noise to erase.

**Independent Test**: Provide multiple temporary judgments for the same video and construct; verify they remain separate and unresolved disagreement is not converted into a consensus label.

**Acceptance Scenarios**:

1. **Given** two different human judgments, **When** the file is validated, **Then** both remain intact and the report marks disagreement for expert resolution.
2. **Given** `UNKNOWN`, uncertainty, or unresolved adjudication, **When** the record is validated, **Then** no positive content label or training approval is inferred.

### User Story 3 — Keep human reference distinct from automatic output (Priority: P2)

A researcher needs to prevent a future model prediction from entering the gold-reference path and to understand which records can be considered by a separately approved study.

**Why this priority**: Predictions cannot validate themselves or replace independent reference annotation.

**Independent Test**: Submit records marked as model output and verify they are rejected from the human-reference set; verify a structurally valid human file still reports `EXPERT_REVIEW_REQUIRED` until an authorized review artifact exists.

**Acceptance Scenarios**:

1. **Given** an automatic prediction, **When** it is submitted as reference evidence, **Then** the validator excludes it and reports a typed `MODEL_OUTPUT_EXCLUDED` finding.
2. **Given** structurally valid human records, **When** they are validated, **Then** the output reports `EXPERT_REVIEW_REQUIRED` and does not claim gold status, training readiness, or scientific validation.

### Edge Cases

- Unknown schema/protocol versions, missing or duplicate record IDs, malformed JSONL lines, invalid hashes, and unsupported labels.
- A disagreement between annotators, a missing adjudication, or an adjudication that lacks reviewer/protocol provenance.
- Segment with negative, non-finite, zero-length, or reversed times; no declared video duration; duplicate/overlapping segments.
- A target text declared absent, unknown, or not applicable under different task requirements.
- A record with a model-generated label, prompt, confidence, or decision presented as human evidence.
- Personal identifiers or local paths in annotation notes. The validator does not inspect free-text note contents and does not echo notes; collection teams must review notes under their privacy protocol before transfer.
- Empty input, a partially written final line, unreadable input, output collision, or output under `data/raw/`.
- A schema-valid file with inadequate class coverage, annotator expertise, sample size, or independent signer groups; structural validation must not claim scientific adequacy.

## Requirements

### Functional Requirements

- **FR-001**: The tool MUST validate one explicitly selected annotation exchange file per invocation; it MUST NOT scan videos or datasets.
- **FR-002**: Each record MUST identify the schema/protocol version, evidence ID, source dataset/video key and declared source fingerprint without embedding video bytes or requiring media access.
- **FR-003**: Records MUST identify evidence kind; only `HUMAN_REFERENCE` may enter the reference-validation result. Model predictions MUST remain a separate evidence kind and MUST NOT be converted into references.
- **FR-004**: The contract MUST preserve separate construct judgments for sign activity, sign-language identity, domain relevance, task suitability, visual/perceptual judgments and text-target status using the accepted protocol's vocabularies where defined; the validator MUST NOT interpret an unapproved vocabulary.
- **FR-005**: The record MUST preserve annotator pseudonym, opaque qualification reference, protocol version, timestamp, optional confidence with its declared scale, uncertainty-note presence, and any adjudication provenance; it MUST NOT require direct personal identifiers. Free-text uncertainty notes are never echoed in validation reports.
- **FR-006**: Temporal judgments MUST preserve interval start/end values and the source-video timeline; structurally invalid intervals MUST be reported and MUST NOT be repaired silently.
- **FR-007**: Multiple independent judgments MUST remain distinct. Disagreement MUST be reported for human review; the tool MUST NOT vote, adjudicate, or synthesize a gold label.
- **FR-008**: Target-text semantics MUST remain task-conditional: proven absence where supervised translation requires a target is `FAIL`/requirement not met; unknown target existence is `INSUFFICIENT EVIDENCE`; a task proven not to require text is `NOT APPLICABLE`.
- **FR-009**: Every report MUST keep expert review `REQUIRED`; structural validation MUST NOT mark a package scientifically validated, gold, ready to train, or ready for deployment.
- **FR-010**: Validation output MUST be a derived report with record-level findings, structural status, provenance and interpretation limits; it MUST NOT emit a readiness score, weights, thresholds, global `GO`, or training/evaluation split.
- **FR-011**: The command MUST read only the supplied annotation file and MUST NOT open video files, modify raw data, manifests/fingerprints, Stage 1/2 artifacts, canonical EDA, or existing datasets.
- **FR-012**: The output MUST be written atomically to an explicit or documented derived location outside `data/raw/`, without overwriting inputs or existing reports.
- **FR-013**: The Portuguese CLI MUST distinguish structural errors, unresolved human disagreement, expert-review requirement, and scientific-validation status.
- **FR-014**: Behavioral tests MUST use temporary annotation files and no network, real dataset videos, model, GPU, or annotation fabrication.
- **FR-015**: This feature MUST NOT train, calibrate, infer with, or evaluate a readiness model; those steps require an expert-approved reference set and an approved statistical protocol.
- **FR-016**: Human annotation intake MUST NOT imply that every future video requires manual review; a later automated evaluator may act only within limits demonstrated by independent scientific evaluation and must abstain outside them.

### Key Entities

- **Reference Record**: One human judgment for one source video and one construct, with protocol and annotator provenance.
- **Source Video Reference**: Dataset/video key and declared fingerprint; it locates a video without embedding it or asserting that the fingerprint has been independently verified.
- **Temporal Segment**: Optional interval in the original video's timeline, nested under its source video and construct judgment.
- **Adjudication Record**: Human resolution event with reviewer pseudonym, protocol, rationale and links to the judgments considered; never generated automatically.
- **Validation Report**: Structural findings and limits for one exchange file, not a scientific readiness assessment.

## Success Criteria

### Measurable Outcomes

- **SC-001**: 100% of valid fixture records retain safe record IDs, construct judgments, source/protocol provenance and segment references in the structural report; raw free-text notes and model predictions are not echoed.
- **SC-002**: 0 invalid fixture records, unsupported evidence kinds, duplicate IDs or invalid intervals are accepted; no label is silently corrected.
- **SC-003**: Conflicting judgments remain separately represented; a linked human adjudication changes only the structural annotation status and never removes the disagreement from the report or claims scientific resolution.
- **SC-004**: 0 records marked `MODEL_PREDICTION` enter the human-reference count, regardless of confidence or label.
- **SC-005**: 100% of structurally valid packages are reported as `EXPERT_REVIEW_REQUIRED` and none is declared gold or scientifically validated.
- **SC-006**: Input SHA-256 is identical before and after validation; 0 files are written under `data/raw/`, the source video path, or canonical Stage 1/2 locations.
- **SC-007**: 100% of feature tests run offline through `uv` with temporary fixtures; 0 videos, dataset analyses, model inferences, training runs, splits or scores are produced.

## Assumptions

- The construct vocabulary and task-dependent target semantics already accepted in `specs/005-gloss-free-dataset-readiness/content-validity-protocol.md` and `contracts/readiness-contract.md` remain authoritative.
- Specialist annotators and an expert reviewer will define/approve the annotation manual, confidence scale, adjudication protocol, sampling plan, and acceptable study criteria before collecting or certifying reference data.
- The current feature can validate declared structure and provenance fields but cannot prove that a declared video hash is correct without accessing the media; such verification is explicitly outside this increment.
- The existing corpora's isolated-sign labels are not continuous translation references and cannot be recast as gold labels for gloss-free suitability.
- New data downloads, external spending, video modification, training, and scientific claims remain subject to the active global goal's constraints.

