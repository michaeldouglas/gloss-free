# Quickstart: Visual Video Evidence

## Prerequisite

A compatible FFmpeg executable with `fps`, `blurdetect`, `signalstats`, and `metadata` filters must be available. The command reports its version. Python dependencies are managed with `uv` from `app/`.

## Inspect one new video

```powershell
uv run libras video inspect --input C:\path\to\new-video.mp4 --visual-candidates --sample-fps 1.0
```

The command emits a Portuguese summary and versioned JSON under the documented derived-output path. Each frame record includes its timestamp and candidate blur/luma observations. No video frame is saved.

## Validate without existing corpus data

```powershell
uv run python -m unittest dataset.tests.test_video_visual_quality -v
uv run python -m unittest dataset.tests.test_video_readiness -v
uv run python -m unittest dataset.tests.test_cli -v
```

Tests use temporary inputs and fake FFmpeg output; they do not open the 4,886 existing videos or require network.

## Interpretation

Observations are not thresholds or proof of perceptual/linguistic quality. Use the contract for null/error semantics. Regional visibility, occlusion, continuity, signing activity, Libras identity, target quality and gloss-free suitability remain unassessed. No score or training decision is produced.
