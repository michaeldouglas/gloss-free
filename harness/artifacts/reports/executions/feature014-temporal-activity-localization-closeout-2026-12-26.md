# Feature 014 — Temporal Activity Localization Closeout

**Date**: 2026-12-26 (America/Sao_Paulo)  
**Branch**: `feature/014-temporal-activity-localization`  
**Status**: implementation, frozen-inventory training, held-out CLI inference, application verification and Hugging Face publication are complete. The model remains experimental and is not scientifically validated.

## Delivered and executed

- Implemented the temporal landmark/flow sequence and window pipeline, fingerprint-keyed feature cache, conservative interval serializer, Portuguese CLI integration, training/evaluation path, controlled synthetic mixture derivation, and a standalone SDK published with the model.
- Frozen-inventory extraction run `20261225T204500Z-temporal-cache-duration-fix` selected 8,384 records; all 8,384 were cache hits, with 8,016 successful sequences, 368 `INSUFFICIENT_EVIDENCE`, and zero extraction errors. The manifest says raw sources were not written. It produced 40,906 windows: 39,830 included and 1,076 insufficient.
- Real training run `20261225T211000Z-temporal-v1` saved `app/model/signing-activity-temporal-experimental-20261225T211000Z-temporal-v1.joblib`, SHA-256 `fbb6fbd04e9a65337e72b7d4cd0446d13e7fc0550230540598e8c093e8b25009`. Metadata and model card label it `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`; its operating point is provisional and unvalidated, calibration is unavailable, and the readiness score is `NOT_IMPLEMENTED_NOT_VALIDATED`.
- Corrected synthetic run `20261225T211000Z-temporal-sar-v2` contains 2,915/2,915 `VERIFIED` mixtures: 1,947 train, 501 validation and 467 test. It records 5,830 parent entries with 5,830 unique parent hashes. All parents are `UNCHANGED`, no raw source was written, all derivative files exist, and all 2,915 derivative SHA-256 values match the manifest. The earlier failed derivation attempt is preserved separately and was not overwritten.
- The complete synthetic test split was assessed through the Docker Portuguese CLI using the saved temporal candidate. `assessment-test-467.jsonl` contains 467 unique records matching the test-only input map. Its SHA-256 is `7fe96207b0ae41f8a9d0dc381e1c4e9fa1f600efc100e423563d231a5d709f9e`. The audit is `app/data/processed/signing-activity-temporal/20261225T211000Z-cli-test-inference/inference-audit.json`.
- The 467 assessments contain 3,990 temporal intervals: 2,072 `CANDIDATE_ACTIVITY`, 754 `CANDIDATE_INACTIVE`, 1,118 `ABSTAINED`, and 46 `INSUFFICIENT_EVIDENCE`. All intervals are ordered and within their video duration. All abstained/insufficient intervals have null activity probability and `UNAVAILABLE` probability status.
- Readiness decisions on those 467 mixtures were 286 `REVISÃO NECESSÁRIA` and 181 `EVIDÊNCIAS INSUFICIENTES`; none were `ACEITO` or `REJEITADO`. Every record retains `SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO`.
- All 467 assessment input hashes match the staged inputs, original derivatives and synthetic manifest. The model hash reported in all 467 results matches the saved temporal model. All 934 unique raw parents were rechecked and match their manifest `sha256_before` and `sha256_after` values. The frozen feature 011 baseline model remains at SHA-256 `a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f`.
- Prior held-out positive MINDS-Libras and weak-negative HMDB51 original-video CLI results remain in `20261225T211000Z-cli-inference-fixed`. Those results are still explicitly weak-label/experimental evidence; the activity predictor does not establish Libras identity or text-target quality.

## Evaluation findings and limits

- On the locked parent test set, temporal balanced accuracy against inherited weak video labels was `0.9757869249`; the paired feature 011 baseline was `0.9929115345` on the same 1,862 parents. The temporal candidate did not outperform the baseline in this comparison.
- Test abstention coverage was `0.7929375454` (8,735 of 11,016 windows); conditional agreement with inherited weak window labels was `0.9966800229`. This is descriptive weak-label agreement, not calibrated accuracy.
- There were 20 HMDB weak-negative false-positive candidates and zero preliminary-positive false-negative candidates under the inherited labels. Expert-reference FPR and FNR remain `NOT_ESTIMABLE_NO_SPECIALIST_REFERENCES`.
- Source-domain confounding remains unresolved: the preliminary positive examples come from V-LIBRASIL/MINDS-Libras and the negative candidates from HMDB51. Held-out source/signer groups do not rule out camera, resolution, scene or acquisition shortcuts.
- HMDB action labels are weak negative candidates, not proof of absence of sign language. Video-level labels inherited by temporal windows do not provide gold temporal boundaries. The synthetic splice diagnostic uses a fixed window grid and is not ground truth.
- The temporal model detects candidate activity only. It does not identify Libras, validate text targets, or establish suitability for gloss-free translation. Without independent specialist references, no scientific accuracy claim for Libras identification, calibrated abstention, mixed-content boundary quality or readiness is available.

## Verification

- `uv run python -m unittest discover -s dataset/tests -q`: **216 tests passed in 11.706 seconds**. Pandas constant-input warnings were emitted by existing EDA tests; the suite passed.
- `uv run libras modelo validar --help`: confirms the Portuguese video/folder interface and optional `--atividade-temporal` argument.
- CLI batch audit: 467/467 IDs and records matched; model/input/derivative hashes matched; intervals and abstention serialization passed; no readiness decision was promoted to `ACEITO` by activity evidence.
- Harness convergence passed after publication and final task updates: 23 tasks done, zero open.
- Graphify incremental refresh succeeded under canonical `harness/graphify-out/`. The Archify hook still reports failure in `harness/artifacts/architecture/architecture-refresh.json`; it is recorded as a separate non-blocking architecture artifact issue.

## Hugging Face publication

The public model repository is [mdba/libras-temporal-sign-activity-detector](https://huggingface.co/mdba/libras-temporal-sign-activity-detector), final revision `0b4c7718ba54f6d9bb8505bab6df35106c33490d`. It contains 16 files: weights, metadata, model card, SDK/runtime, dependencies and MediaPipe assets; no raw videos or cache files are present. Remote weights match SHA-256 `fbb6fbd04e9a65337e72b7d4cd0446d13e7fc0550230540598e8c093e8b25009`.

The SDK imported the model from the public Hub and completed one-video inference without invoking the Typer CLI. The observed result retained experimental status and `SIGN_ACTIVITY_ALONE_CANNOT_PRODUCE_ACEITO`.

The model still requires independent specialist references and cross-source evaluation before any scientific accuracy or Libras-identification claim. No commit, pull request, new data download, raw-data modification, translation model, or readiness score was produced.
