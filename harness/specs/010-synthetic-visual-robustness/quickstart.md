# Quickstart: Synthetic Visual Robustness Experiment

Run from `app/` using the already available pinned processing container; do not build/pull the image or download datasets.

```powershell
docker compose -f docker/video-processing/compose.yaml run --rm video-processing libras modelo avaliar-robustez
```

The experiment writes a unique run directory under `data/processed/robustness-experiment/`. It checks source hashes before and after, validates signer-disjoint folds, materializes one derivative at a time in a temporary directory, stores derived features and provenance, and deletes temporary videos. It reports class metrics only for clean held-out originals and the four synthetic conditions.

The run does not download public data or model checkpoints, use network, alter `data/raw/`, generate negative labels, or emit readiness/FP/FN/calibration/abstention claims. Full CLI output and schema are defined in the feature contract.

