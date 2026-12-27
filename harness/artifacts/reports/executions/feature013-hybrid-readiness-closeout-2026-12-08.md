# Feature 013 — Hybrid Readiness Integration Closeout

**Date**: 2026-12-08  
**Branch**: `feature/013-hybrid-readiness-integration`  
**Status**: implementation and bounded runtime integration verified; the activity model remains experimental and the readiness policy is not scientifically validated.

## Delivered

- Added `app/dataset/src/libras_translation/readiness_assessment.py` for versioned task-profile validation, evidence composition, per-video assessment, stable folder ordering, and exclusive JSONL output.
- Extended `uv run libras modelo validar` in Portuguese with `--perfil-tarefa`, `--referencias`, and `--visuais`, retaining `--video`, `--pasta`, `--modelo`, and `--saida`.
- Reports contain a provenance/status map for all nine readiness constructs. Technical/visual observations, experimental activity predictions, task declarations, and human-reference claims remain distinct.
- Added fail-closed decision composition. Experimental activity cannot satisfy acceptance; candidate activity requests review; missing language/target/task evidence remains visible; unreviewed target absence and conflicting references request specialist review; only validated target absence for a task requiring text can fail the target requirement.
- Folder output is per-video plus descriptive counts, with no dataset-level decision or score. Existing raw input paths are rejected as report destinations, and existing outputs are never overwritten.
- Updated the feature contract, data model, quickstart, research limitations, and task evidence.

## Verification evidence

- Focused readiness assessment tests: 23 passed.
- Full application suite: `uv run python -m unittest discover -s dataset/tests -q` — 178 tests passed in 30.155 seconds. Two existing pandas constant-input warnings were emitted in EDA tests; the suite completed successfully.
- `uv run libras modelo validar --help` lists the Portuguese hybrid options.
- Bounded real CLI run on the previously held-out processed fixture `data/processed/signing-activity/heldout-inference-fixture-20261207T033304Z/minds-positive.mp4` produced `REVISÃO NECESSÁRIA`. The classifier output stayed `ATIVIDADE DE SINALIZAÇÃO CANDIDATA`; status stayed `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`; language identity and text target stayed `UNKNOWN`; no score was produced. Report: `app/data/processed/readiness-assessments/feature013-heldout-smoke.jsonl`.
- Source SHA-256 in the assessment matched the post-run file hash: `24ffa81cb3a20b46036e875ea7f45da44306553efc5005db857938abafdd6015`.
- Runtime technical inspection returned `ERROR` (`ffprobe` unavailable). This leaves technical/visual evidence unavailable for the smoke run; it did not prevent model inference or become a readiness pass.
- HMDB51 archive SHA-256 remained `9e714a0d8b76104d76e932764a7ca636f929fff66279cda3f2e326fa912a328e`. Feature 011 and 012 model weights remained at their expected hashes: baseline `a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f`; unpromoted group-balanced candidate `f3d053642467d2df62e88807b087ce9dc89d4f8d34c059aec10442e9dd02ada0`.
- `bun run core/scripts/verify-harness.ts prepare` passed and reported 15 completed tasks with only T016 (converge) open.
- No raw data, canonical feature 011/012 model artifacts, or original dataset files were targeted for mutation. The smoke input was a pre-existing derived test fixture. No downloads, new splits, training, score calculation, commit, or PR were made for this feature.

## Scientific limits and remaining evidence

- The activity model is still based on preliminary positive source/task labels and weak HMDB candidates. Its probabilities are uncalibrated; this integration run is not an independent performance estimate.
- No specialist-reviewed references, false-positive/false-negative rates against gold labels, validated abstention operating point, or scientifically validated technical/perceptual thresholds are available.
- Runtime evidence can support triage and explicit uncertainty only. ACEITO remains unavailable with the current model and reference evidence.
- FFprobe/FFmpeg are absent from this environment, so this smoke did not demonstrate technical/visual evidence collection. The existing deterministic tests cover their failure and optional-measurement contracts.

## Requirement/task coverage

The Spec Kit requirement traceability is preserved: FR-001–FR-004 / SC-001–SC-002 map to T001–T002 and T005–T011; FR-005–FR-008 / SC-003–SC-004 map to T003–T004 and T012–T013; FR-009–FR-012 / SC-005–SC-006 map to T005–T016. Tasks T001–T016 are checked with implementation/test/documentation evidence. An initial convergence passed, refreshed the canonical Graphify graph, and reported only T016 open; after recording the result and closing T016, the final convergence was run to verify the complete task set.
