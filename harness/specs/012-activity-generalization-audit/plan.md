# Implementation Plan: Activity Detector Source and Signer Generalization Audit

**Branch**: `feature/012-source-generalization` | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)

## Summary

Use the frozen feature 011 feature cache and training partition to compare the original 19-feature logistic regression with one predetermined group-balanced sample-weight variant. Run leave-one-positive-signer-group-out folds for diagnostic positive recall, preserving HMDB candidate reliability and keeping validation/test rows out of fitting. Report the two candidates by group, then evaluate both frozen configurations on validation and the candidate once on the already locked test partition. Keep feature 011 weights as the sole reference; no candidate becomes the CLI default in this feature.

## Technical Context

**Language/Version**: Existing application Python 3.13 environment managed by `uv`.
**Primary Dependencies**: Existing pandas, NumPy, scikit-learn and joblib dependencies; add no dependency.
**Storage**: Read existing feature cache/manifests from `app/data/processed/signing-activity/`; write run-scoped diagnostics to a new `app/data/processed/signing-activity/<run_id>/`; save a separate optional experimental candidate under `app/model/`.
**Testing**: `uv run python -m unittest` from `app/`; deterministic tiny feature fixtures only; run complete `uv run python -m unittest discover -s dataset/tests` for acceptance.
**Target Platform**: Windows, existing `uv` runtime.
**Project Type**: Existing flat hybrid Python CLI package; no new architecture layer.
**Performance Goals**: Complete group-fold fitting over the existing cached 8,384 selected rows with reproducible per-group prediction records; no latency or accuracy target is asserted.
**Constraints**: No new download, video decoding, extraction, label edits, raw-data changes, translation model, readiness score, threshold calibration, or scientific-validity claim. Preserve baseline weight hash and feature 009/010 artifacts. Only training-partition rows enter LOPO fitting. Validation/test are locked against fitting; validation is a diagnostic after fixed configs, and the test is opened once after the two configs are frozen.
**Scale/Scope**: 7 positive signer groups in the training partition (6 MINDS and 1 V-LIBRASIL), with source-video-grouped HMDB weak candidates. V-LIBRASIL has only 3 groups total and MINDS has 8, limiting population inference.

## Constitution Check

- Reproducibility: frozen feature/inventory hashes, deterministic group order and seed, software versions, run manifest, and predictions are recorded.
- Boundaries: all code/tests stay under `app/`; reports stay under `harness/`; no raw input writes; no second Graphify directory.
- Tests: deterministic tests cover group folds, class missingness, group weights, and baseline preservation.
- Traceability: preliminary-positive and HMDB weak-negative reliability are preserved in every metric.
- Maintainable simplicity: add one focused evaluation module in the existing model package; do not add a layer or runtime dependency.
- Exception: this training/evaluation uses the existing host `uv` environment and processed feature files; raw video is never opened by this feature.

## Research Decisions

1. Preserve the full-v2 checkpoint as historical baseline and compare it byte-for-byte before/after.
2. Use leave-one-positive-signer-group-out only over the frozen training partition. Namespacing prevents `user_id` or articulator IDs from different datasets colliding.
3. Keep each HMDB source-video group together. HMDB candidates remain negative candidates, not reviewed non-signing evidence.
4. Compare only two fixed configurations: baseline and one group-balanced variant with per-row weight `class_row_count / (class_group_count × rows_in_group)`. Positive groups are source-namespaced signer IDs; HMDB candidate groups are source-video groups. Keep the baseline `class_weight="balanced"`; sample weights equalize group mass within each class.
5. Do not tune weights, C, or thresholds in the LOPO/validation/test outputs. Keep C=10 and seed from feature 011; candidate output is diagnostic and never promoted.
6. On signer-only held-out folds, report positive recall and support; negative-class metrics are not estimable because no held-out Libras-domain negatives are available. Report HMDB weak-negative diagnostics only where HMDB rows are held out by the frozen validation/test split.
7. Published signer-independent research motivates the evaluation design, but its datasets/tasks/metrics do not validate this detector or transfer a target threshold.
8. If group counts or label support are too small for interpretation, report per-group results without inferential confidence intervals or a superiority conclusion.

## Project Structure

```text
app/dataset/src/libras_translation/model/
  activity_generalization.py          # grouped folds, weighting, paired report
app/dataset/src/libras_translation/cli.py
app/dataset/tests/
  test_activity_generalization.py
app/data/processed/signing-activity/<run_id>/
  generalization-fold-predictions.csv
  comparison-report.json
  run-manifest.json
app/model/
  signing-activity-group-balanced-experimental-<run_id>.joblib (only if exported)
  matching .json metadata (only if exported)
harness/specs/012-activity-generalization-audit/
  research.md, data-model.md, quickstart.md, tasks.md
```

**Structure Decision**: Keep evaluation next to the existing experimental detector under `model/`; preserve flat architecture and use the current CLI only for reproducible execution of this experiment. Do not alter default inference or baseline metadata.

## Risks and Controls

- **Few signer groups**: publish individual group counts and results; describe macro summaries as within-corpus diagnostics, not population estimates.
- **Missing negative Libras-domain videos**: cannot estimate specificity on a held-out Libras signer/source; explicitly mark it not estimable.
- **Noisy labels**: preserve reliability labels and name all errors as conditional on declared labels.
- **Selection leakage**: no config is selected from the new test results; both configs are frozen before one-time candidate test evaluation.
- **Group balance instability**: a fixed sample-weight rule may over-weight small groups. Report all group support and keep the baseline unchanged.
- **Source-domain shortcuts**: landmark input and grouped testing reduce some shortcuts but do not prove their absence; domain-specific negatives are missing.

## Complexity Tracking

No architecture or dependency violation. Sample weighting is the only model change and directly tests the observed signer-group imbalance hypothesis.

