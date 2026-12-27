# Feature 014 — Temporal Activity Localization Progress

**Date**: 2026-12-25 (America/Sao_Paulo)  
**Branch**: `feature/014-temporal-activity-localization`  
**Status**: T018 complete; the bounded held-out CLI batch for T019 is running. The model remains experimental and is not scientifically validated.

## Completed in this checkpoint

- Frozen-inventory temporal extraction run `20261225T204500Z-temporal-cache-duration-fix` selected 8,384 inventory records and reused 8,384 fingerprint-keyed cache entries. It produced 8,016 successful sequences, 368 `INSUFFICIENT_EVIDENCE` sequences, and zero extraction errors. Its manifest states that raw sources were not written.
- The sequence table contains 40,906 windows, of which 39,830 were included and 1,076 retained as insufficient evidence. Labels remain inherited weak video-level labels, not human-reviewed window ground truth.
- A real scikit-learn temporal window model was trained in run `20261225T211000Z-temporal-v1`. Its weights are `app/model/signing-activity-temporal-experimental-20261225T211000Z-temporal-v1.joblib`, SHA-256 `fbb6fbd04e9a65337e72b7d4cd0446d13e7fc0550230540598e8c093e8b25009`. The model card and metadata label the model experimental, the candidate operating point unvalidated, calibration unavailable, and the readiness score `NOT_IMPLEMENTED_NOT_VALIDATED`.
- On the locked parent test set, balanced accuracy against inherited weak video labels was 0.9757869. The paired feature 011 baseline reached 0.9929115 on the same 1,862 parents. These values are descriptive weak-label comparisons; the temporal candidate did not outperform that baseline in this comparison.
- The temporal test abstention curve accepted 8,735 of 11,016 windows (79.29% coverage); conditional agreement with inherited weak window labels was 0.99668. This is not calibration and is not an expert accuracy estimate. There were 20 HMDB weak-negative false-positive candidates and zero preliminary-positive false-negative candidates under inherited labels. Expert-reference FPR and FNR remain `NOT_ESTIMABLE_NO_SPECIALIST_REFERENCES`.
- The first synthetic-mixture attempt `20261225T211000Z-temporal-v1` is preserved with 689 verified and 478 invalid records. The invalidation was diagnosed as sample-aspect-ratio mismatch at FFmpeg concatenation. The normalizer now applies square sample aspect ratio, and the corrected run is separate; the earlier files were not overwritten.
- Corrected mixture run `20261225T211000Z-temporal-sar-v2` has 2,915 pair records, all `VERIFIED`: 1,947 train, 501 validation, 467 test. It contains 5,830 parent records with 5,830 unique parent SHA-256 values. All parent integrity entries are `UNCHANGED`, `raw_sources_written` is false, all 2,915 derivative files exist, and each derivative hash matches its manifest record.
- The existing held-out positive MINDS and weak-negative HMDB CLI checks completed in `20261225T211000Z-cli-inference-fixed`. Results remain separate from readiness acceptance; the temporal detector only emits candidate intervals and abstentions.

## Verification run

- Full application suite: `uv run python -m unittest discover -s dataset/tests -v` — 215 tests passed in 14.412 seconds. Existing pandas constant-input warnings occurred in EDA tests; the suite completed successfully.
- `uv run libras modelo validar --help` exposes the Portuguese video/folder options, optional `--atividade-temporal`, output, task-profile, references, and visual evidence switches.
- The detector and readiness tests retain fail-closed behavior: candidate activity does not by itself identify Libras, validate a text target, or change the readiness decision to `ACEITO`.

## Current T019 work

The corrected run's 467 `partition=test` mixtures were isolated in `app/data/processed/signing-activity-temporal/20261225T211000Z-cli-test-inference/` with a separate input map. Docker CLI inference is running against this test-only folder and the saved experimental temporal model. The container is healthy and CPU-active; there is no per-video progress output because the CLI publishes its JSONL atomically at completion. The current runtime estimate is approximately 2–3 hours, based on the observed per-video path. The result file is planned as `assessment-test-467.jsonl`; T019 remains open until its complete output is audited for count, interval bounds/order, provenance, model/source hashes, abstention serialization, and unchanged readiness-decision semantics.

## Scientific limits and unresolved work

- The source-domain confound is unresolved: positive preliminary labels come from V-LIBRASIL/MINDS-Libras and weak-negative candidates come from HMDB51. Held-out source/signers do not rule out camera, resolution, scene, or acquisition shortcuts.
- HMDB51 action categories are only weak-negative candidates; they are not proof that every clip has no sign language. Window labels inherit video-level weak labels and do not establish temporal ground truth.
- No specialist-reviewed references exist for estimating expert false-positive/false-negative rates, sign-language identity, or mixed-content boundary accuracy. The model does not identify Libras and does not determine gloss-free translation readiness.
- Probabilities are uncalibrated; the abstention margin and video operating point are exploratory and unvalidated. No readiness score is implemented or calculated.
- T019 remains running. T020/T021 closeout/convergence remain open until the held-out CLI artifact is complete and audited. T023 Hub publication remains gated by evidence-backed license review and an available non-exposed credential; the previously exposed token is not reused.
- No data download, raw-data modification, baseline-model rewrite, commit, or pull request was performed in this checkpoint.
