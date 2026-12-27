# Tasks: Hybrid Gloss-Free Readiness Evidence Integration

**Input**: Design documents from `specs/013-hybrid-readiness-integration/`
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, and `contracts/readiness-assessment.md`.
**Tests**: Required by the project constitution; use deterministic fixtures/fakes and `uv`.

## Phase 1: Foundational decision contract

**Purpose**: Lock task-profile, evidence, and decision semantics before integration.

- [x] T001 [P] Add deterministic contract tests for profile parsing, all four decision states, unsupported/missing constructs, and fail-closed acceptance in `app/dataset/tests/test_readiness_assessment.py`.
- [x] T002 Implement versioned task-profile parsing, evidence records, and decision composition in `app/dataset/src/libras_translation/readiness_assessment.py`.
- [x] T003 [P] Add tests for target text PRESENT/ABSENT/UNKNOWN/NOT_APPLICABLE semantics and reference-review status in `app/dataset/tests/test_readiness_assessment.py`.
- [x] T004 Implement task-conditional target semantics and reference-claim handling in `app/dataset/src/libras_translation/readiness_assessment.py`.

## Phase 2: User Story 1 — Assess one video (Priority: P1)

**Goal**: Compose existing video, visual-candidate, and activity evidence for one fingerprinted video.
**Independent test**: Faked component runners produce a versioned report with isolated evidence provenance and no false linguistic/readiness inference.

- [x] T005 [P] [US1] Add component-composition tests for technical preflight success/failure, optional visual observations, activity candidate/abstention, missing tools, and unchanged input hash in `app/dataset/tests/test_readiness_assessment.py`.
- [x] T006 [US1] Implement single-video evidence composition with component-specific statuses and recommendations in `app/dataset/src/libras_translation/readiness_assessment.py`.
- [x] T007 [US1] Extend `libras modelo validar` with `--perfil-tarefa`, `--referencias`, and `--visuais` while preserving existing `--video`, `--pasta`, `--modelo`, and `--saida` options in `app/dataset/src/libras_translation/cli.py`.
- [x] T008 [P] [US1] Add Portuguese CLI tests for help, one-video routing, derived output, missing profile, tool absence, and no-score/no-accept behavior in `app/dataset/tests/test_readiness_assessment_cli.py`.

## Phase 3: User Story 2 — Assess a folder (Priority: P1)

**Goal**: Return an independent result per supported file and descriptive counts.
**Independent test**: A temporary mixed folder preserves sorted per-video outcomes, local failures, no-overwrite safety, and source immutability.

- [x] T009 [P] [US2] Add folder tests for deterministic ordering, one result per file, continued processing after an item failure, empty-folder handling, and no aggregate decision in `app/dataset/tests/test_readiness_assessment.py`.
- [x] T010 [US2] Implement safe recursive per-video composition and descriptive decision counts in `app/dataset/src/libras_translation/readiness_assessment.py`.
- [x] T011 [US2] Add CLI folder tests for JSONL output, no-overwrite behavior, raw-path rejection, Portuguese summary, and no dataset-level verdict in `app/dataset/tests/test_readiness_assessment_cli.py`.

## Phase 4: User Story 3 — Use task and human-reference evidence (Priority: P2)

**Goal**: Preserve the reference validator's uncertainty and task-conditional target semantics.
**Independent test**: Controlled reference fixtures never upgrade structural validity to scientific validity or treat model predictions as human labels.

- [x] T012 [US3] Integrate the feature 008 reference-validation result and match records by declared source fingerprint without counting MODEL_PREDICTION records in `app/dataset/src/libras_translation/readiness_assessment.py`.
- [x] T013 [US3] Add reference mismatch, unresolved disagreement, expert-review-required, and supervised-target absence tests in `app/dataset/tests/test_readiness_assessment.py`.

## Phase 5: Verification and closeout

- [x] T014 Update the versioned output contract, task-profile data model, Portuguese quickstart, and research limitations in `specs/013-hybrid-readiness-integration/`.
- [x] T015 Run focused tests, one bounded CLI inference on an existing held-out video, full app tests, and `bun run core/scripts/verify-harness.ts prepare`; record exact results and raw-data immutability in `harness/artifacts/reports/executions/feature013-hybrid-readiness-closeout-2026-12-08.md`.
- [x] T016 Run `bun run core/scripts/verify-harness.ts converge`, confirm all tasks are checked, and refresh only canonical `harness/graphify-out/`.

## Dependencies and order

T001 -> T002 -> T003 -> T004 -> T005 -> T006 -> T007/T008 -> T009 -> T010 -> T011 -> T012/T013 -> T014 -> T015 -> T016.

## Requirement traceability

| Requirements / criteria | Tasks |
|---|---|
| FR-001–FR-004; SC-001–SC-002 | T001–T002, T005–T011 |
| FR-005–FR-008; SC-003–SC-004 | T003–T004, T012–T013 |
| FR-009–FR-012; SC-005–SC-006 | T005–T016 |

## Implementation strategy

Complete the decision semantics first, then compose one video, then folder processing, then optional human-reference evidence. The current model remains experimental and cannot produce ACEITO. Run only one bounded real-video smoke using a video already held out by feature 011; use deterministic fixtures for all other paths. Do not reread or reprocess the 4,886 source corpus as a whole.
