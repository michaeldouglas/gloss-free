# Contract: Synthetic Visual Robustness Experiment

## Command

`uv run libras modelo avaliar-robustez` runs against existing local MINDS-Libras data through the configured processing environment. No remote data or model is fetched.

## Outputs

Each unique run directory under `app/data/processed/robustness-experiment/` contains:

- `derived-examples.csv`: one record for each source-condition transformation, with parent and derivative hashes, parameters, fold and status.
- `predictions.csv`: 800 clean held-out predictions plus four transformed predictions for a deterministic, paired, class×signer-balanced sample of 160 held-out sources when successful.
- `derived-features.npz`: deterministic numeric vectors and row identities.
- `robustness-report.json`: per-condition denominators and actual class metrics, source/code/tool provenance, warnings and interpretation limits.

## Required invariants

1. Original video SHA-256 is identical before/after.
2. Training includes clean originals from training signers only.
3. Test predictions include each MINDS video exactly once per condition and never train on that video's signer.
4. Synthetic variants are never counted as real negative examples.
5. Crops/cuts are excluded until independent evidence confirms the sign remains present.
6. No threshold, weight, score, readiness decision, FP/FN, calibration, or abstention claim is emitted.
7. Failed transforms remain visible with status and are excluded only with explicit denominator reporting.

## Experimental conditions

Filter names and parameter values are recorded in each run. They are controlled probes, not accepted quality cutoffs:

- `blur`: box blur.
- `illumination`: reduced brightness.
- `occlusion`: fixed opaque rectangular overlay.
- `temporal_rate`: lower output frame rate.

The existing clean source is the control condition. All labels remain scoped to the existing isolated-sign class task.
