# Tasks: Experimental Isolated-Sign Classifier

**Prerequisites**: spec.md, plan.md, research.md, data-model.md, quickstart.md.
**Verification**: deterministic tests and real grouped OOF training. App commands run using the pinned Docker image (no pull/build); local app Python commands use `uv`.

## Phase 1: Data and feature pipeline

- [x] T001 [US1] Validate exactly 800 unique MINDS annotation IDs, 20 labels, 8 signers, and resolve every `video_id` to a source file in `app/dataset/src/libras_translation/model/experiment.py`.
- [x] T002 [US1] Implement deterministic temporal FFmpeg frame extraction, aspect-preserving grayscale letterbox, HOG and frame-difference descriptors in `app/dataset/src/libras_translation/model/features.py`.
- [x] T003 [US1] Add feature contract/version, content-addressed cache and source integrity manifest under `app/dataset/src/libras_translation/model/experiment.py`.
- [x] T004 [US1] Test deterministic vector shape, aspect-preserving letterbox, and invalid frame-shape rejection using synthetic frames in `app/dataset/tests/test_isolated_sign_model.py`.

## Phase 2: Grouped experiment and artifact

- [x] T005 [US1] Implement fixed four-fold signer-grouped OOF training and assert disjoint signers plus one held-out prediction per video in `app/dataset/src/libras_translation/model/isolated_sign.py`.
- [x] T006 [US3] Compute actual pooled, per-class, per-signer metrics and signer-cluster descriptive bootstrap intervals from OOF rows in `app/dataset/src/libras_translation/model/experiment.py`.
- [x] T007 [US1] Fit separate final all-data classifier and save model, feature/class contract, source/code hashes and library versions in `app/model/`.
- [x] T008 [US3] Persist fold membership, per-video predictions, confusion matrix, metrics and interpretation limits under `app/data/processed/isolated-sign-experiment/`.
- [x] T009 [US3] Test grouped split invariants and incompatible artifact-contract rejection using synthetic data; recompute empirical metrics separately from saved OOF predictions in `app/dataset/tests/test_isolated_sign_model.py`.

## Phase 3: Portuguese inference CLI

- [x] T010 [US2] Add Portuguese `modelo treinar-isolados`, `modelo prever-video` and `modelo prever-pasta` commands in `app/dataset/src/libras_translation/cli.py`.
- [x] T011 [US2] Test Portuguese help/output, directory JSONL publication, and no-overwrite behavior in `app/dataset/tests/test_isolated_sign_cli.py`.
- [x] T012 [US2] Add the writable `app/model/` mount to the existing isolated processing container in `app/docker/video-processing/compose.yaml`.

## Phase 4: Actual run and verification

- [x] T013 [US1] Run the complete 800-video grouped OOF training in the existing pinned container and record logs/results in `app/data/processed/isolated-sign-experiment/`.
- [x] T014 [US2] Run actual CLI inference for one source video and the complete video folder using the saved model; preserve raw media and report results.
- [x] T015 [US3] Recompute reported metrics from saved OOF predictions, verify model loadability and record artifact/source fingerprints in `artifacts/reports/executions/feature009-isolated-sign-classifier-closeout-2026-12-06.md`.
- [x] T016 [US3] Run applicable app tests and Spec Kit checks, refresh/inspect canonical Graphify after application-code changes, and document scientific limitations in the closeout report.

## Dependencies

T001 -> T002 -> T003 -> T004 -> T005 -> (T006, T007) -> T008 -> T009 -> T010/T011 -> T012 -> T013 -> T014 -> T015 -> T016.
No task uses predictions from a model trained on the same video's signer for evaluation.

## Requirement and success-criterion traceability

| Specification coverage | Tasks |
|---|---|
| FR-001, FR-011; SC-001 | T001, T003, T013, T015 |
| FR-002, FR-003; SC-002, SC-004 | T005, T006, T009, T013, T015 |
| FR-004, FR-012, FR-013; SC-004 | T008, T010, T014, T015 |
| FR-005, FR-007; SC-003, SC-004 | T006–T008, T015 |
| FR-006, FR-009, FR-014; SC-003, SC-005 | T002–T004, T010–T014 |
| FR-008, FR-010; SC-005, SC-006 | T010–T012, T014, T016 |
