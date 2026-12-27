# Research Notes — Deterministic Video Readiness Preflight

**Feature**: `006-hybrid-readiness-validator`  
**Date**: 2026-12-06  
**Purpose**: Record existing project behavior and contract decisions before implementation. This is a code/document inspection, not scientific validation.

## Existing application integration

- The application is the `libras` Python CLI, packaged through `app/pyproject.toml` and run with `uv`.
- The current command group is `libras video`.
- `libras video validate-metadata` validates metadata for a configured dataset against video probes and can create dataset-level derived artifacts.
- `libras video validate-quality` builds dataset provenance/quality artifacts and a dataset-level `GO`/`NO-GO`; this feature must not reuse that decision for per-video linguistic readiness.
- `dataset/src/libras_translation/video_metadata.py` constructs a shell-free ffprobe argument list, parses probe JSON and keeps raw values alongside normalized fields/statuses. Existing tests use controlled probes.
- `dataset/src/libras_translation/cli.py` already defines the Typer CLI, `video_app`, Portuguese help and output conventions. Add a distinct single-file workflow; do not rename or change existing dataset commands.
- Existing technical metadata validation has configurable FPS tolerance and its own contract. Those tolerances are operational for that validation, not readiness thresholds.

## Decisions

1. Input is one explicit video path. This avoids accidental scans of `data/raw/` and keeps the first increment useful for new user-supplied videos.
2. Technical observations reuse the existing ffprobe implementation and preserve raw+normalized values and field status. Missing values remain missing.
3. The preflight emits evidence and uncertainty, not a readiness score or global `GO`.
4. Content activity, language identity, domain and gloss-free task suitability remain `NOT EVALUATED`/`INSUFFICIENT EVIDENCE` until the later model/reference phase has valid human annotation and evaluation.
5. Output artifacts are derived, versioned JSON under a separate processed-data assessment directory. Do not alter the input or established raw/metadata-validation/EDA artifacts.
6. Tests use temporary files and fake probes only; no corpus access, downloads, model weights or network.

## Scientific boundary inherited from feature 005

The local corpora were documented in feature 005 as isolated-sign classification sources without a sentence target in the acquired local schema/documentation. A technical probe cannot establish that a new video contains Libras, continuous sign-language content or a valid Portuguese translation target. Gloss-free translation still requires textual supervision in its intended training context; this preflight cannot approve translation readiness.

The terms `PRESENT`, `LIBRAS`, `IN_DOMAIN`, `PASS`, `GO`, and confidence thresholds must not be emitted by the deterministic preflight as content judgements. The Dataset Readiness Score remains `NOT IMPLEMENTED / NOT VALIDATED`.

## Evidence reviewed

- Existing code: `app/dataset/src/libras_translation/cli.py`, `video_metadata.py`, and `pyproject.toml`.
- Existing feature contract: `specs/005-gloss-free-dataset-readiness/contracts/readiness-contract.md`.
- Existing specifications: `specs/003-validar-metadados-video` and `specs/005-gloss-free-dataset-readiness`.

No external literature search was needed to specify this deterministic technical preflight; no new scientific claim is introduced.
