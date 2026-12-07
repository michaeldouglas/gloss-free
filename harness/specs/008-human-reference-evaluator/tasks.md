# Tasks: Human Reference Intake for Readiness Evaluation

**Input**: Design documents from `/specs/008-human-reference-evaluator/`

**Prerequisites**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/reference-annotation.jsonl.md`, `quickstart.md`.

**Tests**: Required by the project constitution. Use temporary JSONL inputs and deterministic tests through `uv` from `app/`; never open corpus videos or contact a network service.

**Organization**: Tasks are dependency ordered and grouped by the three user stories. No task trains or evaluates a readiness model.

## Phase 1: Contract tests and shared foundation

**Purpose**: Freeze record-level structural rules before implementation.

- [x] T001 Add contract tests for schema version, required source/protocol/annotator fields, construct vocabulary and target-text states in `app/dataset/tests/test_annotation_reference.py`.
- [x] T002 Add parser tests for JSONL line numbering, malformed records, duplicate evidence IDs, and invalid fingerprints/timestamps in `app/dataset/tests/test_annotation_reference.py`.
- [x] T003 Define typed reference-record and validation-report structures in `app/dataset/src/libras_translation/annotation_reference.py`; preserve source declarations as unverified claims.

## Phase 2: User Story 1 — Validate a specialist reference exchange (Priority: P1)

**Goal**: Determine structural validity for one supplied exchange file without reading source video or claiming annotation validity.

**Independent Test**: Validate temporary valid/invalid JSONL records and verify field-level findings, unchanged input hash, and no output under raw data.

### Tests for User Story 1

- [x] T004 [US1] Test allowed/required fields, unknown fields, malformed line reporting, unsupported values, partial diagnostics, input immutability, atomic output and no-overwrite/raw-path safety in `app/dataset/tests/test_annotation_reference.py`.
- [x] T005 [US1] Test finite non-negative interval ordering, optional confidence-scale pairing, and target status semantics in `app/dataset/tests/test_annotation_reference.py`.

### Implementation for User Story 1

- [x] T006 [US1] Implement single-file JSONL parsing and record/field structural validation in `app/dataset/src/libras_translation/annotation_reference.py`.
- [x] T007 [US1] Implement task-conditional target semantics: required supervised target with proven absence is failed; unknown is insufficient; proven non-text task is not applicable, in `app/dataset/src/libras_translation/annotation_reference.py`.
- [x] T008 [US1] Implement atomic, non-overwriting derived validation report output and reject destinations beneath `app/data/raw/` in `app/dataset/src/libras_translation/annotation_reference.py`.

## Phase 3: User Story 2 — Preserve judgment provenance and disagreement (Priority: P1)

**Goal**: Keep independent human decisions and uncertainty intact; prevent model predictions from becoming reference evidence.

**Independent Test**: Supply multiple human judgments plus one model prediction for the same video/construct; verify the human judgments remain separate, the prediction is excluded, and disagreement stays unresolved absent explicit human adjudication.

### Tests for User Story 2

- [x] T009 [US2] Test preservation of multiple annotators, unresolved disagreement reporting, and explicit adjudication provenance in `app/dataset/tests/test_annotation_reference.py`.
- [x] T010 [US2] Test that `MODEL_PREDICTION` and unknown evidence kinds cannot enter human-reference counts; every package remains `EXPERT_REVIEW_REQUIRED` in `app/dataset/tests/test_annotation_reference.py`.

### Implementation for User Story 2

- [x] T011 [US2] Implement disagreement grouping by source video and construct without voting or automatic consensus in `app/dataset/src/libras_translation/annotation_reference.py`.
- [x] T012 [US2] Implement evidence-kind separation and always report expert review as `REQUIRED` in `app/dataset/src/libras_translation/annotation_reference.py`.

## Phase 4: User Story 3 — Review structural findings in Portuguese (Priority: P2)

**Goal**: Let a researcher validate one exchange file through the existing CLI and inspect a safe, limited report.

**Independent Test**: Exercise the command with temporary files; confirm Portuguese help/result/errors, nonzero failure, no overwrite, structural-only language, and no video/dataset traversal.

### Tests for User Story 3

- [x] T013 [US3] Add CLI tests for `reference validate`, output location, Portuguese summary/errors, invalid input, report collision, and preserved existing commands in `app/dataset/tests/test_cli.py`.

### Implementation for User Story 3

- [x] T014 [US3] Add the `reference validate` Typer command and Portuguese structural/expert-review summary in `app/dataset/src/libras_translation/cli.py`.
- [x] T015 [US3] Update contract, data model and quickstart for the implemented JSONL schema, status semantics, privacy boundary and exact command in `specs/008-human-reference-evaluator/`.

## Phase 5: Verification and closeout

- [x] T016 Run focused and full application tests with `uv` from `app/`; record exact results in `artifacts/reports/executions/feature008-human-reference-evaluator-closeout-2026-12-06.md`.
- [x] T017 Run Spec Kit prepare/verify and `bun run check`; fix feature-specific failures without weakening harness checks.
- [x] T018 Refresh and inspect canonical Graphify after application-code edits; preserve all prior graph files, snapshots, labels, manifests, stashes, canonical data, and results. **Evidence:** `graphify update .` completed without process/lock intervention; extracted 55 app code files into canonical staging (671 nodes/2,022 edges), mapped to `app::` and `../app/`, and merged into a candidate. The inspected/published canonical graph has 16,873 nodes and 60,898 links, including 694 app nodes from 49 source files; a canonical `graphify query` finds `annotation_reference.py` and `validate_annotation_file()`. The prior graph/report/HTML/manifest/build-state/labels were copied to `graphify-out/2026-12-06/pre-feature008-app-merge-20261206T185500/`. No app-local Graphify directory was created and no API labeling was run. New app nodes retain no assigned community label; existing labels were left intact.
- [x] T019 Complete acceptance review against FR-001–FR-016 and SC-001–SC-007; record what structural checks prove and what still requires expert annotation/approval. Leave the global goal active and do not train a model.

## Dependencies & Execution Order

- T001–T003 establish the shared schema vocabulary and typed result before story implementation.
- User Story 1 tests precede parser and safety implementation (T004–T008).
- User Story 2 tests and implementation depend on the stable record parser from User Story 1.
- User Story 3 exposes only the validated service after its core contract is stable.
- Final verification depends on all behavioral changes and docs.

## Parallel Opportunities

No tasks are marked parallel: the contract/parser tests share one module, and later tasks depend on the same service/report vocabulary.

## Implementation Strategy

1. Freeze and test structural semantics before coding.
2. Implement read-only single-file validation and safe report generation.
3. Add human evidence lineage/disagreement handling without model-based decisions.
4. Expose the validator in Portuguese and document its scientific boundary.
5. Verify all tests and the harness. Training remains a later task gated by expert-approved reference data and protocol.

## Notes

- No annotation examples in tests are real; fixtures are synthetic structural examples only.
- This feature may prepare the intake contract, but human annotations must be supplied by qualified specialists under an approved protocol before any training/evaluation can begin.
- No dataset video, manifest, fingerprint, Stage 1/2 result, canonical EDA, split, model weight or score may be created or altered.

## Requirement and success-criterion traceability

| Requirements / criteria | Tasks |
|---|---|
| FR-001–FR-002, FR-004, FR-006, FR-008; SC-001–SC-002 | T001–T008 |
| FR-003, FR-005, FR-007, FR-009; SC-003–SC-005 | T009–T012 |
| FR-010–FR-014; SC-006–SC-007 | T004, T008, T013–T018 |
| FR-015–FR-016 | T018–T019 (scope/gate verification; explicitly no model execution) |


