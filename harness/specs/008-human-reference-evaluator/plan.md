# Implementation Plan: Human Reference Intake for Readiness Evaluation

**Branch**: `feature/008-human-reference-evaluator` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/008-human-reference-evaluator/spec.md`

## Summary

Add a versioned JSONL contract and a read-only validator for specialist human reference judgments. Preserve each annotator's construct-specific labels, temporal evidence, uncertainty, and adjudication lineage. Produce only structural validation findings and expert-review status. No annotation, media inspection, model training, inference, calibration, split, score, or scientific readiness decision is included.

## Technical Context

**Language/Version**: Python >=3.10 in the existing `uv`-managed application.  
**Primary Dependencies**: Python standard library, existing Typer/Rich CLI; no new dependency justified.  
**Storage**: Caller-supplied JSONL annotation exchange; atomic derived JSON validation report outside `data/raw/`.  
**Testing**: `uv run python -m unittest discover -s dataset/tests -v` from `app/`, temporary records only.  
**Target Platform**: Existing Python CLI platforms.  
**Project Type**: Existing flat-hybrid Python application.  
**Performance Goals**: Bounded to one exchange file; no dataset/media traversal.  
**Constraints**: Preserve the 4,886 existing videos, Stage 1/2 canonical artifacts, manifests/fingerprints, and EDA run `20261107T190651Z-bacdbe5`; no training, inference, split or score.  
**Scale/Scope**: Schema validation and provenance checks only; no sample adequacy or scientific validity claim.

## Constitution Check

- **I. Reproducible data acquisition**: PASS. No acquisition occurs; input schema/protocol versions and declared source fingerprints are preserved.
- **II. Explicit application boundaries**: PASS. Python module/tests remain under `app/`; Spec Kit docs remain under `harness/`; no architecture rewrite.
- **III. Testable and safe changes**: PASS. Parser, duplicate, interval, output, and immutability behavior use deterministic temporary files.
- **IV. Traceability and preservation**: PASS. Every judgment keeps source/protocol/annotator provenance; original files and canonical data are read-only.
- **V. Maintainable simplicity**: PASS. One narrow validator module and one Typer command are sufficient; no model framework or annotation platform is introduced.

## Project Structure

```text
specs/008-human-reference-evaluator/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/reference-annotation.jsonl.md
├── checklists/requirements.md
└── tasks.md

app/dataset/src/libras_translation/
├── cli.py                         # add reference validation command
└── annotation_reference.py        # parse and structurally validate exchange records

app/dataset/tests/
├── test_cli.py                    # Portuguese command behavior
└── test_annotation_reference.py   # schema, provenance, disagreement and safety
```

**Structure Decision**: Keep the current flat package. Add only a focused JSONL contract/parser module; do not create a model layer or annotation UI.

## Execution Phases

### Phase 0 — Contract and baseline

Confirm accepted construct vocabularies and target semantics from feature 005; confirm CLI conventions from feature 006/007. Do not inspect videos or re-run existing dataset analyses.

### Phase 1 — Record model and structural rules

Define a versioned record contract; test valid/invalid JSONL, source identifiers, record uniqueness, label vocabulary, optional confidence-scale provenance, temporal interval shape, and evidence-kind separation.

### Phase 2 — Read-only validation service

Implement one-file parsing and a structural report. Preserve individual judgments and disagreements. Keep expert review and scientific adequacy explicitly required and outside this command. Atomic report writing must reject overwrites and destinations under `data/raw/`.

### Phase 3 — Portuguese CLI and documentation

Add `libras reference validate --input ... [--output ...]`. Report structural status, record errors, unresolved disagreements, expert review requirement, and interpretation limits. Do not read source videos or generate splits.

### Phase 4 — Verification and closeout

Run focused/full app suites via `uv`, Spec Kit prepare/verify, and canonical Graphify refresh after code changes. Close the feature while leaving model training blocked until an expert-approved reference package is supplied.

## Risks and Mitigations

- **Schema validity mistaken for gold quality**: output calls itself structural validation only; expert approval is a separate recorded artifact.
- **Automatic predictions leaking into reference**: reject them by evidence kind and test that they cannot count as human references.
- **Disagreement hidden by aggregation**: preserve one judgment per record and never vote/adjudicate automatically.
- **Confidence values compared across scales**: require scale provenance and prohibit cross-scale aggregation.
- **Declared source provenance mistaken for verified media identity**: mark fingerprint as declared/unverified; do not open videos in this feature.
- **Training starts without an adequate reference**: no training command is added; future training must require a separate expert-approved package and protocol.

## Complexity Tracking

No constitution violations or architecture exceptions.
