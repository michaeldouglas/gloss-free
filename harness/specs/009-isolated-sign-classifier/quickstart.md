# Quickstart: Isolated-sign experiment

Run from `app/` through the existing pinned local processing container; no image build or network access is required. The container mounts `data/raw` read-only, `data/processed` writable, and `model/` writable.

```powershell
docker compose -f docker/video-processing/compose.yaml run --rm -T -e PYTHONPATH=/workspace/app/dataset/src video-processing python -m libras_translation.cli modelo treinar-isolados
```

The command validates all 800 annotation-to-file references, extracts/caches deterministic temporal features under `data/processed/isolated-sign-experiment/`, performs grouped OOF evaluation, writes actual predictions/metrics and fits the separate final artifact under `app/model/`.

Single-video and directory predictions use the same container CLI and the latest trained model:

```powershell
docker compose -f docker/video-processing/compose.yaml run --rm -T -e PYTHONPATH=/workspace/app/dataset/src video-processing python -m libras_translation.cli modelo prever-video --entrada /workspace/app/data/raw/minds-libras-raw/videos/01AcontecerSinalizador01-1.mp4
docker compose -f docker/video-processing/compose.yaml run --rm -T -e PYTHONPATH=/workspace/app/dataset/src video-processing python -m libras_translation.cli modelo prever-pasta --entrada /workspace/app/data/raw/minds-libras-raw/videos
```

Predictions are experimental closed-set isolated-sign class labels only. They do not detect whether signing is present, identify Libras, assess gloss-free suitability, determine translation targets, or issue readiness/approval. The displayed SVM margin is not a calibrated confidence.

Tests: run from `app/` with `uv run python -m unittest discover -s dataset/tests -p 'test_isolated_sign_model.py' -v`. For model quality, use the actual recorded signer-grouped OOF report; passing unit tests alone is not scientific performance evidence.
