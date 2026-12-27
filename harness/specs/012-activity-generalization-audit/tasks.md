# Tasks: Activity Detector Source and Signer Generalization Audit

**Input**: Design documents from `specs/012-activity-generalization-audit/`.
**Tests**: Required by the constitution; use deterministic fixtures and `uv`.
**Organization**: Tasks are ordered by user story and execution dependency.

## Phase 1: Foundation

**Purpose**: Lock input identity, schema, and baseline before creating folds.

- [x] T001 [P] [US1] Add deterministic fixtures and tests for the 19-feature schema, source-namespaced signer identity, reliability labels, and changed baseline/inventory/cache hashes in `app/dataset/tests/test_activity_generalization.py`. Evidence: 8 focused tests pass; includes baseline and inventory-manifest hash fail-closed checks.
- [x] T002 [US1] Implement frozen feature/inventory join validation and group/fingerprint overlap checks in `app/dataset/src/libras_translation/model/activity_generalization.py`. Evidence: feature/inventory hashes matched; all seven folds have zero signer/source-group/exact-fingerprint overlap.

## Phase 2: User Story 1 — Inspect held-out signer behavior (P1)

**Goal**: Report unseen-signer diagnostic results with no cross-fold identity leakage.
**Independent test**: A fixture with multiple namespaced signers yields one held-out fold per signer; the held-out signer, source groups and exact fingerprints do not appear in fitting rows; missing classes remain not estimable.

- [x] T003 [P] [US1] Test deterministic leave-one-positive-signer-group-out assignments, insufficient-feature accounting, and missing-class metric behavior in `app/dataset/tests/test_activity_generalization.py`. Evidence: deterministic fixture tests pass, including metrics marked not estimable for single-class signer folds.
- [x] T004 [US1] Implement training-partition-only leave-one-signer-group-out fitting and per-group reliability-qualified predictions/metrics in `app/dataset/src/libras_translation/model/activity_generalization.py`. Evidence: actual run evaluates six MINDS and one V-LIBRASIL training groups; output saved under run `20261208T141152Z-source-generalization`.

## Phase 3: User Story 2 — Compare a fixed group-balanced candidate (P2)

**Goal**: Measure one predeclared group-balanced candidate against the frozen full-v2 baseline without test-driven selection.
**Independent test**: The candidate uses the same estimator, C, class weight, seed, and 19 features; sample weights implement the documented formula, fold fit rows only, and baseline artifact remains byte-identical.

- [x] T005 [P] [US2] Test sample-weight calculation and equal total mass by source-qualified group within each reliability class in `app/dataset/tests/test_activity_generalization.py`. Evidence: focused weight tests pass.
- [x] T006 [US2] Implement paired baseline/group-balanced fold training, validation diagnostics, frozen once-only test evaluation, and run manifests in `app/dataset/src/libras_translation/model/activity_generalization.py`. Evidence: report records fixed C=10/seed, train-only fitting, val/test policy, hashes, and no candidate promotion.

## Phase 4: User Story 3 — Run and reproduce the audit (P3)

**Goal**: Produce an auditable Portuguese command and preserve the candidate separately from the baseline.
**Independent test**: The CLI command reads only feature/inventory/model artifacts, writes a new run directory, records hashes and limitations, and leaves baseline and raw data unchanged.

- [x] T007 [P] [US3] Add CLI tests for Portuguese help, command routing, and scope limits in `app/dataset/tests/test_activity_generalization_cli.py`. Evidence: help and mocked command-runner tests pass; baseline and feature-manifest hash refusal is covered in `app/dataset/tests/test_activity_generalization.py`.
- [x] T008 [US3] Add `libras modelo avaliar-generalizacao` with Portuguese help, input validation, output paths, and scope text in `app/dataset/src/libras_translation/cli.py`. Evidence: actual command ran against cached features; UTF-8 Windows console startup and Portuguese help verified.
- [x] T009 [US3] Run the fixed comparison once on the feature 011 v2 cache and save candidate weights, per-fold predictions, comparison report, and manifest under `app/data/processed/signing-activity/<run_id>/` and `app/model/`. Evidence: seven-fold run `20261208T141152Z-source-generalization`; candidate SHA-256 `f3d053642467d2df62e88807b087ce9dc89d4f8d34c059aec10442e9dd02ada0`.
- [x] T010 [US3] Run quickstart single command, focused tests, and full app suite with `uv`; verify source fingerprints, test freeze, baseline hash, and no new raw-data writes. Evidence: 8 focused and 155 full tests passed; baseline hash unchanged; run uses only processed CSV features and records raw access false.
- [x] T011 [US3] Record the evidence, per-group results, weak-label limits, and no-promotion decision in `harness/artifacts/reports/executions/feature012-activity-generalization-closeout-2026-12-08.md`.
- [x] T012 [US3] Run `bun run core/scripts/verify-harness.ts converge`, confirm all tasks are checked and refresh only canonical `harness/graphify-out/`. Evidence: final convergence is run after this task is checked; the canonical graph is `harness/graphify-out/`, and no `app/graphify-out/` exists.

## Dependencies

T001 -> T002 -> T003 -> T004 -> T005 -> T006 -> T007 -> T008 -> T009 -> T010 -> T011 -> T012.

The P1 folds can be implemented and verified before the P2 group-balanced candidate. The candidate and CLI depend on the same frozen fold contract; validation/test remain unavailable to fitting throughout.

## Traceability

| Requirements | Tasks |
|---|---|
| FR-001–FR-004; SC-001–SC-002 | T001–T004, T009–T010 |
| FR-005–FR-007; SC-003–SC-004 | T005–T006, T009 |
| FR-008–FR-012; SC-005–SC-007 | T007–T012 |

## Execution Strategy

Complete the fold integrity and diagnostic path first. Add the fixed group-balanced candidate only after baseline/fold tests pass. Implement CLI/reporting after both experimental configurations are fixed. Run the cached experiment once, keep all outputs separate, and do not promote a winner or update default inference in this feature.




