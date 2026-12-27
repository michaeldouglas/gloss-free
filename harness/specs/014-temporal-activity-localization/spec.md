# Feature Specification: Temporal Sign Activity Evidence

**Feature Branch**: feature/014-temporal-activity-localization  
**Created**: 2026-12-08  
**Status**: Draft  
**Input**: Continue the global Libras dataset-readiness goal by adding experimentally trained temporal activity evidence to the hybrid evaluator, using only the already acquired Libras and HMDB51 data until a separately authorized acquisition is available.

## Scope

Extend the video-level experimental detector with time-localized candidate evidence for visible signing activity and ordinary human motion. Use the existing V-LIBRASIL and MINDS-Libras records as preliminary positive sources and the selected HMDB51 action records as weak negative candidates. Preserve the original labels and source-specific reliability. Create explicitly synthetic mixed-video derivatives from parents already assigned to the same train, validation, or test partition. Train and evaluate a temporal candidate against the frozen feature 011 model. The work does not identify Libras, validate linguistic content, validate target text, approve translation readiness, set operational thresholds, or compute a readiness score.

No external data is acquired by this feature. If a future run adds a separately authorized corpus with temporal annotations, its license and split contract must be recorded before use.

## User Scenarios & Testing

### User Story 1 - Inspect candidate activity over time (Priority: P1)

A researcher submits one video through the existing Portuguese CLI and receives ordered intervals containing candidate activity evidence, temporal coverage, model provenance, label reliability, uncertainty and limitations.

**Why this priority**: Whole-video summaries hide irrelevant or inactive sections and cannot identify where a video contains candidate activity.

**Independent Test**: Run a deterministic temporal sequence fixture with known interval offsets. Verify timestamp order, interval bounds, evidence provenance, explicit uncertainty at unsupported regions and no inference of Libras identity or readiness.

**Acceptance Scenarios**:

1. **Given** a readable video with enough sampled pose/hand evidence, **When** temporal assessment runs, **Then** it emits ordered candidate intervals with start/end times and model status.
2. **Given** a missing or low-coverage temporal sequence, **When** assessment runs, **Then** the affected interval is marked insufficient or abstained and no activity label is fabricated.
3. **Given** candidate activity is present but language identity, linguistic validity or translation target is unknown, **When** the hybrid assessment is composed, **Then** the video is never accepted for gloss-free translation readiness.

### User Story 2 - Train from weakly labeled videos and controlled mixtures (Priority: P1)

A researcher trains a temporal candidate from the existing source inventory and controlled synthetic mixtures whose component videos all belong to one frozen partition.

**Why this priority**: The available positive and negative labels are incomplete but can support a bounded experimental model if their reliability and parentage remain explicit.

**Independent Test**: Use tiny synthetic feature sequences and parent manifests to verify training-only fitting, reliability-aware weak labels, segment-parent offsets, boundary-crossing uncertainty, partition containment, exact-fingerprint separation and immutable parent sources.

**Acceptance Scenarios**:

1. **Given** a preliminary-positive Libras video or a weak-negative HMDB candidate, **When** its temporal windows are prepared, **Then** supervision is recorded as inherited weak video-level evidence rather than verified frame-level truth.
2. **Given** a synthetic mixture, **When** parent segments are assembled, **Then** the manifest records each parent's fingerprint, source label, reliability, partition, output offset and transformation; a segment crossing a splice is marked MIXED_OR_UNCERTAIN.
3. **Given** two parents from different partitions or a parent whose provenance is missing, **When** a derivative is requested, **Then** the run rejects that derivative.
4. **Given** training, validation or test evaluation, **When** derivatives are generated, **Then** each derivative stays in the partition of all its parents and no parent fingerprint is reused across fitting and held-out partitions.

### User Story 3 - Evaluate and use the temporal candidate (Priority: P2)

A researcher compares the new temporal candidate with the frozen video-level baseline, reviews reliability-stratified temporal diagnostics and runs the candidate through the existing Portuguese validation flow.

**Why this priority**: A temporal model is useful only if its observed gains and errors are measured against held-out groups and its output does not overstate what weak or synthetic labels establish.

**Independent Test**: Execute the recorded experiment on frozen inputs, verify saved predictions and metrics against the run manifest, load the saved weights through the CLI, and confirm the baseline artifact is byte-identical.

**Acceptance Scenarios**:

1. **Given** held-out weak-labeled originals and synthetic mixtures, **When** predictions are evaluated, **Then** results report separate counts for preliminary positives, weak HMDB candidates, synthetic segments and unavailable evidence.
2. **Given** temporal boundaries inherited from synthetic parent construction, **When** interval agreement is measured, **Then** it is explicitly identified as agreement with synthetic construction boundaries, not gold sign boundaries.
3. **Given** model confidence or abstention diagnostics, **When** results are reported, **Then** calibration, operating thresholds, false-positive and false-negative rates against expert references remain unvalidated unless independently reviewed labels exist.
4. **Given** the existing libras modelo validar --video or --pasta command, **When** the temporal candidate is selected, **Then** its evidence is integrated without changing task-profile, human-reference, target-text or four-state decision semantics.

## Edge Cases

- Missing source videos or fingerprint mismatch against the canonical inventory.
- Duplicate parents, duplicate content, or parent overlap across partitions.
- Different frame rates, codecs, durations, image sizes, time bases or rotation metadata at a synthetic splice.
- Windows spanning a splice, short gaps, pose loss, frame decode failure, or variable-length sequences.
- A weak-labeled positive video contains periods without visible signing, or an HMDB action contains signing-like or communicative motion.
- A temporal model assigns high activity to a synthetic segment boundary or a source-specific camera artifact.
- A test partition or signer group lacks a required label class.
- Calibration or abstention metrics cannot be estimated because reference labels are absent.
- Optional external dataset acquisition has not been explicitly authorized.

## Requirements

### Functional Requirements

- **FR-001**: Preserve the feature 011 baseline and all canonical source videos, manifests, fingerprints, annotations and prior experiment outputs.
- **FR-002**: Reuse the frozen feature 011 source inventory and partition assignments; do not create new random partitions or use test data for model selection.
- **FR-003**: Preserve source dataset, source label, signer/group, partition, supervision role and evidence reliability for every parent and derived example.
- **FR-004**: Extract and retain ordered temporal features with source timestamps rather than reducing the sequence to video-level summary statistics alone.
- **FR-005**: Train an actual temporal candidate using the available preliminary video-level labels as weak supervision; never convert them into verified frame-level labels.
- **FR-006**: Permit controlled synthetic mixtures only from parent videos in the same frozen partition; record source fingerprints, source intervals, output offsets, encoding parameters, tool versions and derivative hashes.
- **FR-007**: Mark splice-crossing windows and intervals with uncertain/mixed supervision and exclude them from single-class supervised metrics.
- **FR-008**: Report video-level and temporal/interval diagnostics separately, with denominators and label reliability. Synthetic construction boundary agreement must not be described as gold linguistic or signing boundaries.
- **FR-009**: Measure exploratory confidence and coverage/abstention behavior without introducing a validated calibration claim, operational threshold or arbitrary acceptance score.
- **FR-010**: Report weak-label false-positive/false-negative counts only as source-label-conditional observations. Do not claim expert-reference rates without independent reviewed references.
- **FR-011**: Save a distinct trained checkpoint, metadata/model card, training lineage, inference contract, hashes, predictions and run manifest under the existing application model and processed-data locations; never overwrite the baseline.
- **FR-012**: Integrate temporal intervals as one evidence component in the existing Portuguese CLI and readiness composer. Activity evidence alone must never identify Libras or establish gloss-free suitability.
- **FR-013**: Keep outputs explicit about the distinction between sign-like activity detection, language identification, content validity and supervised translation-target quality.
- **FR-014**: Use the existing Python/uv toolchain and flat hybrid architecture. Keep application implementation/tests under app/ and Spec Kit artifacts under harness/specs/.
- **FR-015**: Do not download new datasets, alter raw videos, train a translation model, set scientific thresholds, calculate a dataset readiness score, or claim definitive scientific validation in this feature.
- **FR-016**: Package the temporal candidate as a complete Hugging Face model repo with a Python `from_pretrained`/video/folder inference API that does not require the Typer CLI. Include weights, metadata, feature-extractor assets, minimal SDK source and dependency instructions; never include raw videos or credentials. Preserve the experimental status and require a recorded, evidence-backed license review before publication.

### Key Entities

- **Temporal Feature Sequence**: Ordered per-frame or per-window pose/hand evidence with source timestamps, visibility and missing-evidence markers.
- **Parent Video Record**: Frozen fingerprint, source, source label, reliability, signer/source group and partition.
- **Synthetic Segment Manifest**: Parent records, source intervals, output offsets, splice locations, encoding parameters, derivative fingerprint and uncertainty spans.
- **Temporal Prediction**: Predicted interval, activity evidence, model/version, confidence status and abstention reason.
- **Temporal Experiment Run**: Input hashes, split lineage, model configuration, training/evaluation rows, metrics, artifacts, software versions and interpretation limits.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Every selected source and derived example is accounted for by source, supervision reliability, signer/source group and frozen partition.
- **SC-002**: Every successful assessment reports temporally ordered intervals within the measured video duration, while missing evidence remains explicitly unreported as activity.
- **SC-003**: Every held-out row appears exactly once in the evaluation accounting or has a recorded exclusion reason.
- **SC-004**: Video-level outcomes, temporal outcomes, weak-label errors and synthetic-boundary agreement are reported separately with their denominators.
- **SC-005**: The report marks expert-reference false-positive/false-negative rates and scientific calibration as not estimable when independent reviewed labels are unavailable.
- **SC-006**: Parent media remains byte-identical, and no derivative combines parents from different frozen partitions.
- **SC-007**: Activity evidence alone never produces an ACEITO readiness decision or a claim of Libras identity or gloss-free suitability.
- **SC-008**: A downloaded Hub snapshot loads through the standalone Python API, verifies model and MediaPipe asset hashes, and returns temporal evidence for one video or a folder without invoking the CLI.
## Assumptions

- The canonical feature 011 inventory, group assignments, extracted HMDB archive and existing Libras source files remain available and unchanged.
- The frozen video-level baseline remains the comparison reference.
- Video-level source annotations support only weak temporal supervision; all window-level labels derived from them retain that limitation.
- Synthetic mixtures test controlled compositional behavior and do not replace real negative or mixed-domain videos.
- Additional temporal reference data such as IPN Hand may strengthen future evaluation, but is outside this feature until separately authorized.
- The final readiness evaluator continues to require task-specific text-target evidence and independent scientific validation beyond activity detection.

