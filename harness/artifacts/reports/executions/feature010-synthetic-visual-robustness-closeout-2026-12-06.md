# Feature 010 — Synthetic Visual Robustness Experiment: Closeout

**Feature**: `specs/010-synthetic-visual-robustness`  
**Branch**: `feature/009-isolated-sign-classifier`  
**Experiment run (UTC)**: `20261207T002653068704Z`  
**Status**: bounded experimental diagnostic complete; not a readiness validation.

## Work completed

- Implemented four deterministic FFmpeg probes in `app/dataset/src/libras_translation/model/robustness.py`: blur, reduced brightness, fixed occlusion, and lower frame rate. Every derivative is marked synthetic, links to its source and records transform parameters, the temporary-video digest, and feature digest. Temporary video files are removed after extraction.
- Added `libras modelo avaliar-robustez` to the existing Portuguese CLI and focused tests in `app/dataset/tests/test_video_robustness.py`.
- Reused the canonical MINDS-Libras inventory, signer grouping, feature cache and isolated-sign classifier. All 800 original clips received out-of-fold predictions under four signer-disjoint folds. A deterministic pilot selected one held-out example per class×signer (160 sources), and all four transformations were evaluated on each selected source.
- No external data or model checkpoint was downloaded. No dataset was modified. The V-LIBRASIL corpus was not remapped into MINDS labels or included in this isolated-class robustness experiment.

## Task evidence

| Task | State | Evidence |
|---|---|---|
| T001–T008 | Complete | Implementation and deterministic/CLI tests in `app/dataset/tests/test_video_robustness.py`; CLI command in `app/dataset/src/libras_translation/cli.py`. |
| T009 | Complete | Pinned existing video-processing container run `20261207T002653068704Z`; 800 clean predictions, 160 paired sources × four synthetic conditions, zero processing failures. |
| T010 | Complete | Focused suite: 8 tests passed. Full app suite: 130 tests passed. Portuguese CLI help checked. Run-output audit recomputed every reported accuracy, balanced accuracy and macro-F1 from persisted predictions; validated 1,440 rows, 640 derivative records, feature array `(640, 2160)`, successful lineage, and signer-disjoint folds. |
| T011 | Complete | This acceptance review maps FR-001–FR-010 and SC-001–SC-005 to the saved run and states the scientific limits below. |
| T012 | Complete | `graphify update .` exited 0 after the earlier process/lock had ended; no code-graph topology changes were detected and generated Graphify outputs were left untouched. The extractor reported 52 nodes missing required `source_file`/`label` fields. |

## Observed results

These are descriptive class-prediction results for the existing 20-class isolated-sign task, not performance estimates for the global evaluator.

| Condition | n | Accuracy | Balanced accuracy | Macro-F1 |
|---|---:|---:|---:|---:|
| Clean signer-held-out | 800 | 0.25125 | 0.25125 | 0.25201 |
| Synthetic blur | 160 | 0.22500 | 0.22500 | 0.19620 |
| Synthetic reduced illumination | 160 | 0.16875 | 0.16875 | 0.14789 |
| Synthetic fixed occlusion | 160 | 0.15000 | 0.15000 | 0.12885 |
| Synthetic lower frame rate | 160 | 0.26875 | 0.26875 | 0.27111 |

The 160-source conditions are a deterministic class×signer-balanced pilot, not a representative sample of natural video degradation. Their parameters are experiment settings, not validated limits. The lower-frame-rate result being numerically higher does not establish a benefit; the sample is small and paired, with no uncertainty analysis in this diagnostic.

## Integrity and reproducibility

- The run report records `raw_inputs_unchanged: true`; manifests before and after are identical: MINDS-Libras `2139d927…1619455`, V-LIBRASIL `321ddbed…8f666c`.
- Source fingerprints were reused from feature 009 and checked against the model metadata. The run also compared source size/stat metadata before and after. The container mounts original data read-only. This was not a second full 65 GB hash pass.
- Output directory: `app/data/processed/robustness-experiment/20261207T002653068704Z/`.
- The full run report, CSV predictions, derivative lineage, and NPZ features are retained in that directory. Three earlier aborted/superseded attempt directories are retained with their execution-state records; they were not used for results and were not deleted.

## Acceptance review and limits

- **FR-001–FR-005 / SC-002**: only existing MINDS clips were read from a read-only raw mount; derivatives were temporary; lineage and before/after manifest evidence were persisted. V-LIBRASIL remained untouched.
- **FR-002 / SC-001**: four grouped folds kept train and held-out signers disjoint; all 800 originals received one clean held-out prediction; 160 held-out sources received all four paired derivative predictions.
- **FR-003–FR-006 / SC-003**: the four conditions are reported separately, and all listed metrics were recomputed from saved out-of-fold predictions with the recorded denominators. Metrics describe closed-set isolated-sign class prediction only.
- **FR-007–FR-008 / SC-004**: no real negative/mixed labels or temporal activity, Libras identity, linguistic quality, text-target, calibration, or abstention references are present in this run. Real-world false-positive and false-negative rates, calibration, abstention quality, sign activity, language identity, and readiness cannot be estimated from these positive-only synthetic probes. No readiness score, threshold, weight, or approval decision was produced.
- **FR-009**: candidate corpus metadata and intended scientific roles are in `specs/010-synthetic-visual-robustness/research.md`. No candidate has been acquired. Video rights and selective-download feasibility remain to be verified before any acquisition.
- **FR-010 / SC-005**: the current flat Python CLI and pinned processing container were used; no translation model or external dependency was added for this experiment.

## Candidate external evidence (not authorized or acquired)

| Candidate | Published scale / size | Access and intended role | Outstanding evidence before acquisition |
|---|---|---|---|
| Signing in the Wild | 1,120 vetted videos; 53.4 GB for all | Frame labels for signing, speaking with gestures, other, and unknown; best candidate for temporal sign/non-sign activity. | Repository does not state a video reuse license; YouTube availability, rights, and selective retrieval must be checked. |
| HMDB51 | 6,849 clips; about 2 GB | Official page states CC BY 4.0; generic actions can provide motion confounders. | Action classes do not certify absence of signing; select and manually inspect candidate labels before treating clips as negatives. |
| GESRes | 2,373 gesture annotations; 6.7 GB full repository | Licensed co-speech gesture subset could supply natural gesture confounders. | Per-video rights differ; determine exact licensed subset count/size and terms. |
| LSA64 | 3,200 videos; about 1.9 GB | Separate other-sign-language contrast set, never a non-sign class. | Official MIDUSI page says CC BY-NC-ND 4.0 and academic use only, while WOODS says CC BY-NC-SA 4.0. Resolve the conflict with the authors before any use; treated as unavailable for now. |
| Jester | 148,092 clips; 22.8 GB | Gesture and “no gesture” classes. | Research-use agreement; selective retrieval not yet confirmed. |
| GRW | 17,000+ semantic gesture clips; storage size unstated | Co-speech gesture and temporal localization candidate. | Video reuse rights and selective retrieval need verification; not a sign-language corpus. |
| YouTube-VIS 2019 | 2,883 videos; official page does not state size | Object/animal/background scene candidates. | Video reuse terms and relevance as sign-absent evidence need review. |

The candidate inventory is an exploratory, source-linked scan, not a systematic review. Primary-source verification corrected the GESRes citation to Hensel, Cheng, and Marsella; the official MIDUSI LSA64 page reports CC BY-NC-ND 4.0 while WOODS reports CC BY-NC-SA 4.0, so LSA64 is excluded pending resolution. Official GRW and YouTube-VIS pages do not state download sizes; earlier secondary size/count estimates are not treated as verified. Dataset names and scales are not substitutes for admissible examples with task-aligned labels. No dataset acquisition, license acceptance, or model-weight download occurred.

## Next dependency for the global evaluator

Feature 010 closes a controlled robustness diagnostic; it does not train the global hybrid readiness evaluator and does not create weights for that evaluator. A scientifically meaningful sign-vs-gesture/other evaluation still needs real, task-aligned negative/mixed references and suitable temporal labels. Signing in the Wild is the strongest identified candidate, but its video reuse rights and selective acquisition route are unresolved. Other-sign-language data must remain a distinct category. Continue local work that does not depend on those labels; request authorization only after presenting a verified acquisition proposal with source, license, quantity, estimated size, and intended use.


