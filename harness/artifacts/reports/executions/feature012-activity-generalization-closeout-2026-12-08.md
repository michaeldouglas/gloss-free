# Feature 012 — Activity Detector Source and Signer Generalization Audit

**Date**: 2026-12-08  
**Branch**: `feature/012-source-generalization`  
**Run**: `20261208T141152Z-source-generalization`  
**Status**: experimental comparison complete; no candidate promoted; no scientific validation claim.

## Artifacts

- Implementation: `app/dataset/src/libras_translation/model/activity_generalization.py`
- Portuguese CLI command: `uv run libras modelo avaliar-generalizacao`
- Tests: `app/dataset/tests/test_activity_generalization.py`, `app/dataset/tests/test_activity_generalization_cli.py`
- Run output: `app/data/processed/signing-activity/20261208T141152Z-source-generalization/`
- Candidate: `app/model/signing-activity-group-balanced-experimental-20261208T141152Z-source-generalization.joblib`
- Candidate SHA-256: `f3d053642467d2df62e88807b087ce9dc89d4f8d34c059aec10442e9dd02ada0`
- Baseline SHA-256 before/after: `a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f` (identical).

The candidate metadata and model card received an additive provenance/license notice after the model/prediction files were written. Weight and prediction hashes remain unchanged; the run manifest records that metadata refresh.

## Method

The command joins feature rows to the frozen feature 011 inventory and refuses hash/label/partition/group mismatches. It constructs seven deterministic leave-one-positive-signer-group-out folds from `train` only: six MINDS groups and one V-LIBRASIL group. Every fold checks signer-group, original source-group and exact-fingerprint overlap. All HMDB weak candidates stay in fold fitting, so LOPO fold metrics estimate positive recall on a held-out signer only.

Two fixed configurations were compared: the original full-v2 logistic regression (`C=10`, `class_weight="balanced"`, seed `20261206`) and the same configuration with one predeclared group-balanced sample weight. The candidate is fitted on training rows only. Validation was reported after configurations were frozen. Both configurations were then evaluated on the locked test partition once; no test result changed the model or threshold. The candidate is not a CLI default.

## Results

| Held-out training group | n | Baseline positive recall | Group-balanced recall |
|---|---:|---:|---:|
| MINDS Sinalizador01 | 100 | 0.96 | 1.00 |
| MINDS Sinalizador02 | 100 | 1.00 | 1.00 |
| MINDS Sinalizador05 | 100 | 0.78 | 0.94 |
| MINDS Sinalizador06 | 100 | 0.95 | 0.96 |
| MINDS Sinalizador08 | 100 | 1.00 | 1.00 |
| MINDS Sinalizador12 | 100 | 0.96 | 0.92 |
| V-LIBRASIL Articulador1 | 1,347 | 1.00 | 1.00 |

The unweighted descriptive macro recall across these seven groups is 0.9500 versus 0.9743. Group Sinalizador12 regressed, and group count is small; this macro summary is not population inference.

| Partition diagnostic | Baseline | Group-balanced candidate |
|---|---:|---:|
| Validation balanced accuracy (1,911 usable, declared labels) | 0.9756 | 0.9789 |
| Validation MINDS Sinalizador10 positive recall (n=100) | 0.65 | 0.83 |
| Validation HMDB weak-candidate rejection (n=458) | 447/458 (0.9760) | 444/458 (0.9694) |
| Locked test balanced accuracy (1,862 usable, declared labels) | 0.9929 | 0.9920 |
| Locked test MINDS Sinalizador11 positive recall (n=100) | 1.00 | 1.00 |
| Locked test V-LIBRASIL Articulador2 positive recall (n=1,349) | 0.9978 | 0.9985 |
| Locked test HMDB weak-candidate rejection (n=413) | 408/413 (0.9879) | 407/413 (0.9855) |

Every metric is conditional on preliminary positive labels or weak HMDB action candidates. These are not human-validated FPR/FNR. The slight aggregate validation change and small test changes point in different directions across groups and metrics; no superiority decision is made.

## Integrity and limitations

- The run reads only the frozen inventory and feature cache. It did not open videos, write raw data, reacquire data, make new splits, or alter source labels.
- Feature cache SHA-256: `daba632843ce0286ed8c1a1019dacc89064179c7510d993f1b64a4d113d699d2`.
- Inventory SHA-256: `6b2b2a8b2cc6661d51ce8cbc24db184c37f52271df1421ba45d42d9d9e9836ce`.
- Baseline weights remained byte-identical; group-balanced candidate is separate, experimental and not selected.
- No independently researcher-reviewed or specialist-reference examples exist. HMDB rows are not verified non-signing videos.
- Held-out signer folds contain positive examples only; they cannot estimate negative transfer into Libras recording domains. There are only eight MINDS and three V-LIBRASIL signer/articulator groups.
- Probabilities remain uncalibrated. No threshold, Libras identity, linguistic validity, text-target quality or gloss-free readiness decision was produced.
- The MediaPipe feature limitations from feature 011 remain applicable: projection warning, mirrored-input laterality, and no temporal ground-truth intervals.

## Verification

- Focused feature 012 suite: 8 tests passed.
- Full app suite: `uv run python -m unittest discover -s dataset/tests -v` — 155 tests passed.
- `uv run libras modelo avaliar-generalizacao --help` exposes the command and parameters in Portuguese.
- Actual cached-feature audit ran through the CLI and produced seven folds, paired predictions, report, candidate artifact, metadata/card and manifest.
- The local Windows terminal used a non-UTF-8 Python stdout encoding; CLI startup now configures UTF-8 on Windows and post-change help output was checked for proper Portuguese accents.
- Final Spec Kit `converge` and canonical Graphify refresh are pending before closeout.

## Acceptance coverage

| Requirements | Evidence |
|---|---|
| FR-001–FR-004 / SC-001–SC-002 | Frozen input hashes, inventory-field checks, train-only LOPO folds, per-fold fingerprint/group checks, label-qualified support and predictions. |
| FR-005–FR-007 / SC-003–SC-004 | Fixed per-group weight rule, paired folds, fixed validation/test protocol; no threshold or test-driven candidate selection; baseline remains sole reference. |
| FR-008–FR-012 / SC-005–SC-007 | Separate candidate weights/metadata/card, run manifests, eight focused tests, 155 app tests, Portuguese CLI, scientific reference distinctions, and final converge gate recorded by T012. |

## Decision

The group-balanced candidate improved some held-out signer recall and worsened other group/weak-negative diagnostics. It remains an experimental artifact and is not promoted. Feature 012's implementation completes after the final Spec Kit/Graphify convergence check. The global goal remains active and still requires real non-signing/mixed Libras-domain evidence, scientifically adequate human reference labels, validated uncertainty handling, and a complete hybrid readiness evaluator. No translation model is in scope.


