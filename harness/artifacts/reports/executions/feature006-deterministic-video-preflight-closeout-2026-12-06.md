# Feature 006 — Deterministic Video Preflight Closeout

**Date:** 2026-12-06  
**Feature state:** Draft  
**Review state:** READY FOR HUMAN REVIEW

## Delivered

- Added `libras video inspect --input <video> [--output <derived-directory>]` to the existing Python CLI.
- Added a versioned per-video JSON report with source provenance, SHA-256, raw and normalized technical metadata, probe status, stream count, and explicit per-dimension evidence states.
- Reused the existing shell-free `ffprobe` adapter and preserved its raw width, height, frame-rate, frame-count, duration, codec, and format observations.
- Added a 60-second subprocess timeout for primary and fallback probes, atomic no-overwrite report output, rejection of output under `app/data/raw/`, and input size/mtime/hash checks around the inspection.
- Kept visual/perceptual quality, signing activity, Libras identity, domain, text target, gloss-free suitability, leakage, and model compatibility as `NOT EVALUATED` or `INSUFFICIENT EVIDENCE`. Technical success does not imply linguistic readiness.
- Added English machine state codes and Portuguese terminal summary. Probe command arguments and `stderr` are not persisted in the report; the resolved source path remains present as provenance.

## Tasks and verification

- T001–T020 are complete.
- Full app suite: `uv run python -m unittest discover -s dataset/tests -v` — **82 passed**, 18.465 seconds.
- Harness preparation: `bun run core/scripts/verify-harness.ts prepare` — passed (16/20 tasks at that run; remaining tasks were graph refresh and closeout, subsequently recorded in `tasks.md`).
- Harness infrastructure: `bun run check` — passed.
- CLI help was exercised through `uv run libras video inspect --help`; CLI behavior and Portuguese output were asserted with `CliRunner`.
- No dataset analysis, model inference, training, score calculation, downloads, raw-video access, or changes to manifests were performed.

## Scientific and data limits

- This is a deterministic metadata preflight, not the hybrid evaluator or a scientific validation of any readiness dimension.
- Score state remains **NOT IMPLEMENTED / NOT VALIDATED**. Readiness thresholds, weights, perceptual/language metrics, and model capability remain pending scientific validation.
- Human annotation/reference evidence remains necessary to train and evaluate a future linguistic component. The command does not require human review for every new video, but this increment itself cannot make a linguistic decision.
- Existing Stage 1/2 evidence records 4,086 V-LIBRASIL and 800 MINDS-Libras videos, for 4,886 total. This task did not reread or rehash those data; those recorded counts and canonical artifacts were left outside the inspection workflow.
- No translation model was developed.

## Graphify follow-up

An active `graphify update .` process and `.rebuild.lock` were observed. The process completed on its own; no process was terminated and no lock was removed. The harness-root update did not scan the sibling app, so its code was extracted to temporary staging within the canonical `harness/graphify-out/`, assigned the existing `app::` node namespace and `../app/...` source paths, and merged into the canonical graph. At this recheck, the canonical graph has 16,550 nodes and 59,177 edges, including 567 app nodes across 45 source files; a canonical query finds the new CLI, service and probe path. No Graphify process or rebuild lock was active at the recheck. Graphify re-used saved labels without LLM calls; 12 labels whose community signatures changed were renamed by hub, while the prior graph/report/HTML/labels/manifest/build state are preserved under `graphify-out/2026-12-06/pre-app-subgraph-merge-20261206T172107/`. The earlier merge diagnostic recorded 26 nodes without `source_file`, 26 without `label`, and 50 code files without AST symbols; these warning counts were not recalculated after the subsequent refresh. No `app/graphify-out/` was created.

## Acceptance conclusion

The deterministic single-video increment satisfies its functional and safety checks and is ready for human review. The report does not claim automated video-content validity or training readiness. Feature 006 remains **Draft**; the global goal remains active. Later scientific validation still requires specialist human reference annotation for the linguistic component.
