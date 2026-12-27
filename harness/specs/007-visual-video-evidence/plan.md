# Implementation Plan: Visual Video Evidence for Readiness

**Branch**: `feature/007-perceptual-video-readiness` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/007-visual-video-evidence/spec.md`

## Summary

Extend the existing one-video preflight to collect FFmpeg `blurdetect` and `signalstats` metadata for deterministically sampled frames. Emit raw per-frame candidate observations and provenance in versioned JSON and Portuguese CLI output. No thresholds, learned score, region visibility, linguistic classification or readiness decision are produced.

## Technical Context

**Language/Version**: Python >=3.10, application `uv` environment.

**Primary Dependencies**: Existing Typer/Rich CLI, Python standard library, the already-declared NumPy where needed, and external FFmpeg filters `fps`, `blurdetect`, `signalstats`, `metadata`.

**Storage**: Reuse the derived single-video output path from feature 006; any process scratch data must be temporary, outside `data/raw`, and removed in `finally`.

**Testing**: `uv run python -m unittest discover -s dataset/tests -v` from `app/`; deterministic subprocess fakes and synthetic metadata only.

**Target Platform**: Windows and supported Python platforms with compatible external FFmpeg; current host has no `ffmpeg` on PATH, so real-tool integration is not locally available unless installed independently.

**Project Type**: Existing Python CLI, pragmatic flat hybrid architecture.

**Performance Goals**: One explicitly selected video per invocation, deterministic sample rate defaulting to 1 frame/second, existing bounded subprocess timeout; no batch scan.

**Constraints**: Preserve 4,886 raw videos, Stage 1/2 artifacts and manifests; no data reads/downloads, model inference/training, thresholds, score, decision, splits or raw-video mutation. The sample rate and filter values are processing parameters and remain scientifically unvalidated for Libras.

**Scale/Scope**: Sampled per-frame observations for one video; no corpus aggregation and no independent-frame statistical claims.

## Constitution Check

- **I. Reproducible data acquisition**: PASS. This does not acquire data; it records input hash, tool version, filters and sample rate.
- **II. Explicit application boundaries**: PASS. Code/tests remain in `app/`; harness artifacts remain in `harness/`; no architecture rewrite.
- **III. Testable and safe changes**: PASS. Fakes cover process output/failure, parser behavior, output path protection, no mutation and input change detection.
- **IV. Traceability and preservation**: PASS. Each observation has source and method provenance; original and Stage 1/2 artifacts remain read-only.
- **V. Maintainable simplicity**: PASS. A focused video visual metrics module owns filter invocation/parsing; existing report and CLI contracts are extended, not replaced.

**Dependency justification**: FFmpeg is already part of the app's external video toolchain. No new Python dependency or model file is required. Missing filters yield an explicit insufficient-evidence field state.

## Project Structure

```text
specs/007-visual-video-evidence/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/visual-video-evidence.md
├── checklists/requirements.md
└── tasks.md

app/dataset/src/libras_translation/
├── cli.py                         # extend the existing one-video inspect command
├── video_readiness.py             # add visual evidence to the existing report
└── video_visual_quality.py        # focused FFmpeg command/result parser

app/dataset/tests/
├── test_cli.py
├── test_video_readiness.py
└── test_video_visual_quality.py
```

**Structure Decision**: Reuse feature 006's single-video service/report and CLI. Add one small module for FFmpeg filter invocation and metadata parsing because it has a concrete tool-boundary responsibility. Do not create a model layer or change the flat architecture.

## Execution Plan

### Phase 0 — Contract and tool behavior

- Confirm existing feature 006 input safety, output contract and FFmpeg toolchain patterns.
- Fix the visual evidence fields, status semantics, sample-rate configuration and missing-filter behavior before implementation.
- Keep sign-relevant regions, visibility, occlusion, continuity and content dimensions explicitly not evaluated.

### Phase 1 — Candidate measurements

- Add a shell-free FFmpeg invocation using one explicit input and a deterministic `fps` setting.
- Parse per-frame timestamps, `lavfi.blur`, and `lavfi.signalstats` luma values; preserve nulls and field-specific failures.
- Capture tool version and record metric definitions/parameters.

### Phase 2 — Report and Portuguese CLI

- Integrate measurements into the versioned video readiness report under a separate `visual_observations` section.
- Add the explicit CLI option and Portuguese summary; retain existing output safety and no-overwrite behavior.
- Do not add an aggregate score or change global decision semantics.

### Phase 3 — Verification and closeout

- Run focused and full app tests using `uv`; use synthetic fixtures/fakes, no real corpus.
- Verify original hash, error behavior, JSON contract, CLI and unassessed status map.
- Refresh canonical Graphify and run harness preparation after tasks are recorded.

## Risks and Mitigations

- **FFmpeg version/filter differences**: identify executable/version, test parser against captured/fake formats, and mark unavailable or malformed metrics insufficient.
- **Sampling hides short events**: label sample rate on each observation and forbid continuity or linguistic claims from sparse samples.
- **Global measures hide local artifacts**: do not claim hands/face/body visibility, framing or occlusion from global luma/blur.
- **Blur metric is task/domain dependent**: report the raw candidate with method provenance; no cutoff or readiness interpretation.
- **Model performance correlation can be misread as causation**: no inference about future translation performance from these features.

## Complexity Tracking

No constitution violations or architecture exceptions.
