# Research: Human Reference Intake

## Scope

This is design research against the project's already accepted Stage 3 method. It does not introduce a new annotation taxonomy, sample-size claim, agreement threshold, confidence scale, or model-performance expectation.

## Existing authoritative project evidence

- `specs/005-gloss-free-dataset-readiness/content-validity-protocol.md` defines separate constructs for sign activity, language identity, domain relevance and gloss-free task suitability; requires temporal evidence where needed; distinguishes annotation reference from automatic predictions; and leaves sample size, confidence scales and thresholds unvalidated.
- `specs/005-gloss-free-dataset-readiness/experimental-validation-protocol.md` requires expert annotation, independent judgments, uncertainty, adjudication, signer-grouped evaluation and a test set kept out of selection. It explicitly says not to train/evaluate the linguistic component without suitable human reference.
- `specs/005-gloss-free-dataset-readiness/contracts/readiness-contract.md` defines task-conditional target semantics and no-score/no-threshold constraints.
- `specs/006-hybrid-readiness-validator/` and `specs/007-visual-video-evidence/` establish the existing Python CLI, `uv` workflow, single-input safety and evidence-status language.

## Design decisions

1. Store one human judgment per record and construct so annotators and disagreements remain separate.
2. Store model output only as a separately typed non-reference evidence kind; reject it from the human-reference package.
3. Validate structure, IDs, field-level provenance and interval shape only. Do not assert that an annotation is correct, gold, representative or sufficient for training.
4. Keep adjudication as an explicit human event; no voting or automatic consensus.
5. Preserve confidence only together with its declared scale identifier. Do not compare or aggregate incompatible scales.
6. Treat declared source fingerprints as claims until independently checked against source media; this feature does not open video files.
7. Keep expert sign-off separate from structural validation. This validator always reports expert review as required and accepts no sign-off input; schema validity never unlocks model training.
8. Do not set required sample counts, class proportions, agreement thresholds, confidence cutoffs, or study pass criteria. Those depend on expert-approved protocol and statistical design.

## External literature

No additional literature claim is needed to specify structural intake. The feature inherits the references and bounded interpretation already documented in the approved Stage 3 protocol and research file. Any future claim about annotation agreement, gold validity, sample size, or model performance must be supported by primary scientific sources and expert review before it enters the protocol.

## Privacy boundary

The exchange contract uses pseudonymous/opaque annotator and qualification references. Derived diagnostics do not copy free-text notes or arbitrary submitted values. The validator rejects prohibited fields and path characters in identifier slots; it does not inspect free-text annotation notes for identifying information and never copies those notes to output. Collection and sharing of such notes therefore remains subject to specialist/institutional privacy review, and the current contract does not require notes for structural validation.
