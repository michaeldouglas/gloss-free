# Implementation Plan: Deterministic Readiness Preflight for Libras Videos

**Branch**: `feature/006-hybrid-readiness-validator` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/006-hybrid-readiness-validator/spec.md`

## Summary

Add a read-only single-video preflight to the existing Python `libras` CLI. Reuse the existing ffprobe normalization path, record observed technical facts with field-level provenance/status, and report content, perceptual, language identity and gloss-free translation as not evaluated/insufficient without human reference. Keep outputs in derived storage, preserve originals and canonical Stage 1/2, and add deterministic tests using temporary fixtures/fake probes. This is a bounded first increment; it does not implement the hybrid classifier, model adapter, Dataset Readiness Score or batch analysis.

## Technical Context

**Language/Version**: Python >=3.10 as declared in `app/pyproject.toml`; runtime `uv` environment.

**Primary Dependencies**: Existing Typer CLI, Rich output, standard library hashing/JSON/path handling, and existing `video_metadata.py` ffprobe wrapper. Do not add a dependency without a concrete need.

**Storage**: Derived report under `app/data/processed/video-readiness/<assessment_id>/`; never write beside input or inside `app/data/raw/`. Stable JSON contract plus optional Portuguese terminal summary.

**Testing**: `uv run python -m unittest discover -s dataset/tests -v` from `app/`; focused fakes and temporary files only, no network, no existing raw videos.

**Target Platform**: Windows local environment and supported Python platforms, subject to an installed `ffprobe` executable. Input videos are read-only.

**Project Type**: Existing Python CLI, pragmatic hybrid Flat Architecture.

**Performance Goals**: No benchmark target is set. One user-selected video per invocation; avoid unbounded batch work and provide a documented probe timeout/error path.

**Constraints**: Preserve 4,886 raw videos and Stage 1/2 canonical artifacts; no model download/inference/training, no thresholds, score, splits, manifest edits, batch scan, or video mutation. Use `uv`; source/tests/runtime config remain in `app/`. Every behavior change requires deterministic tests.

**Scale/Scope**: One local video per invocation; one JSON report per assessment; no corpus-wide aggregation in this feature.

## Constitution Check

- **I. Reproducible data acquisition**: Not an acquisition command. Preserve input identity/hash and method provenance so the inspection is reproducible; no network or Hub calls.
- **II. Explicit application boundaries**: PASS. Python implementation/tests/data stay in `app/`; no architecture rewrite; reuse existing flat modules and isolate only a concrete inspection/report responsibility.
- **III. Testable and safe changes**: PASS. Add deterministic tests for normal fields, missing/invalid metadata, probe errors, output protection and non-mutation using fakes/fixtures.
- **IV. Traceability and preservation**: PASS. Record input fingerprint, method/schema version and source fields; write derived output separately; raw files and canonical manifests are read-only.
- **V. Maintainable simplicity**: PASS. Extend existing Typer CLI and ffprobe utilities; no new framework or speculative model layer.

**Post-design recheck**: Same results. No new dependency, persisted manifest contract, architecture layer or access to source data is introduced.

## Project Structure

### Documentation

```text
specs/006-hybrid-readiness-validator/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/video-readiness-output.md
├── checklists/requirements.md
└── tasks.md
```

### Application

```text
app/dataset/src/libras_translation/
├── cli.py                         # add single-video preflight command in existing CLI
├── video_metadata.py              # reuse safe ffprobe probe/normalization
└── video_readiness.py             # new report/status composition if needed

app/dataset/tests/
├── test_video_metadata.py         # existing tests; extend only where needed
├── test_video_readiness.py        # deterministic report/schema/preservation tests
└── test_cli.py                    # command/error/Portuguese output tests or existing CLI test module

app/data/processed/video-readiness/<assessment_id>/
└── video_readiness.json           # derived report; never adjacent to original
```

**Structure Decision**: Keep the existing flat `libras_translation` package. A focused `video_readiness.py` is justified only for composing the new contract; no clean/hexagonal architecture. If existing helpers already cover part of this behavior, reuse them and omit a duplicate module.

## Execution Plan

### Phase 0 — Contracts and integration points

- Confirm current CLI command names and `video_metadata` output schema before editing; avoid overlap with `video validate-metadata` and dataset-level `video validate-quality`.
- Specify stable result schema/status semantics and output containment rule.
- Keep all metric thresholds and content judgements out of scope.

### Phase 1 — Single-video preflight core

- Implement only bounded local path validation, hashing, safe probe, normalization and evidence composition.
- No directory traversal, network, inference or raw corpus iteration.
- Add unit tests before/with behavior changes using temporary files and fake probe responses.

### Phase 2 — Portuguese CLI and report

- Add a command under the existing video command group with explicit one-file input.
- Provide human-readable Portuguese summary and JSON output with matching values/statuses.
- Guard output path so it cannot resolve to the original file or raw data location.
- Add CLI tests for success, invalid input, probe failure and output failure.

### Phase 3 — Verification and documentation

- Run focused tests and the documented application test suite through `uv`.
- Review output schema, non-mutation, deterministic fields and limitation statements.
- Run the appropriate harness verification only after Spec Kit tasks are complete; refresh canonical Graphify after code changes while preserving existing Graphify state.

## Risks and Mitigations

- **Existing dataset commands may appear similar**: keep the new operation single-video and context-limited; reuse technical probe but do not rewrite dataset-level validation.
- **Metadata may be mistaken for readiness**: label content/perceptual/task dimensions `NOT EVALUATED` or `INSUFFICIENT EVIDENCE`, include explicit interpretation limits, emit no overall GO or score.
- **Output may overwrite input**: resolve both paths before writing; reject same-file and raw input destinations; test these cases.
- **Probe backend behavior varies by system**: report executable errors, use bounded execution and document ffprobe prerequisite; tests fake the executable.
- **Potential privacy exposure in paths**: keep artifacts local and record the chosen path needed for provenance; avoid sending artifacts externally.

## Complexity Tracking

No constitution violations or architecture exceptions.
