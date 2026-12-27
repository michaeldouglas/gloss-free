# Feature 011 — Signing Activity Detector Closeout

**Date**: 2026-12-08
**Feature**: `specs/011-signing-activity-detector`
**Run**: `20261208T131500Z-full-v2-r2`
**Outcome**: implementation and first experiment completed; model remains experimental and not scientifically validated.

## Work completed

- Acquired-data and provenance gates were satisfied earlier for the explicitly authorized official `hmdb51_org.rar` only. The archive remains preserved; no dataset was downloaded again during this experiment.
- Reused the canonical 4,886 positive-source inventory rows and the extracted 6,766 HMDB clips. Nine V-LIBRASIL files are unavailable locally and were excluded from processing without reacquisition. HMDB's published 6,849 count differs from the 6,766 extracted files by 83; absent clips were not invented.
- Preserved reliability distinctions: 3,536 HMDB clips are weak negative candidates, 3,230 HMDB action rows remain unlabeled for the binary task, 4,886 rows remain preliminary positive source records (9 locally unavailable), and zero examples are researcher-reviewed or specialist-referenced.
- Extracted 19-dimensional MediaPipe pose/hand summaries at 10 FPS after 640×640 letterboxing. From 8,384 selected source rows, 8,016 had features and 368 had insufficient pose evidence; zero extraction errors were recorded. Partition counts were 4,514 train, 1,954 validation, and 1,916 test.
- Trained a real logistic-regression detector with seed `20261206`; `C=10` was selected against validation labels. The runnable weight artifact is `app/model/signing-activity-experimental-20261208T131500Z-full-v2-r2.joblib`, SHA-256 `a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f`. Metadata/card identify the 19-feature schema, input assets, environment, training lineage, constraints, and experimental status.
- Loaded the artifact through Portuguese single-video and folder CLI inference. Outputs are archived under `app/data/processed/signing-activity/20261208T131500Z-full-v2-r2/`.

## Evaluation evidence and limits

Against declared test labels only, the confusion matrix is `[[408, 5], [3, 1446]]` with rows HMDB weak-negative candidate / preliminary positive and balanced accuracy 0.9929. This means five weak-label negative candidates were predicted as activity and three preliminary positives were predicted inactive. Counts are not expert-validated false-positive/false-negative rates. Per source, the counts are HMDB 5/413, MINDS 0/100 and V-LIBRASIL 3/1,349 for label-conditional errors. Gold-reference FPR/FNR are not estimable because independent reviewed references do not exist.

A large signer-group discrepancy was observed: one MINDS validation signer group had 35% conditional error at full coverage, while the held-out MINDS test signer group had zero errors among 100 examples at full coverage. This is evidence of instability, not generalization. The small number of signer groups, source/camera differences, weak HMDB labels, and absence of real reviewed negative/mixed examples prevent scientific validation. Probability scores are uncalibrated. Margin-based abstention curves are exploratory only; runtime abstention currently occurs only when pose detection fails.

The detector does not identify Libras, localize sign intervals, judge linguistic validity, validate target text, or determine gloss-free translation readiness. The MediaPipe projection warning and mirrored-input laterality caveat remain open.

## Integrity and execution deviation

The extraction was run in the Windows `uv` environment rather than with raw data mounted read-only by the operating system. The pipeline recorded no raw writes, and SHA-256 fingerprints matched the frozen inventory for 8,384/8,384 extracted inputs. Derived data and predictions are in processed storage. This verifies observed file identity, not OS-level write protection. Original corpora, canonical manifests/results, and feature 009/010 artifacts were not targeted for modification.

## Verification

- `uv run python -m unittest discover -s dataset/tests`: 147 tests passed.
- Actual saved-model inference ran for a single held-out video and a two-video folder using Portuguese CLI options.
- Train/validation/test source-group and exact-fingerprint disjointness checks passed.
- Run manifest reports `raw_sources_written: false` and 8,384 source hash matches.
- `bun run core/scripts/verify-harness.ts converge` passed: the 147-test application suite passed and Graphify reported a canonical refresh. The first pass emitted one warning because T022 was awaiting that refresh; after recording T022, a final convergence check was run.

## Acceptance matrix

| Requirement | Evidence / status |
|---|---|
| FR-001–FR-003, SC-001–SC-002: authorized corpus, provenance, preservation | Pinned archive acquisition record; unified inventory; missing-count discrepancy retained; no reacquisition. |
| FR-004–FR-006, SC-002: reliability-aware labels and candidate selection | Inventory distinguishes preliminary positives, weak HMDB candidates, unlabeled records, and empty review/reference sets. |
| FR-007–FR-008, SC-004: pretrained extractor and video-level detector | MediaPipe assets + hashes; v2 feature manifest; real trained model and loadable CLI inference. DGS checkpoint remains unused pending corpus-rights clarification. |
| FR-009, SC-003: grouped disjoint partitions | Partition manifest and disjoint signer/source-group and exact-fingerprint checks. |
| FR-010–FR-012, SC-005–SC-006: saved weights, held-out metrics and abstention | Model/card/weights, saved test predictions and exploratory coverage curves; no gold-reference rates or validated cutoff claimed. |
| FR-013–FR-014, SC-008: Portuguese CLI and app constraints | Single-video/folder runs and 147-test app suite; all app code remains Python under the existing flat package, managed with `uv`. |
| FR-015: no translation/readiness scoring or final validity claim | Metadata, model card, CLI scope text, and this report explicitly restrict claims to experimental visible activity evidence. |
| SC-007: preservation | Input hash checks and unchanged canonical paths observed; Graphify changes are preserved and refreshed by convergence. |

## Decision and continuation

Feature 011's implemented scope is complete as a first experimental detector. The artifact is usable for research experiments only and is not suitable as an automated dataset acceptance/rejection authority. The global goal remains active. The next work must strengthen genuine negative/mixed evidence and improve signer/domain robustness, while preserving this model as a baseline. Do not interpret this closeout as validation of the readiness pipeline.
