# Contract: Hybrid Readiness Assessment

## Commands

```text
uv run libras modelo validar --video CAMINHO_VIDEO --perfil-tarefa PERFIL.json [--referencias ANOTACOES.jsonl] [--visuais]
uv run libras modelo validar --pasta CAMINHO_PASTA --perfil-tarefa PERFIL.json [--referencias ANOTACOES.jsonl] [--visuais]
```

Existing `--video`, `--pasta`, `--modelo`, and `--saida` remain compatible. Default output is a new JSONL report under `app/data/processed/readiness-assessments/`. No output under data/raw or overwrite is allowed.

## Decision vocabulary

Canonical states are `ACCEPTED`, `REVIEW_REQUIRED`, `REJECTED`, and `INSUFFICIENT_EVIDENCE`, rendered in Portuguese as ACEITO, REVISÃO NECESSÁRIA, REJEITADO, and EVIDÊNCIAS INSUFICIENTES.

Each result includes rationale, evidence provenance/reliability, limitations, recommendations, missing required constructs, and model-validation status. Folder output contains per-video decisions and descriptive counts only.

## Evidence requirements

- Technical facts and visual candidate measures remain separate; missing tools mean unavailable.
- Activity predictions are experimental screening evidence and do not identify Libras or translation validity.
- Annotation structure stays unverified and EXPERT_REVIEW_REQUIRED; predictions do not count as references.
- A declared profile is not a validated label.
- In a task requiring supervised text, reviewed ABSENT fails; UNKNOWN remains insufficient; a proven non-text task is NOT_APPLICABLE.
- The current activity model cannot yield ACCEPTED. Acceptance requires independent validation for every applicable required construct.
- No uncalibrated probability cutoff, readiness threshold, weight, or score.

## Folder and safety behavior

Supported files are sorted and assessed independently. Item failures remain visible. Empty folders produce an explicit error. Outputs are versioned, created exclusively and atomically outside `app/data/raw/`; inputs/manifests are read-only. All user-facing output is Brazilian Portuguese.

## Per-construct evidence payload

Every JSONL video record contains `evidence.constructs`, with an entry for each supported readiness construct: `technical_metadata`, `visual_quality`, `sign_activity`, `language_identity`, `domain_status`, `text_target`, `task_suitability`, `temporal_suitability`, and `model_compatibility`. Each entry reports `status`, `source_kind`, `validated`, `review_status`, and `evidence_ids`. Missing constructs are explicit as `UNKNOWN`; a task that declares text unnecessary may report `NOT_APPLICABLE` for `text_target` with source `DECLARED_TASK_PROFILE`.

A model candidate plus missing task profile routes to `REVIEW_REQUIRED` so the candidate can be checked for language and task fit. Without a candidate, missing task context remains `INSUFFICIENT_EVIDENCE`. A structurally valid human-reference exchange is still a claim: claimed target absence for supervised translation and conflicting judgments require review, not automated rejection. Only independently validated target absence may fail that requirement.

`technical_inspection` and optional `visual_observations` retain component reports. If FFprobe/FFmpeg or another required runtime component is unavailable, that component remains `ERROR`/unavailable; it does not erase model evidence or establish linguistic content.
