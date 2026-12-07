# Implementation Plan: Synthetic Visual Robustness Experiment

**Branch**: `feature/009-isolated-sign-classifier` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

## Summary

Use the already acquired MINDS-Libras labels to run a true signer-grouped, out-of-fold robustness experiment. Each model sees only original videos from training signers. All 800 held-out originals receive clean predictions; a deterministic paired pilot of 160 sources (one per class×signer) receives blur, low-illumination, occlusion, and lower-frame-rate variants. Derived videos are temporary; compact feature arrays, predictions, hashes, parameters and failure records persist under `data/processed/`.

## Technical Context

**Language/Version**: Python 3.13 in the pinned app processing image; local CLI remains managed by `uv`.  
**Primary Dependencies**: Existing numpy, pandas, scikit-learn, joblib, Pillow, FFmpeg/ffprobe. No new dependency.  
**Storage**: `app/data/processed/robustness-experiment/<run_id>/`; source media remains under `app/data/raw/` and mounted read-only.  
**Testing**: `uv run python -m unittest` from `app/`; full experiment in the already available pinned Docker image.  
**Target Platform**: Existing Windows host + pinned Linux video-processing container.  
**Project Type**: Existing flat Python CLI package.  
**Performance Goals**: Bounded execution over the 800 MINDS examples using existing feature cache and four workers; report per-condition elapsed time.  
**Constraints**: No downloads, new dependencies, thresholds, model score, sign-activity claims, false-positive/false-negative claims, or raw media mutation. No crop/cut variants enter class-accuracy metrics because sign preservation is not guaranteed.

## Constitution Check

- Reproducible inputs, run identifier, source revision and content hashes: pass.
- App/harness boundaries and flat architecture: pass; one focused module under the existing model package.
- Deterministic tests, no network/data download: pass.
- Provenance and raw-data immutability: enforced with read-only mount and before/after source hashes.
- Existing Python/uv/FFmpeg toolchain and no unnecessary dependency: pass.
- Existing feature branch only; no commit or PR in this task.

## Research Decisions

1. Use MINDS only for this label-specific experiment because its annotation table provides verified class and signer fields. Record V-LIBRASIL as an existing positive source for future activity detection, but do not map its label schema into this 20-class benchmark.
2. Use a held-out signer protocol and derive only from held-out clips after the split is fixed. Never train on a derivative.
3. Apply FFmpeg filters to temporary copies, hash the encoded derivative and delete it after feature extraction. Persist its configuration and derived feature array.
4. Keep `blur`, `illumination`, `occlusion`, and `temporal_rate` as separate conditions. Do not combine effects in this first run.
5. Do not define a synthetic corruption as an unacceptable-video threshold. Report class prediction behavior only.
6. Do not report false-positive/false-negative rates, confidence calibration, abstention, language identification or readiness. They require real negative/mixed examples and suitable reference labels.
7. Record public-corpus/model candidates in the research notes. Acquisition and model-checkpoint downloads are outside the current feature.

## Project Structure

```text
app/dataset/src/libras_translation/model/robustness.py
app/dataset/tests/test_video_robustness.py
app/data/processed/robustness-experiment/<run_id>/
  derived-examples.csv
  predictions.csv
  robustness-report.json
  derived-features.npz
```

**Structure Decision**: Keep the current flat `libras_translation` package; reuse the existing model feature extractor, fold builder, inventory loader and classifier pipeline.

## Complexity Tracking

No constitution violations.
