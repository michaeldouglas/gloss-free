# Tasks: Visual Video Evidence for Readiness

**Input**: Design documents from `/specs/007-visual-video-evidence/`

**Prerequisites**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/visual-video-evidence.md`, `quickstart.md`.

**Tests**: Required by the project constitution for behavioral changes. Use deterministic fakes and temporary inputs through `uv`; no real corpus, network, model or GPU.

**Organization**: Tasks are dependency ordered and grouped by the three independently testable user stories.

## Phase 1: Setup and current-contract confirmation

**Purpose**: Preserve feature 006 behavior and identify reusable FFmpeg and report interfaces.

- [x] T001 Inspect `app/dataset/src/libras_translation/video_readiness.py`, `video_metadata.py`, `cli.py`, their tests, and feature 006 contract; record reuse points and exact state vocabulary in `specs/007-visual-video-evidence/research.md`.
- [x] T002 Confirm available local FFmpeg filter metadata through tool documentation and existing app toolchain patterns; record that runtime FFmpeg is absent from the current PATH and design tests around fakes in `specs/007-visual-video-evidence/research.md`.

## Phase 2: Foundational visual-evidence contract

**Purpose**: Fix machine-readable candidate/status semantics before measurement implementation.

- [x] T003 [P] Add schema and status tests for frame timestamp, blur candidate, luma values, null-on-missing, provenance, and no score/decision in `app/dataset/tests/test_video_visual_quality.py`.
- [x] T004 [P] Verify the report entity and JSON example satisfy `specs/007-visual-video-evidence/data-model.md` and `contracts/visual-video-evidence.md`; remove any field that could imply score or readiness.

## Phase 3: User Story 1 — Inspect candidate visual observations (Priority: P1) — MVP

**Goal**: Produce deterministic per-sampled-frame blur and luminance observations for one explicitly selected video.

**Independent Test**: Feed deterministic fake FFmpeg metadata for a temporary input; confirm frame timestamps/indexes and candidate values round-trip into the report and source SHA-256 is unchanged.

### Tests for User Story 1

- [x] T005 [P] [US1] Add parser tests for multiple frame blocks, numeric values, missing timestamp, missing `lavfi.blur`, missing luma tags, malformed lines, and repeated timestamps in `app/dataset/tests/test_video_visual_quality.py`.
- [x] T006 [US1] Add subprocess-runner tests for success with tool version, unavailable executable/filter, non-zero exit, timeout, malformed output and sanitized diagnostics in `app/dataset/tests/test_video_visual_quality.py`.

### Implementation for User Story 1

- [x] T007 [US1] Implement `FrameObservation` and field-level candidate/error states in `app/dataset/src/libras_translation/video_visual_quality.py` from `data-model.md`.
- [x] T008 [US1] Implement shell-free FFmpeg invocation with one explicit input, recorded sample FPS, blurdetect/signalstats/metadata filters, bounded timeout, tool-version provenance and error mapping in `app/dataset/src/libras_translation/video_visual_quality.py`.
- [x] T009 [US1] Implement robust parsing of FFmpeg frame metadata into timestamped blur and luma observations without inventing missing values in `app/dataset/src/libras_translation/video_visual_quality.py`.

## Phase 4: User Story 2 — Understand interpretation limits (Priority: P1)

**Goal**: Ensure candidate measurements cannot imply human-perceived, regional, linguistic or task readiness.

**Independent Test**: Serialize a successful fake measurement and assert that framing, regional visibility, occlusion, continuity and all language/task dimensions remain unassessed and no overall decision or score field exists.

### Tests for User Story 2

- [x] T010 [P] [US2] Add report tests for required scientific-validation label, interpretation limits, unassessed region/content dimensions, absence of score/GO, and partial status on metric failure in `app/dataset/tests/test_video_readiness.py`.

### Implementation for User Story 2

- [x] T011 [US2] Integrate `visual_observations` and explicit unassessed dimensions into the existing report in `app/dataset/src/libras_translation/video_readiness.py` while preserving all feature 006 fields and safety invariants.

## Phase 5: User Story 3 — Use Portuguese CLI and versioned report (Priority: P2)

**Goal**: Let researchers request and save candidate observations with clear Portuguese output.

**Independent Test**: Call the existing Typer CLI with a fake FFmpeg runner and temporary input; verify help, summary, JSON version, derived output path, invalid sample rate and non-zero errors.

### Tests for User Story 3

- [x] T012 [P] [US3] Add CLI tests for the visual-candidate flag, sample-rate validation, Portuguese summary, output write failure, tool failure and preservation of existing technical-only mode in `app/dataset/tests/test_cli.py`.

### Implementation for User Story 3

- [x] T013 [US3] Extend the existing `libras video inspect` command with an explicit visual-candidates option and sample-rate parameter in `app/dataset/src/libras_translation/cli.py`; do not add batch or directory traversal.
- [x] T014 [US3] Update `specs/007-visual-video-evidence/contracts/visual-video-evidence.md`, `specs/006-hybrid-readiness-validator/contracts/video-readiness-output.md`, and `specs/007-visual-video-evidence/quickstart.md` with the implemented syntax, schema version, metric keys, null/error behavior and limitations.

## Phase 6: Polish and verification

- [x] T015 Run focused and full app suites through `uv` from `app/`; record exact commands/results in `artifacts/reports/executions/feature007-visual-video-evidence-closeout-2026-12-06.md`.
- [x] T016 Run `bun run core/scripts/verify-harness.ts prepare` and `bun run check`; resolve genuine feature-specific issues without relaxing checks.
- [x] T017 Refresh and inspect the canonical Graphify output after app code changes; preserve existing graph snapshots, labels, stashes, raw data, manifests and all Stage 1/2 artifacts.
- [x] T018 Complete an internal acceptance review against FR-001–FR-014 and SC-001–SC-006; record runtime prerequisite, non-validation limits and task statuses in `artifacts/reports/executions/feature007-visual-video-evidence-closeout-2026-12-06.md`.

## Dependencies & Execution Order

- Phase 1 precedes all implementation.
- Phase 2 locks the result contract; T005–T009 implement US1 after the foundational contract.
- US2 uses the result from US1 and must pass before exposing the CLI change in US3.
- Final checks depend on US1–US3 and all document updates.

## Parallel Opportunities

- T003 and T004 may proceed in parallel because they edit different files.
- T005 and T006 are in one test file and will be executed sequentially.
- T010 and T012 are separate test files and may proceed in parallel after the result contract is stable.

## Implementation Strategy

1. Complete setup and freeze the evidence schema.
2. Deliver US1 parser/tool adapter with fakes before wiring any user-facing behavior.
3. Deliver US2 status semantics and verify no readiness inference.
4. Deliver US3 Portuguese CLI and output only after the core report is stable.
5. Run app tests and harness checks, refresh canonical Graphify, then close this bounded increment.

## Notes

- All application changes stay under `app/`; all Spec Kit/report changes stay under `harness/`.
- No real video from either existing corpus will be accessed.
- No model, score, threshold, weight, prediction, split, dataset change or translation model is part of this feature.
