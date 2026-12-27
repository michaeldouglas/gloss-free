# Tasks: Temporal Sign Activity Evidence

**Input**: Design documents from specs/014-temporal-activity-localization/  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/temporal-activity-output.md and quickstart.md.  
**Tests**: Required by the project constitution and feature specification; use deterministic fakes/fixtures via uv. Real video processing and training use only frozen, already acquired data.

## Phase 1: Preflight and temporal feature foundation

- [x] T001 Run bun run core/scripts/verify-harness.ts prepare from harness; verify .specify/feature.json points to specs/014-temporal-activity-localization. Evidence: prepare passed on 2026-12-08; the active pointer was confirmed.
- [x] T002 Add deterministic tests for timestamped temporal sequence schema, strictly increasing timestamps, 75 flow/visibility dimensions, missing evidence and retention of the existing 19-feature baseline contract in app/dataset/tests/test_temporal_activity.py. Evidence: 28 focused temporal tests pass via uv; timestamp order, dimensions, missingness and baseline width are asserted.
- [x] T003 Extend the MediaPipe extractor to return per-sample flow, visibility and source timestamps while preserving existing video-level inference behavior in app/dataset/src/libras_translation/model/activity_detector.py. Evidence: extractor fake test confirms midpoint timestamps and legacy 19-feature output; app tests cover legacy detector contracts.
- [x] T004 Add fingerprint-keyed temporal feature caching and source-group/reliability/partition provenance records under app/data/processed/signing-activity-temporal/ in app/dataset/src/libras_translation/model/temporal_activity.py. Evidence: cache-key invalidation, no-overwrite behavior, provenance validation and inventory-cache reuse tests pass; frozen-inventory extraction run 20261225T204500Z-temporal-cache-duration-fix completed with 8,384/8,384 cache hits, 8,016 successful sequences, 368 insufficient-evidence sequences, and zero errors.
- [x] T005 Add tests for deterministic window construction, partial final windows, interval validity, unknown/insufficient features and cache-key invalidation in app/dataset/tests/test_temporal_activity.py. Evidence: deterministic windows, partial tail, splice-crossing uncertainty, invalid intervals and cache invalidation tests pass.

## Phase 2: User Story 1 — Inspect candidate activity over time (Priority: P1)

**Goal**: Emit ordered candidate temporal intervals for one video without claiming Libras identity or readiness.  
**Independent Test**: Feed deterministic timestamped features into a fake model and validate intervals, provenance and abstention behavior.

- [x] T006 [US1] Add deterministic tests for versioned temporal output serialization, interval validity and required reliability/limitation fields in app/dataset/tests/test_temporal_activity.py. Evidence: serializer tests verify v1 schema, ordered in-bounds intervals, weak reliability, limitations and no-ACEITO effect.
- [x] T007 [US1] Implement window scoring and temporal candidate interval construction with raw uncalibrated evidence and explicit missing/abstained intervals in app/dataset/src/libras_translation/model/temporal_activity.py. Evidence: candidate, inactive, abstained and insufficient paths are implemented; probabilities remain UNCALIBRATED.
- [x] T008 [US1] Add per-video temporal output tests for interval order/bounds, missing model, pose failure, insufficient windows, uncalibrated probabilities and no readiness acceptance in app/dataset/tests/test_temporal_activity.py. Evidence: all failure and output paths pass deterministic tests; readiness integration test confirms decision is unchanged.
- [x] T009 [US1] Extend the Portuguese readiness CLI with explicit optional temporal-model selection and per-video interval evidence in app/dataset/src/libras_translation/cli.py. Evidence: `uv run libras modelo validar --help` exposes `--atividade-temporal`; optional assessments are stored separately and do not enter the decision composer.
- [x] T010 [US1] Add Portuguese CLI tests for one-video routing, model load failure, evidence provenance, no-score semantics and preserved four-state decisions in app/dataset/tests/test_temporal_activity_cli.py. Evidence: CLI forwarding/help and host refusal tests pass; readiness CLI regression verifies all four-state counts remain unchanged.

## Phase 3: User Story 2 — Train from weak labels and controlled mixtures (Priority: P1)

**Goal**: Train an actual window classifier from existing weak video-level supervision and preserve controlled synthetic mixture lineage.  
**Independent Test**: Deterministic feature fixtures reject cross-partition parents, preserve weak labels and exclude splice-crossing windows from single-class metrics.

- [x] T011 [US2] Add tests for same-partition-only pairing, exact-parent hashes, parent split groups, weak label inheritance and MIXED_OR_UNCERTAIN splice windows in app/dataset/tests/test_temporal_activity.py. Evidence: deterministic pairing checks partition/hash uniqueness; sequence window table preserves labels/groups/reliability; splice-crossing windows are excluded as MIXED_OR_UNCERTAIN.
- [x] T012 [US2] Implement deterministic balanced parent selection and synthetic mixture manifests with source/output offsets and encoding provenance in app/dataset/src/libras_translation/model/temporal_activity.py. Evidence: same-partition round-robin pairing is deterministic, does not reuse parent fingerprints, balances signer groups/HMDB labels, and incrementally records unmatched parents, source hashes and offsets; fixture tests pass. Per-parent preflight preserves declared identity and NOT_REACHED/FAILED state if resolution, hashing or probing fails.
- [x] T013 [US2] Implement safe FFmpeg mixed-video derivation under app/data/processed/signing-activity-temporal/ with raw input read-only, collision checks and post-encode ffprobe validation in app/dataset/src/libras_translation/model/temporal_activity.py. Evidence: exact `/workspace/app` and processed-inventory guards, confined no-overwrite output, read-only raw input, command and stable-parameter provenance, FFprobe frame-count checks, decoded-duration consistency diagnostics (not source alignment tolerance), incremental tool/preflight failure records (including version-discovery RUN_FAILED), partial-artifact marking and raw post-hashes are fixture-tested. Frozen run `20261225T211000Z-temporal-sar-v2` derived 2,915 verified pairs; output and raw integrity audit is recorded in the feature 014 closeout report.
- [x] T014 [US2] Add training tests proving train-only fitting, same-parent-derived partitioning, baseline-consistent class-weight handling, baseline preservation and no test-driven selection in app/dataset/tests/test_temporal_activity.py. Evidence: fixture model fit uses train rows only, rejects cross-partition groups/fingerprints, retains a frozen baseline fixture, and serializes weak-only metrics.
- [x] T015 [US2] Implement training, validation-only operating-point selection and saving of a distinct experimental temporal window classifier, metadata, model card and artifact hashes in app/dataset/src/libras_translation/model/temporal_activity.py and app/model/. Evidence: actual scikit-learn training path, validation-only C/operating-point search, feature 011 paired baseline comparison, distinct corpus-trained weights, JSON metadata, model card and hash fields are present; run 20261225T211000Z-temporal-v1 is explicitly experimental and uses inherited weak video labels.
- [x] T016 [US2] Add reliability-stratified evaluation and validation-only exploratory operating-point/coverage diagnostics without calibration or threshold-validity claims in app/dataset/src/libras_translation/model/temporal_activity.py. Evidence: per-source/reliability and per-group weak-label counts, validation coverage curve, held-out descriptive coverage and NOT_ESTIMABLE expert rates are implemented; no calibration claim is made.

## Phase 4: User Story 3 — Evaluate and use the temporal candidate (Priority: P2)

**Goal**: Compare the candidate with the frozen baseline, evaluate held-out originals and mixtures, and expose temporal results through the existing Portuguese CLI.  
**Independent Test**: A saved candidate loads for held-out inference; reports separate weak-label errors from synthetic-boundary agreement; baseline hashes remain unchanged.

- [x] T017 [US3] Add tests for per-source, per-group and reliability denominators; weak-label FP/FN names; synthetic parent-boundary agreement; unavailable expert rates; and unchanged baseline hash in app/dataset/tests/test_temporal_activity.py. Evidence: deterministic assertions cover source/reliability and group denominators, weak-label FP/FN naming, expert rates as NOT_ESTIMABLE, paired baseline hash invariance and synthetic-splice candidate-edge diagnostics explicitly label fixed-window-grid confounding and non-ground-truth status; 28 temporal tests pass via uv.
- [x] T018 [US3] Implement the actual frozen-inventory temporal extraction/training/evaluation run and persist feature manifests, predictions, metrics, synthetic derivations, failures and raw-source integrity evidence under app/data/processed/signing-activity-temporal/<run_id>/. Evidence: extraction/cache run 20261225T204500Z-temporal-cache-duration-fix; corpus model/evaluation run 20261225T211000Z-temporal-v1; corrected controlled-mixture run 20261225T211000Z-temporal-sar-v2 has 2,915/2,915 VERIFIED outputs (train 1,947, validation 501, test 467), unique hashes for all 5,830 parents, unchanged raw-source hashes, and matching hashes for all 2,915 derivatives. Full evidence and limitations are recorded in harness/artifacts/reports/executions/feature014-temporal-activity-localization-progress-2026-12-25.md.
- [x] T019 [US3] Run Portuguese CLI inference on held-out original videos and synthetic mixed videos; verify interval ordering, provenance and raw/baseline hashes; record observed outputs in app/data/processed/signing-activity-temporal/<run_id>/. Evidence: prior held-out positive/HMDB CLI outputs are preserved in `20261225T211000Z-cli-inference-fixed`; the corrected synthetic test split completed 467/467 inputs in `20261225T211000Z-cli-test-inference/assessment-test-467.jsonl` and passed `inference-audit.json`. Its 3,990 intervals are ordered and in-bounds; 1,118 abstentions and 46 insufficient-evidence intervals have null probability/UNAVAILABLE; all input, derivative, temporal-model and raw-parent hashes match; the frozen feature 011 baseline hash remains `a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f`; no decision was ACEITO or REJEITADO.

## Phase 5: Polish and cross-cutting verification

- [x] T020 Run focused and full app tests, check Portuguese CLI help, update the feature closeout report with exact metrics and limitations in harness/artifacts/reports/executions/feature014-temporal-activity-localization-closeout-2026-12-26.md. Evidence: all 216 app tests passed in 11.706 seconds; `uv run libras modelo validar --help` exposes the Portuguese temporal option; the closeout report distinguishes weak-label findings from unavailable specialist-reference performance.
- [x] T021 Run harness converge after all implementation tasks, verify task states and refresh only canonical harness/graphify-out/. Evidence: final `bun run core/scripts/verify-harness.ts converge` passed after T023 publication and reported 23 done, 0 open; only canonical `harness/graphify-out/` was refreshed.

## Phase 6: Standalone Hugging Face model package

- [x] T022 [US3] Package the temporal `from_pretrained`, `predict_video` and `predict_folder` API as an installable SDK independent of Typer CLI. Evidence: the uploaded bundle includes `sdk/pyproject.toml`, runtime source, dependency pins, model/MediaPipe hash checks and Python examples, with no raw videos; standalone import, model loading and one-video inference succeeded. The publisher reads `HF_TOKEN` from the app project configuration, and all 7 focused Hub tests pass.
- [x] T023 [US3] Publish the trained temporal model bundle and verify the remote revision and standalone Python loading without CLI. Evidence: public repository `https://huggingface.co/mdba/libras-temporal-sign-activity-detector`, final revision `0b4c7718ba54f6d9bb8505bab6df35106c33490d`, 16 remote files, no raw videos or `__pycache__`; the remote weight SHA-256 is `fbb6fbd04e9a65337e72b7d4cd0446d13e7fc0550230540598e8c093e8b25009`; standalone SDK inference succeeded without the CLI.

## Dependencies and order

T001 -> T002 -> T003 -> T004 -> T005 -> T006 -> T007 -> T008 -> T009/T010 -> T011 -> T012 -> T013 -> T014 -> T015 -> T016 -> T017 -> T022 -> T018 -> T019 -> T020 -> T023 -> T021.

## Requirement traceability

| Requirements / criteria | Tasks |
|---|---|
| FR-001–FR-004; SC-001–SC-003 | T001–T005, T011–T014, T017–T019 |
| FR-005–FR-010; SC-003–SC-005 | T004–T005, T011–T018 |
| FR-011–FR-015; SC-004–SC-007 | T006–T010, T014–T021 |

## Implementation strategy

1. Preserve and test the current inference contract, then expose timestamped features.
2. Establish temporal-window tests and lineage before extracting selected raw media.
3. Add optional per-video interval evidence while keeping the current readiness gate conservative.
4. Derive partition-homogeneous synthetic mixtures and train one temporal candidate with weak labels.
5. Evaluate originals and mixtures with source, signer and reliability qualifiers; never tune on the locked test partition.
6. Run actual training and held-out CLI inference, then close with app verification and canonical Graphify convergence.

