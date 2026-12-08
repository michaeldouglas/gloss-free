# Tasks: Signing Activity and Content Confounder Detector

**Input**: `specs/011-signing-activity-detector/{spec.md,plan.md,research.md,data-model.md,contracts/activity-detector-output.md,quickstart.md}`
**Tests**: Required by the constitution. Python commands from `app/` use `uv`; model/data jobs use a reproducible isolated container where required.

## Phase 1: Acquisition and provenance

- [x] T001 [P] Add deterministic offline tests for the authorized repository/revision/file/license manifest, exact SHA/size verification, altered-manifest rejection, and no network access in `app/dataset/tests/test_activity_data.py`. Partial-download behavior is out of scope because acquisition is complete and the app must not reacquire the archive.
- [x] T002 Implement an offline verifier for the existing `hmdb51_org.rar` acquisition manifest and archive size/SHA at pinned revision `1f1e6df3fccdfe34a230e60c00a799b82905b35f`; the feature does not redownload or rewrite acquired data.
- [x] T003 Acquire the authorized archive, verify size `2124008126` and SHA-256 `9e714a0d8b76104d76e932764a7ca636f929fff66279cda3f2e326fa912a328e`, and record provenance under `app/data/raw/hmdb51-raw/`.
- [x] T004 Extract the verified archive into a separate HMDB source directory using a pinned/documented RAR tool; verify 51 folders, inventory all extracted paths and report any discrepancy against the official 6,849-clip count without changing the archive or existing source folders.

## Phase 2: Label provenance, inventory, and split

- [x] T005 [P] Test HMDB weak-candidate versus unlabeled ambiguous action roles, NOT_REVIEWED/no-specialist-reference evidence, source-video grouping, and same-label versus cross-label/partition duplicate handling in `app/dataset/tests/test_activity_data.py`.
- [x] T006 Build a unified inventory for the 4,886 existing positive-source examples and all HMDB clips present in the verified archive; preserve annotations, source IDs, signer groups, original action labels, exact fingerprints, and the 83-clip count discrepancy in `app/dataset/src/libras_translation/activity_data.py`. Evidence: `app/data/processed/signing-activity/source-inventory-20261207T040200Z-full-v2.csv` and matching metadata; 11,652 records, 11,608 included, 9 existing source files unavailable, and all fingerprints reused from the earlier canonical inventory where size matched.
- [x] T007 Implement versioned selection of HMDB `WEAK_NEGATIVE_CANDIDATE` records; do not mark any record as verified negative or specialist reference without supporting review evidence. Evidence: inventory metadata records `hmdb51-weak-action-map-v1`; 3,536 weak candidates, 3,230 unlabeled action-source rows, zero researcher-reviewed rows, and zero specialist references; contract tests pass.
- [x] T008 Implement deterministic grouped train/validation/test partitions by signer/source video and exact duplicates; emit partition manifest and prove disjointness before feature extraction. Evidence: `app/data/processed/signing-activity/partitions-20261207T040200Z-full-v2.csv`; 6,743/2,467/2,398 included rows across train/validation/test; independently checked zero overlap in `split_group` and SHA-256 across all three partitions.

## Phase 3: Pretrained pose features and actual classifier training

- [x] T009 [P] Test pose-sequence schema, landmark visibility/failure handling, 19-feature input/output shape, and probability/abstention serialization with synthetic fixtures in `app/dataset/tests/test_activity_detector.py`.
- [x] T010 Review the pinned MIT DGS checkpoint architecture, weight digest, output semantics, and Public DGS Corpus terms; record `NOT_USED_PENDING_RIGHTS_CLARIFICATION` because the DGS corpus terms direct other research to contact the provider.
- [x] T011 Implement sequence extraction/cache keyed by video SHA, MediaPipe asset digests, extractor version, and partition; raw videos were treated as immutable inputs and all derived data was written to `data/processed/signing-activity/`. Execution deviation: the Windows `uv` host was used instead of a read-only container mount. Evidence: `video-features-20261208T131300Z-full-v2.manifest.json`, run manifest records `raw_sources_written: false`, and SHA-256 matched inventory for 8,384/8,384 extracted source rows.
- [x] T012 Implement classifier training with training partition only, validation-only model/abstention selection, and exact group checks in `app/dataset/src/libras_translation/model/activity_detector.py`.
- [x] T013 Train the first real experimental detector on declared preliminary-positive and weak-HMDB candidate cohorts; record failures, supervision status, code/environment versions, seed, source groups, and actual training run. Evidence: run `20261208T131500Z-full-v2-r2`, metadata/card in `app/model/`, seed `20261206`, Python 3.13.7, scikit-learn 1.9.1, 19 input features, validation-selected `C=10`; zero researcher-reviewed and specialist-reference examples.
- [x] T014 Export and load actual inference weights from `app/model/`; include artifact hashes, license notices, training inventory ID, input schema, and `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED` status. Evidence: `signing-activity-experimental-20261208T131500Z-full-v2-r2.joblib` and matching JSON/model card; SHA-256 `a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f`; CLI loaded and executed the artifact.

## Phase 4: Held-out evaluation and Portuguese integration

- [x] T015 Evaluate once on held-out source/signers; report per-source/per-class metrics and label-qualified weak-label false-positive/false-negative counts. Gold-reference FPR/FNR are unavailable because no independently reviewed specialist reference set exists. Evidence: `heldout-predictions-20261208T131500Z-full-v2-r2.csv`, metadata and execution report; label-conditional confusion matrix `[[408, 5], [3, 1446]]`, balanced accuracy 0.9929, explicitly not scientific performance against ground truth.
- [x] T016 Measure abstention coverage and conditional error over held-out validation/test predictions by source/reliability; do not promote a cutoff to validated. Evidence: metadata curves; exploratory only, no calibrated or deployed margin cutoff. Runtime abstention is limited to missing pose evidence. MINDS signer-group validation/test discrepancy is reported as instability.
- [x] T017 Add Portuguese CLI inference for one video and a folder, including activity evidence, processing failures, abstention, scope limits, and model version in `app/dataset/src/libras_translation/cli.py`. Evidence: real single-video and folder JSONL outputs under `app/data/processed/signing-activity/20261208T131500Z-full-v2-r2/`; predictions do not claim Libras identity or readiness.
- [x] T018 [P] Add CLI/inference tests with synthetic pose sequences and video fixtures; assert commands do not claim Libras identity or readiness.
- [x] T019 Run the detector on source groups not used for weight updates; archive per-video predictions and evaluation report under `app/data/processed/signing-activity/<run_id>/`. Evidence: `app/data/processed/signing-activity/20261208T131500Z-full-v2-r2/` contains combined feature cache and manifest, held-out predictions, actual single-video/folder CLI outputs, model metadata/card snapshots and a run manifest with hashes and source-integrity counts.

## Phase 5: Acceptance and closeout

- [x] T020 Run focused and full app tests with `uv`, verify single-video/folder CLI, artifact loading, split disjointness, and no raw-data changes. Evidence: `uv run python -m unittest discover -s dataset/tests` passed 147 tests; train/validation/test groups and SHA fingerprints are disjoint; archived single-video and folder CLI runs load the saved artifact; raw-input fingerprints match the frozen inventory for all 8,384 extraction rows.
- [x] T021 Review acceptance against FR-001–FR-015 and SC-001–SC-008; record experimental performance, weak-label limitations, execution deviation, and unavailable expert-reference claims in `artifacts/reports/executions/feature011-signing-activity-detector-closeout-2026-12-06.md`.
- [x] T022 Refresh canonical Graphify after code changes; preserve existing snapshots and confirm no second graph output is created under `app/`. Evidence: `bun run core/scripts/verify-harness.ts converge` passed and printed `Graphify: canonical graph refreshed`; no second graph output exists under `app/`. Existing graph state was backed up before refresh to `%TEMP%\\graphify-before-feature011-converge-20261208`.

## Dependencies

T001 -> T002 -> T003 -> T004 -> T005/T006 -> T007 -> T008 -> T009/T010 -> T011 -> T012 -> T013 -> T014 -> T015/T016 -> T017/T018 -> T019 -> T020 -> T021 -> T022.

## Requirement traceability

| Requirements / criteria | Tasks |
|---|---|
| FR-001–FR-003; SC-001, SC-007 | T001–T004, T020–T022 |
| FR-004–FR-006; SC-002–SC-003 | T005–T008, T015, T020–T021 |
| FR-007–FR-010; SC-004 | T009–T014, T020–T022 |
| FR-011–FR-012; SC-005–SC-006 | T015–T016, T019–T021 |
| FR-013–FR-015; SC-008 | T017–T022 |

## Execution strategy

1. Verify and acquire only the user-authorized archive; preserve its source revision and hash.
2. Freeze source identities, reliability labels, candidate selection, and disjoint grouped partitions before extracting model features.
3. Keep the restricted DGS checkpoint unused; use the permitted MediaPipe pose/hand feature extractors and verify the local classifier input/output contract.
4. Train exactly one activity detector with the available labels marked by reliability; do not create unrelated benchmarks or optimize isolated-sign class accuracy.
5. Evaluate held-out predictions and abstention with label-qualified results; stop scientific claims where references are absent.
