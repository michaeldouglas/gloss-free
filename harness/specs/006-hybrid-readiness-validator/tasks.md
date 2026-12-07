# Tasks: Deterministic Readiness Preflight for Libras Videos

**Input**: Design documents from `/specs/006-hybrid-readiness-validator/`

**Prerequisites**: `spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/video-readiness-output.md`, `quickstart.md`.

**Tests**: Required for behavioral changes by the project constitution. Tests use temp files/fake probes and run through `uv` from `app/`; no raw corpus, network or model is used.

**Organization**: Tasks are ordered by shared foundation and independently testable user stories. The feature is bounded to one explicit video and deterministic metadata preflight.

## Phase 1: Setup and current-interface confirmation

**Purpose**: Confirm the existing CLI/probe integration and protect current behavior.

- [x] T001 Inspect existing `app/dataset/src/libras_translation/cli.py`, `video_metadata.py` and `app/dataset/tests/test_cli.py`; record exact existing command/test interfaces in `specs/006-hybrid-readiness-validator/research.md` without changing current dataset commands. **Evidence:** current `video validate-metadata`, `video validate-quality`, Typer `video_app`, and shell-free `build_probe_command()`/`normalize_probe_payload()` documented; no application file changed.
- [x] T002 [P] Add contract-shape and invalid/missing-field unit tests in `app/dataset/tests/test_video_readiness.py` based on `specs/006-hybrid-readiness-validator/contracts/video-readiness-output.md`. **Evidence:** schema-version, required technical fields, status maps, null-on-failure and no-score behavior asserted.

## Phase 2: Foundational result and safety behavior

**Purpose**: Provide the result contract and file-safety primitives required by all stories.

- [x] T003 [P] Add deterministic tests for input hashing, output path containment, and non-mutation using temporary files in `app/dataset/tests/test_video_readiness.py`. **Evidence:** tests confirm input SHA-256, raw-path rejection, mutation detection and non-overwrite behavior.
- [x] T004 Implement versioned inspection/evidence result types and status composition in `app/dataset/src/libras_translation/video_readiness.py` using the fields and invariants in `data-model.md`. **Evidence:** versioned JSON, field statuses, stream facts and dimension limits implemented.
- [x] T005 Implement input path validation, streaming SHA-256, resolved-path checks, and atomic derived output writing in `app/dataset/src/libras_translation/video_readiness.py`; reject output equal to input or under `app/data/raw/`. **Evidence:** confined paths, SHA-256 before/after check, atomic no-overwrite writer; exercised by temp-file tests.

## Phase 3: User Story 1 — Inspectar um vídeo novo (Priority: P1)

**Story goal**: Inspect one explicit video and report technical facts without touching other files.

**Independent test**: Invoke the core with a temporary input and fake ffprobe response; assert normalized values, raw values and source field status while verifying the input SHA-256 remains unchanged.

- [x] T006 [US1] Add probe composition tests for codec, dimensions, duration, FPS, frame count, multiple/missing streams and malformed probe results in `app/dataset/tests/test_video_readiness.py`. **Evidence:** focused suite checks successful fields, multiple streams and sanitized missing-stream/error results; metadata fixtures cover malformed/missing fields.
- [x] T007 [US1] Compose the single-video inspection using the existing safe probe/normalization functions from `app/dataset/src/libras_translation/video_metadata.py` in `app/dataset/src/libras_translation/video_readiness.py`; keep raw and normalized field values. **Evidence:** raw dimensions/rates/count/duration/codec/format propagated next to normalized fields.
- [x] T008 [US1] Add deterministic probe timeout, executable-missing, non-zero exit and JSON parse failure tests in `app/dataset/tests/test_video_metadata.py`. **Evidence:** four controlled subprocess outcomes tested; no real ffprobe execution required.
- [x] T009 [US1] Map probe errors to `PARTIAL`/`ERROR` results and Portuguese-safe diagnostic codes in `app/dataset/src/libras_translation/video_readiness.py` without persisting secrets or environment data. **Evidence:** report-level test confirms sanitized JSON excludes stderr and source path on failure.

## Phase 4: User Story 2 — Entender limites de prontidão (Priority: P1)

**Story goal**: Keep technical evidence distinct from perceptual and linguistic readiness.

**Independent test**: For every successful technical probe without human reference, assert that content, Libras identity, domain, gloss-free suitability and model status remain unassessed/insufficient, and no GO or score is present.

- [x] T010 [US2] Add tests for dimension statuses, interpretation limits and absence of score/global decision in `app/dataset/tests/test_video_readiness.py`. **Evidence:** all content/task dimensions asserted unassessed/insufficient; serialized output has no score or GO.
- [x] T011 [US2] Implement default `NOT EVALUATED`/`INSUFFICIENT EVIDENCE` states for perceptual quality, temporal suitability, sign activity, language identity, domain, text target, gloss-free suitability, leakage and model compatibility in `app/dataset/src/libras_translation/video_readiness.py`. **Evidence:** explicit dimension map and interpretation-limit list in every report.
- [x] T012 [US2] Add regression tests ensuring metadata, filename, extension, and isolated-sign class cannot produce `LIBRAS`, continuous-content, translation suitability, `GO` or score states in `app/dataset/tests/test_video_readiness.py`. **Evidence:** output is content-agnostic, file labels are never read, and no linguistic-positive state or decision field is emitted.

## Phase 5: User Story 3 — Usar saída humana e estruturada em português (Priority: P2)

**Story goal**: Integrate the preflight into the existing CLI with auditable JSON and clear Portuguese output.

**Independent test**: Invoke the CLI through its test runner with a fake probe; compare JSON and terminal values and verify Portuguese help/errors and non-zero exit behavior.

- [x] T013 [US3] Add CLI tests for success, invalid input, probe failure, output write failure, Portuguese help/summary and JSON output in `app/dataset/tests/test_cli.py`. **Evidence:** CliRunner covers success, required input/help, missing input, probe/write failures and report path; JSON content is asserted by core contract tests.
- [x] T014 [US3] Add one explicit single-video command under the existing `video_app` in `app/dataset/src/libras_translation/cli.py`, using a localized help name and requiring an input path; do not scan directories or call dataset-level validation. **Evidence:** `libras video inspect --input ...` calls only the single-video service.
- [x] T015 [US3] Implement matching Portuguese terminal summary, schema-versioned JSON output, derived output destination and non-zero error handling in `app/dataset/src/libras_translation/cli.py`. **Evidence:** CLI tests verify Portuguese summary, report location and error exit codes.
- [x] T016 [US3] Update `specs/006-hybrid-readiness-validator/contracts/video-readiness-output.md` and `quickstart.md` with the final command syntax and output contract after implementation. **Evidence:** command, derived path, timeout, file-safety behavior, schema shape and interpretation boundaries documented; illustrative values are explicitly not observed data.

## Phase 6: Polish and quality checks

**Purpose**: Verify safe behavior and preserve the project workflow.

- [x] T017 Run focused tests and the complete application suite using `uv run python -m unittest discover -s dataset/tests -v` from `app/`; fix failures and record exact results in the feature closeout. **Evidence:** final run passed 82 tests in 18.465 seconds; no corpus or network access.
- [x] T018 Run `bun run core/scripts/verify-harness.ts prepare` from the harness root and resolve feature-specific document/placeholder failures without relaxing genuine checks. **Evidence:** prepare passed with 16/20 tasks complete before final graph/closeout tasks were marked.
- [x] T019 Run `graphify update .` from the harness root after application code changes; inspect generated changes and preserve existing Graphify backups/labels. **Evidence:** because `.` does not scan the sibling `app/`, extracted its code to temporary staging under canonical `harness/graphify-out/`, prefixed nodes as `app::`, mapped sources to `../app/...`, merged the re-extracted source files into the canonical graph, and re-clustered while reusing saved labels. A final canonical query finds `inspect_single_video()`, `inspect_video()`, and `probe_video()`; current graph has 16,550 nodes and 59,177 edges, including 567 app nodes from 45 source files. Prior graph/report/HTML/labels/manifest/build-state are preserved in `graphify-out/2026-12-06/pre-app-subgraph-merge-20261206T172107/`. No `app/graphify-out/`, process termination, lock removal, or LLM labeling was used. **Merge-time Graphify warnings:** 26 nodes lacked `source_file`, 26 lacked `label`, and 50 code files produced no AST symbols in the earlier merge diagnostic; those warning counts were not recalculated after the subsequent refresh.
- [x] T020 Complete an internal acceptance review against FR-001–FR-012, SC-001–SC-007 and the constitution; record preserved counts/provenance, limits, and `NOT IMPLEMENTED / NOT VALIDATED` score state in `artifacts/reports/executions/`. **Evidence:** `artifacts/reports/executions/feature006-deterministic-video-preflight-closeout-2026-12-06.md`; T001–T020 are complete, including the sibling-app Graphify merge documented under T019.

## Dependencies & Execution Order

- Phase 1 establishes the interfaces and result tests.
- Phase 2 is foundational and must pass before user stories.
- US1 depends on T003–T005; it uses the existing ffprobe module rather than replacing it.
- US2 depends on the VideoInspection result contract and is deterministic without annotations.
- US3 depends on US1 and US2 so the CLI exposes a stable result, not an intermediate metadata-only success signal.
- Final checks depend on all stories; code updates require Graphify refresh and full app tests.

## Parallel Opportunities

- T002 can proceed alongside T001 because it follows the output contract and does not change code.
- T003 can proceed alongside T004 only if separate files are maintained; implementation must not be considered complete before tests pass.
- US2 and US3 must use the shared result contract; avoid parallel edits to the CLI/result module.

## Implementation Strategy

1. Complete interface confirmation and foundational contract/tests.
2. Deliver US1 as the MVP: one-file deterministic probe plus immutable source and derived JSON.
3. Add US2 status semantics before exposing the command, so output cannot imply content readiness.
4. Add US3 Portuguese CLI/report and exercise errors with fakes.
5. Run application tests and harness checks, refresh Graphify, then close this bounded feature.

## Notes

- Every task is limited to `app/` or this feature's Spec Kit artifacts, except the required execution closeout under harness artifacts.
- This feature does not train or evaluate the multimodal validator; human reference annotation is required before that later phase.
- No downloads, model weights, inference, dataset reads, score, thresholds, splits, or raw data mutation are included.

