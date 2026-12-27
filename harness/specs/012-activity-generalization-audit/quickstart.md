# Quickstart: Activity Detector Generalization Audit

Run from `app/` with `uv`. This command reads feature 011's processed feature cache and inventory only; it does not open videos or alter source datasets.

```powershell
uv run libras modelo avaliar-generalizacao `
  --features "data/processed/signing-activity/video-features-20261208T131300Z-full-v2.csv" `
  --inventario "data/processed/signing-activity/source-inventory-20261207T040200Z-full-v2.csv" `
  --modelo-base "model/signing-activity-experimental-20261208T131500Z-full-v2-r2.joblib" `
  --run-id "<run_id>" `
  --saida "data/processed/signing-activity/<run_id>"
```

The command must refuse a changed baseline hash, inventory/cache mismatch, overlapping groups/fingerprints, missing required fields, or any request that would include validation/test rows in fitting. It emits group-fold predictions, a JSON comparison report and a manifest. The comparison variant is fixed in the plan and does not tune `C`, weights or thresholds. Validation and test summaries are computed only after model configurations are frozen. Probabilities remain uncalibrated. No model is promoted by this command.
