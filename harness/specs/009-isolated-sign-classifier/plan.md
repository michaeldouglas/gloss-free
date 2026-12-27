# Implementation Plan: Experimental Isolated-Sign Classifier

**Branch**: `feature/009-isolated-sign-classifier` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

## Summary

Train a real, reproducible 20-class MINDS-Libras isolated-sign baseline using compact deterministic temporal visual features and scikit-learn. Evaluate it only through signer-grouped out-of-fold predictions, retain the final artifact in `app/model/`, and expose experimental predictions through the existing Portuguese CLI. This is one model component, not a dataset-readiness decision system.

## Technical Context

**Language/Version**: Python >=3.10, existing `uv` app.  
**Dependencies**: NumPy, pandas, scikit-learn, Pillow already pinned in the local image; FFmpeg/ffprobe already installed.  
**Storage**: Feature cache and evaluation outputs under `app/data/processed/isolated-sign-experiment/`; model and manifest under `app/model/`.  
**Testing**: `uv run python -m unittest discover -s dataset/tests -v` in app, plus actual container training and CLI inference.  
**Target**: Existing Python CLI and pinned Docker processing environment (CPU).  
**Architecture**: Current flat hybrid application; model package responsibility isolated under requested `libras_translation/model/`.  
**Scale**: 800 clips, 20 classes, 8 signers, 5 repetitions/class/signer.

**Design**: Decode a small fixed number of evenly spaced full-frame samples with FFmpeg; preserve aspect ratio by letterboxing; construct normalized grayscale spatial-gradient histograms plus consecutive-frame difference summaries. Fit a fixed-config linear SVM within each grouped training fold. Feature design and hyperparameters are experimental engineering choices, not literature-established optimal choices. Group all clips from each signer together; use deterministic 4-fold grouping, yielding 6 training and 2 held-out signers per fold. Use pooled OOF predictions for all generalization metrics. Fit a separate final classifier on all records for exploratory CLI predictions. Persist train/test signer membership and per-video OOF predictions. No tuning on held-out folds.

## Constitution Check

- I. Reproducible acquisition: PASS — no acquisition; existing declared revision/fingerprints recorded.
- II. Boundaries: PASS — source/tests under `../app`, Spec Kit under harness, flat-hybrid retained.
- III. Tests: PASS — deterministic tests plus real end-to-end experiment.
- IV. Traceability: PASS — read-only raw mount, source inventory and artifact hashes captured.
- V. Simplicity: PASS — classical baseline using pinned dependencies; no model framework added.

## Project Structure

```text
specs/009-isolated-sign-classifier/{spec.md,plan.md,research.md,data-model.md,quickstart.md,tasks.md}
app/dataset/src/libras_translation/model/{__init__.py,isolated_sign.py,features.py,experiment.py}
app/dataset/src/libras_translation/cli.py
app/dataset/tests/test_isolated_sign_model.py
app/data/processed/isolated-sign-experiment/   # derived-only features, fold predictions and report
app/model/                                      # serialized final baseline + metadata
```

## Phases

1. Verify local data paths, class/signer label integrity and provenance; implement versioned temporal feature extraction and test it on fixtures.
2. Execute the fixed 4-fold signer-grouped experiment; save OOF results and compute real metrics/uncertainty; train the separate full-data model artifact.
3. Add Portuguese CLI commands for train, video prediction, and directory prediction, using the same feature contract and clear experimental limitations.
4. Run actual single-file and directory inference, recompute metrics from predictions, run app tests and Spec Kit checks, refresh canonical Graphify and record exact evidence/limitations.

## Risks and Mitigations

- Small, controlled corpus and only 8 anonymous signers limit external validity; report per-signer outcomes and avoid broad claims.
- Full-frame low-resolution handcrafted features may miss fine handshape; preserve the full signer, report this as a limitation, and use empirical errors to guide future evidence requests.
- Closed-set predictions on negative/mixed or unseen domains can be confidently wrong; this feature does not accept unknown classes or provide readiness output.
- FFmpeg decode failures can create selection bias; stop on any failure in the fixed experiment rather than silently dropping examples.

## Research references

See [research.md](research.md). Literature supports temporal motion and signer-independent evaluation as relevant design concerns, but does not establish this feature representation or its performance for MINDS-Libras.
