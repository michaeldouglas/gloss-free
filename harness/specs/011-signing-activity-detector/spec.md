# Feature Specification: Signing Activity and Content Confounder Detector

**Feature Branch**: `feature/009-isolated-sign-classifier`
**Created**: 2026-12-06
**Status**: Complete
**Input**: User authorization to acquire the official HMDB51 original archive and train the first experimental sign-activity/content-confounder detector for the Libras dataset-readiness goal.

## Scope

Train and evaluate one first experimental detector for visible sign-language activity. Reuse the existing 4,886 V-LIBRASIL and MINDS-Libras videos as preliminary positive sources, preserving their original labels and provenance. Acquire only `hmdb51_org.rar` from the public Serre Lab Hugging Face repository at a pinned revision. HMDB51 action labels remain source labels and, when selected for training, are explicitly weak negative candidates; they are not proof that a clip contains no signing.

Use pretrained MediaPipe pose and hand task bundles as general landmark extractors, then train a video-level classifier on the locally available preliminary positive and weak HMDB candidate labels. The published DGS sign-activity checkpoint was reviewed but is not used pending clarification of its Public DGS Corpus terms for this non-linguistic-research task. Pose/hand inputs reduce reliance on background and color, but do not eliminate source/camera shortcuts. The model detects activity only. It does not identify Libras, judge linguistic validity, assess text targets, or approve gloss-free translation readiness.

No original video may be changed. No unrelated experiments, translation model, readiness score, or scientifically validated threshold are in scope.

## User Scenarios & Testing

### User Story 1 — Prepare traceable positive and negative-candidate examples (Priority: P1)

A researcher needs a reproducible training inventory that joins the existing positive-source annotations with HMDB51 while preserving how each label was obtained.

**Why this priority**: Training is not interpretable unless source labels, weak supervision, review state, provenance, and split assignment remain distinguishable per source video.

**Independent Test**: Build inventories from manifests and the acquired HMDB archive; verify all source IDs are unique within their source, the source annotations are preserved, HMDB labels remain action labels, and only explicitly selected records carry a `WEAK_NEGATIVE_CANDIDATE` training role.

**Acceptance Scenarios**:

1. **Given** the two canonical manifests, **When** the training inventory is assembled, **Then** all 4,886 existing videos are represented with their original dataset, label, signer/group and fingerprint provenance, without modifying raw files.
2. **Given** HMDB51 labels, **When** records are mapped for training, **Then** the original action category remains present, the training role is separately marked weak, and no HMDB record is described as a verified non-signing example without review evidence.
3. **Given** duplicate content, signer overlap, or malformed metadata, **When** split assignment is built, **Then** all related records stay in one partition or are excluded with a recorded reason.

### User Story 2 — Train an experimental activity detector from pretrained landmark features (Priority: P1)

A researcher needs an executable activity detector adapted from a suitable pre-trained sign-activity model, trained on the local preliminary positives and the explicitly weak HMDB candidate pool.

**Independent Test**: Reproduce the pinned train/validation/test partition, run the recorded pose-extraction and video-level classifier training commands, and load the saved artifact to obtain per-video activity probabilities and evidence status for held-out videos. Temporal localization is not claimed because the available labels are video-level.

**Acceptance Scenarios**:

1. **Given** the approved MediaPipe landmark feature contract, **When** training runs, **Then** feature-extractor asset hashes, classifier hyperparameters, data revision, seeds, group assignments, software versions, and trained artifact hashes are recorded.
2. **Given** train, validation, and test inventories, **When** training executes, **Then** signer/source groups and exact or near-duplicate videos do not cross partitions, and only training data updates weights.
3. **Given** weakly labeled HMDB candidates, **When** evaluation runs, **Then** performance is stratified by label reliability and source; weak-label errors are never reported as expert-validated false-positive or false-negative rates.

### User Story 3 — Inspect predictions and abstention in Portuguese (Priority: P2)

A researcher needs to run the detector on one video or a folder and see activity evidence, known source/task limits, and an abstention when the available input is outside the demonstrated scope.

**Independent Test**: Run the Portuguese CLI on a held-out video and a folder fixture; check stable structured output, model provenance, per-video predictions, processing failures, and abstention reasons.

**Acceptance Scenarios**:

1. **Given** a readable video with extractable pose evidence, **When** the command runs, **Then** it reports experimental signing-activity predictions and evidence provenance without claiming Libras identity or gloss-free suitability.
2. **Given** insufficient landmarks, unsupported video, missing model, or out-of-distribution pose evidence, **When** inference runs, **Then** it reports `EVIDÊNCIAS INSUFICIENTES` or a scoped abstention reason instead of forcing an activity label.
3. **Given** weak labels in held-out HMDB clips, **When** evaluation summarizes errors and coverage, **Then** it explicitly states the weak-label status and that specialist human references remain unavailable.

## Edge Cases

- HF revision, file size, or SHA-256 differs from the approved source; repository becomes gated or requires additional terms.
- Archive extraction fails, contains missing/extra classes, duplicate videos, traversal paths, or files that do not match the inventory.
- Existing manifests or source videos differ from their canonical fingerprints or file metadata.
- HMDB source action is a hand/arm movement or communicative action that could contain signing; preserve it as ambiguous/weak and do not silently promote it to a verified negative.
- A person is too small, occluded, or outside frame; landmark failure is insufficient evidence, not a negative label.
- The restricted DGS checkpoint remains unused pending permission clarification; MediaPipe asset or video decoding failures are reported as extraction limitations.
- A signer, source video, duplicate, or derivative appears across partitions.
- Weak labels disagree with reviewed or expert references; retain both, report disagreement, and do not overwrite source labels.
- The validation set contains too few groups for calibrated abstention; report coverage/error curves as exploratory and avoid a production cutoff.
- Frame-level model output is emitted although only video-level labels exist; mark temporal localization as unvalidated.

## Requirements

### Functional Requirements

- **FR-001**: Acquire only `hmdb51_org.rar` from `Serrelab/hmdb51`, pinned to repository revision `1f1e6df3fccdfe34a230e60c00a799b82905b35f`; verify the approved byte size and SHA-256 before accepting it. Do not retrieve the stabilized archive or split archive unless separately necessary and documented.
- **FR-002**: Record repository, revision, path, license statement, size, SHA-256, download time, and acquisition status. The acquisition must stop if costs, gating, additional terms, or a license discrepancy appears.
- **FR-003**: Keep the original archive and extracted source videos under a separate HMDB51 directory; never write into or replace V-LIBRASIL, MINDS-Libras, their manifests, canonical results, or model artifacts.
- **FR-004**: Represent original dataset labels, weak training roles, researcher review, and specialist reference status in separate fields. Empty review/reference evidence must remain explicit.
- **FR-005**: Use the existing 4,886 videos as preliminary positive evidence only within their recorded vocabulary/isolated-example annotation scope; preserve original annotations and source-specific identity groups.
- **FR-006**: Select HMDB videos as negative candidates using an explicit, versioned class-selection rule. Every selected example must retain its original HMDB action label and `WEAK_NEGATIVE_CANDIDATE` status. Do not automatically label all HMDB videos as verified negatives.
- **FR-007**: Use the official pretrained MediaPipe pose/hand task assets as feature extractors. The DGS sign-activity checkpoint may be used only after verifying the checkpoint license and that its Public DGS Corpus terms permit this task; until then, retain it unused and record the permission dependency.
- **FR-008**: Use temporal pose/hand evidence as the classifier input, retain landmark visibility/confidence and extraction failures, and avoid raw background/color cues as predictors. The first experiment may output video-level decisions only where temporal reference labels are unavailable.
- **FR-009**: Create deterministic train/validation/test assignments grouped by signer and source video where available; keep duplicates, derivatives, and windows from one source in one partition. Retain canonical feature009/010 folds and artifacts unchanged.
- **FR-010**: Train the detector and save its actual inference weights, model card/metadata, input contract, dataset lineage, license notices, and hashes under `app/model/`.
- **FR-011**: Run video-level inference on source groups excluded from classifier fitting. Report metrics separately for preliminary positives, HMDB weak candidates, any researcher-reviewed examples, and any specialist reference subset. Use `false positive/false negative` only with the corresponding label-reliability qualifier; do not claim expert-validated rates where none exist.
- **FR-012**: Investigate abstention using held-out validation evidence. Report coverage versus error by source and label status; do not call an operating point scientifically validated without independent references.
- **FR-013**: Integrate an experimental Portuguese CLI path for a single video and a folder that emits evidence, limitations, failures, and abstention status. It must distinguish activity detection from Libras identification and translation-readiness decisions.
- **FR-014**: Preserve the existing flat hybrid app layout, use `uv` for Python, and keep tests deterministic and independent of external data download by default.
- **FR-015**: Do not implement translation, a readiness score, automatic gloss-free approval, or claims of final scientific validity.

### Key Entities

- **Acquired HMDB Asset**: approved archive, repository revision, file path, license statement, size/hash, retrieval time, and extraction status.
- **Video Example**: source dataset, original identifier/path, source label, signer/source group, fingerprint, technical metadata, and raw-data reference.
- **Supervision Evidence**: original label, model-training role, reliability status, reviewer/reference authority, reviewed intervals and disagreements.
- **Partition Assignment**: deterministic train/validation/test partition, grouping key, split algorithm/version, and exclusion reason.
- **Pose Sequence**: sample-indexed body/hand landmarks with derived 10 FPS timestamps, confidence/visibility, extractor asset versions, and extraction status.
- **Detector Checkpoint**: architecture, initialization source/license, training run, weights, input/output contract, and artifact hashes.
- **Prediction Record**: source/window, activity probability, abstention status/reason, evidence status, and model version.

## Success Criteria

### Measurable Outcomes

- **SC-001**: The verified acquisition inventory contains exactly the approved HMDB archive; its revision, size, and SHA-256 match the pinned Hugging Face metadata, and no other HMDB archive is downloaded.
- **SC-002**: A machine-readable inventory represents the 4,886 existing positive-source videos and every HMDB clip actually present in the acquired archive, retaining original labels and distinct reliability status; it records the difference between the 6,766 extracted clips and the official 6,849-clip corpus claim without inventing identifiers for missing clips.
- **SC-003**: Train/validation/test manifests are deterministic and show no signer/source-video/duplicate-group overlap; the split report records per-source and per-label-status populations.
- **SC-004**: A trained activity-detector checkpoint with actual weights is saved in `app/model/` and successfully loaded by the Portuguese inference path.
- **SC-005**: Held-out inference completes for the defined test partition; reported weak-label errors can be recomputed from saved prediction rows and are never presented as expert-validated FPR/FNR.
- **SC-006**: Abstention coverage and conditional error are measured on held-out validation/test cohorts by source and label reliability, without asserting a scientifically validated cutoff.
- **SC-007**: Original source manifests, videos, prior feature009/010 models and canonical run artifacts remain unchanged.
- **SC-008**: Automated tests, CLI checks, and the Spec Kit/harness verification pass for the changed behavior.

## Assumptions

- The official Serre Lab/Hugging Face listing of CC BY 4.0 applies to the requested HMDB51 archive; the verified repository revision remains public and non-gated at acquisition time.
- Existing positive labels indicate curated isolated sign examples, but are not expert references for continuous Libras activity or linguistic adequacy.
- HMDB action labels support weak negative candidate selection only; many classes may include gesture-like motion or incidental signing.
- MediaPipe pose/hand landmarks are pretrained general features; their usefulness for distinguishing signing from weakly labeled confounders is a hypothesis to test. The DGS checkpoint remains unused pending corpus permission.
- Video-level supervision does not establish accurate temporal boundaries; no temporal localization claim is accepted in this feature.
- Researcher review is not equivalent to specialist sign-language adjudication; no expert subset is assumed to exist.
