# Quickstart — Deterministic Video Readiness Preflight

This feature adds a read-only single-video command to the current `libras` CLI.

## Prerequisites

- Application dependencies available in the existing `app/.venv` via `uv`.
- `ffprobe` available in `PATH` or an explicitly configured executable.
- One local video file the caller is authorized to inspect.

## Planned use

```powershell
cd C:\Users\mdbaa\development\Dissertacao\app
uv run libras video inspect --input <caminho-do-video> --output <diretorio-derivado>
```

The command inspects only the selected file, applies a 60-second timeout to each `ffprobe` operation, and writes a versioned JSON report under `data/processed/video-readiness/<assessment_id>/video_readiness.json`. It refuses output beneath `data/raw/`, never replaces an existing report, and checks that the input file did not change during inspection.

`SUCCESS` means the technical probe completed; it does not mean the video is ready. The command does not detect signing activity, identify Libras, assess gloss-free translation suitability, calculate a score, load a model, or scan existing datasets. Those dimensions remain `NOT EVALUATED` or `INSUFFICIENT EVIDENCE`.

## Verification

From `app/`:

```powershell
uv run python -m unittest discover -s dataset/tests -v
```

Tests use temporary files and fake probe responses; they do not access the 4,886 existing videos or network.

