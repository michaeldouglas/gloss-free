# Quickstart: Temporal Activity Candidate

This guide validates the temporal detector after implementation. It uses only existing data and local derived outputs; it does not download datasets or modify raw videos.

## Prerequisites

- Run commands from app/ using uv.
- The feature 011 inventory, source videos and baseline model are present and unchanged.
- The pinned video-processing container is available with raw data mounted read-only and processed output writable.
- Docker daemon availability is verified before processing.

## Unit tests

Run focused temporal tests:

    uv run python -m unittest discover -s dataset/tests -p "test_temporal_activity*.py" -v

Run the full application suite:

    uv run python -m unittest discover -s dataset/tests -v

Tests use small deterministic synthetic arrays and fixture videos. They must not download data or invoke inference over the full raw corpus.

## Prepare temporal features and controlled mixtures

Build and validate the pinned video-processing image first:

    docker compose -f docker/video-processing/compose.yaml config --quiet
    docker compose -f docker/video-processing/compose.yaml build video-processing
    docker compose -f docker/video-processing/compose.yaml run --rm -T video-processing ffprobe -version

Run temporal extraction only inside that container, using the frozen feature 011 inventory:

    docker compose -f docker/video-processing/compose.yaml run --rm -T video-processing python -m libras_translation.cli modelo extrair-atividade-temporal --inventario /workspace/app/data/processed/signing-activity/source-inventory-20261207T040200Z-full-v2.csv --run-id <novo-run-id>

After reviewing extraction counts and failures, derive same-partition controlled mixtures in the same run:

    docker compose -f docker/video-processing/compose.yaml run --rm -T video-processing python -m libras_translation.cli modelo derivar-misturas-temporais --inventario /workspace/app/data/processed/signing-activity/source-inventory-20261207T040200Z-full-v2.csv --run-id <run-id>

Both commands require the `activity-model` extra in the pinned image, write only under `data/processed/signing-activity-temporal/`, and leave `data/raw/` mounted read-only. They record source fingerprints, frozen partitions, group/reliability provenance, tool versions and failures. The current 1.0-second window duration is provisional and unvalidated.

The report must show source and reliability counts, exact parent fingerprints, frozen partitions, group/fingerprint overlap checks, tool versions, failures and raw-source integrity.

## Train and evaluate

Run the Portuguese training/evaluation command reported by the CLI help. It must:

1. Fit on train parents only.
2. Select candidate settings/operating points using validation only and mark them unvalidated against weak labels.
3. Evaluate the locked test partition once.
4. Save distinct model weights, metadata, predictions, metrics and a run manifest without overwriting feature 011 artifacts.
5. Report original and synthetic results separately.

## Inference

Use the existing Portuguese validator for a previously held-out video:

    uv run libras modelo validar --video "<held-out-video>" --atividade-temporal "<temporal-model>"

For a folder:

    uv run libras modelo validar --pasta "<held-out-folder>" --atividade-temporal "<temporal-model>"

Each video must receive its own ordered interval evidence and limitations. Folder output must not contain a dataset-level accept/reject decision or score.

## Uso como modelo Hugging Face independente da CLI

O repositório do modelo inclui pesos, metadados, assets MediaPipe e um SDK Python instalável. Depois da publicação revisada:

    git clone https://huggingface.co/<namespace>/libras-temporal-sign-activity-detector
    python -m pip install ./libras-temporal-sign-activity-detector/sdk

Em seguida, qualquer aplicação Python pode usar a API do modelo sem importar ou executar a CLI do projeto:

    from pathlib import Path
    from libras_translation.model.hub import TemporalActivityHubModel

    model = TemporalActivityHubModel.from_pretrained("<namespace>/libras-temporal-sign-activity-detector")
    one_video = model.predict_video(Path("video.mp4"))
    folder_results = model.predict_folder(Path("videos"))

O namespace ainda precisa ser escolhido no momento da publicação. Um repositório público dispensa token para inferência; repositórios privados/gated usam `HF_TOKEN` no ambiente.

## Expected interpretation

Temporal intervals are experimental candidate activity regions. Weak-label error counts are not expert-reference rates. Synthetic boundary agreement is not gold sign-boundary accuracy. A video with activity evidence alone cannot be accepted as Libras or as suitable for gloss-free translation.


