# Feature 008 Closeout — Human Reference Intake

**Date:** 2026-12-06  
**Branch:** `feature/008-human-reference-evaluator`  
**Feature status:** Draft  
**Scope:** Structural intake implementation only. No media access, annotation creation, model training/inference, split, score, or scientific approval.

## Delivered

- Added `libras-readiness-reference.v1` JSONL structural validation for one explicitly supplied file.
- Preserved construct-level human judgments, source/protocol provenance, intervals, declared confidence scale, uncertainty-note presence, and linked adjudication metadata without treating declarations as verified facts.
- Kept `MODEL_PREDICTION` outside human-reference counts and rejected unsupported evidence kinds.
- Preserved disagreement and temporal-alignment review states; no vote, consensus, or gold label is generated.
- Enforced task-conditional target semantics: required target proven absent → `FAIL`; required target unknown → `INSUFFICIENT EVIDENCE`; proven non-text task → `NOT APPLICABLE`.
- Added Portuguese `libras reference validate` CLI, atomic no-overwrite report output, raw-data path rejection, and privacy-conscious diagnostics.
- Updated the feature contract, data model, quickstart, and task evidence.

## Verification evidence

- Focused reference validator suite: 17 tests passed, including a regression test confirming unknown input field names are not echoed into reports.
- Focused CLI suite: 16 tests passed.
- Full application suite via `uv run python -m unittest discover -s dataset/tests -v`: 114 tests passed.
- `uv run libras reference validate --help`: command and options exposed successfully; this Windows console rendered some Portuguese accents with replacement glyphs, while CLI assertions passed in tests.
- `bun run core/scripts/verify-harness.ts prepare`: passed with 19 tasks done and 0 open.
- `bun run check`: passed.
- Graphify refresh completed naturally; no process was terminated and no lock was removed. The sibling app was extracted into canonical staging without LLM/API labeling, mapped to `app::` and `../app/`, and merged into `graphify-out/graph.json`. The canonical graph contains 16,873 nodes / 60,898 links, including 694 app nodes across 49 source files; a canonical query finds `annotation_reference.py` and `validate_annotation_file()`. Existing Graphify artifacts are preserved in `graphify-out/2026-12-06/pre-feature008-app-merge-20261206T185500/`. Existing label files were not overwritten; newly extracted app nodes have no assigned community labels, and the pre-merge HTML/report remain preserved in the snapshot. Final harness prepare/verify passed with 19/19 tasks complete.

## Scientific and operational limits

- Structural validity does not establish annotation correctness, annotator expertise, representativeness, sample adequacy, gold status, or scientific validity.
- The validator does not open videos or verify declared fingerprints against media.
- No specialist reference annotations or approved annotation manual were supplied. Training and empirical evaluator validation remain unsupported until qualified human annotation and study criteria are available.
- No existing dataset video, manifest/fingerprint, canonical Stage 1/2 result, or canonical EDA run was changed by this feature work.
- The implementation does not evaluate new videos or datasets and does not produce a readiness score.

## Disposition

The structural reference-intake increment is implemented and application-tested. Feature 008 remains **Draft**. The global goal remains active; scientific model training must wait for specialist references and an approved evaluation protocol.


## Acceptance traceability review

| Requirement group | Evidence and disposition |
|---|---|
| FR-001–FR-002, FR-011 | One explicitly supplied JSONL file; no video/dataset traversal. Source fingerprints remain declared, unverified claims. |
| FR-003–FR-005, FR-007, FR-009 | Human and prediction evidence kinds remain separate; independent judgments and disagreement remain visible; confidence scale provenance is retained; every report requires expert review. Unknown input field names and note contents are not echoed. |
| FR-006, FR-008 | Interval validation and task-conditional target semantics are implemented and covered by structural tests. |
| FR-010, FR-012–FR-016 | Output is structural-only, atomic/no-overwrite and outside raw; Portuguese CLI is tested; no score, split, model, or per-video manual-review requirement is introduced. |
| SC-001–SC-007 | Temporary fixtures verify safe projections, rejection of malformed records, preserved disagreement, prediction exclusion, required expert review, source immutability and offline `uv` test execution. These criteria establish contract behavior, not scientific validity. |


A especificação também foi alinhada ao comportamento implementado: registros `MODEL_PREDICTION` são excluídos da referência humana e geram o finding tipado `MODEL_OUTPUT_EXCLUDED` (não são tratados como erro estrutural). O Spec Kit `prepare` passou novamente com 19/19 tarefas concluídas.
