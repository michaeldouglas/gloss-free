# Tasks: Synthetic Visual Robustness Experiment

**Input**: `specs/010-synthetic-visual-robustness/{spec.md,plan.md,research.md,data-model.md,contracts/robustness-experiment.md}`
**Tests**: Required by the constitution. Run tests via `uv` from `app/`; actual experiment runs in the existing pinned container.

## Phase 1: Contract and transform primitives

- [x] T001 [US1] Add deterministic tests for transformation filter definitions, temporary-output safety, source hash preservation, and metadata lineage in `app/dataset/tests/test_video_robustness.py`.
- [x] T002 [US1] Implement validated per-condition FFmpeg transforms and temporary derivative hashing in `app/dataset/src/libras_translation/model/robustness.py`.
- [x] T003 [US1] Implement a single derivative feature extraction path that records parent, transformation, derivative and feature hashes, removes temporary video files, and never writes beneath `data/raw/` in `app/dataset/src/libras_translation/model/robustness.py`.

## Phase 2: Signer-held-out robustness experiment

- [x] T004 [US1] Test the grouped experiment with synthetic feature vectors and assert clean-only training, signer-disjoint folds, per-condition denominators and no readiness/FP/FN claims in `app/dataset/tests/test_video_robustness.py`.
- [x] T005 [US1] Implement four-fold clean-only training, held-out original/derived predictions and metrics from persisted OOF rows using the existing inventory, feature cache, split and classifier in `app/dataset/src/libras_translation/model/robustness.py`.
- [x] T006 [US1] Persist a unique run directory containing derived features, lineage CSV, predictions CSV and a JSON report with software/source/tool provenance and explicit limitations in `app/dataset/src/libras_translation/model/robustness.py`.

## Phase 3: Portuguese CLI and actual experiment

- [x] T007 [US2] Add `libras modelo avaliar-robustez` with Portuguese progress/errors and artifact location in `app/dataset/src/libras_translation/cli.py`.
- [x] T008 [US2] Add CLI tests for Portuguese help, missing data/tool errors, successful report location, collision safety and preservation of existing model commands in `app/dataset/tests/test_video_robustness.py`.
- [x] T009 [US1] Run clean signer-held-out predictions on all 800 examples and the paired 160-source class×signer-balanced synthetic robustness pilot in the already available pinned processing container; verify all original MINDS and V-LIBRASIL manifest fingerprints remain unchanged and record actual metrics in the run report.

## Phase 4: Review and closeout

- [x] T010 Run focused and full app tests with `uv`; verify the task-specific CLI and output contract.
- [x] T011 Complete an acceptance review against FR-001–FR-010 and SC-001–SC-005, recording what the experiment can and cannot establish in `artifacts/reports/executions/feature010-synthetic-visual-robustness-closeout-2026-12-06.md`.
- [x] T012 Refresh canonical Graphify only when the existing active Graphify refresh and lock have completed; preserve its prior dirty state and snapshots, and do not terminate processes or remove locks.

## Dependencies

T001 -> T002 -> T003 -> T004 -> T005 -> T006 -> T007/T008 -> T009 -> T010 -> T011 -> T012.

## Requirement traceability

| Requirements / criteria | Tasks |
|---|---|
| FR-001–FR-005; SC-001–SC-002 | T001–T003, T009–T011 |
| FR-006–FR-008; SC-003–SC-004 | T004–T006, T009–T011 |
| FR-009–FR-010; SC-005 | T007–T012 |

## Execution strategy

1. Test and implement one synthetic transform with provenance and input immutability.
2. Add signer-held-out clean training and derived held-out evaluation.
3. Expose the bounded experiment in Portuguese.
4. Run the actual existing MINDS corpus experiment; no external acquisition.
5. Stop this feature with explicit evidence boundaries. Real negative/mixed training waits for a separately authorized dataset acquisition.



