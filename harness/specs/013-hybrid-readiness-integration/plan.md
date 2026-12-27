# Implementation Plan: Hybrid Gloss-Free Readiness Evidence Integration

**Branch**: `feature/013-hybrid-readiness-integration` | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/013-hybrid-readiness-integration/spec.md`

## Summary

Extend the current Portuguese activity-validation command into an evidence composer for one video or a folder. Reuse features 006–008 and 011–012. Keep every signal's provenance and reliability separate; emit a conservative decision, rationale, evidence, limitations, and next action. Current model is experimental and cannot satisfy acceptance-required constructs.

## Technical Context

**Language/Version**: Python 3.13 via uv.  
**Primary Dependencies**: Existing Typer, pandas, NumPy, scikit-learn, joblib, and MediaPipe. No new dependency planned.  
**Storage**: Read local video/profile/reference inputs; write new reports under `app/data/processed/readiness-assessments/<run_id>/`.  
**Testing**: Deterministic unittest fixtures/fakes; focused and full suites via `uv run` from app/.  
**Target Platform**: Windows desktop. FFmpeg/ffprobe are optional external tools; they are currently absent from PATH.  
**Project Type**: Existing flat hybrid Python CLI.  
**Performance Goals**: One independent report per supported video; no unmeasured latency objective.  
**Constraints**: Raw media and canonical manifests immutable. No relabeling, splits, training, score, weights, or unvalidated thresholds.  
**Scale/Scope**: One explicit video or a user-selected recursive folder per command.

## Constitution Check

- Provenance and reproducibility: PASS; reports include input hash and component/model identities.
- App/harness boundary and flat architecture: PASS; Python modules/tests under app/, Spec Kit documents under harness/.
- Safe deterministic testing: PASS; fakes, no network, read-only inputs, exclusive derived outputs.
- Existing artifact preservation: PASS; feature 009–012 models, data, manifests, and run outputs are read-only.
- Scientific limits: PASS; no probabilities treated as calibrated and no score/threshold introduced.

## Project Structure

```text
specs/013-hybrid-readiness-integration/{spec.md,plan.md,research.md,data-model.md,quickstart.md,contracts/readiness-assessment.md,tasks.md}
app/dataset/src/libras_translation/{cli.py,readiness_assessment.py}
app/dataset/tests/{test_readiness_assessment.py,test_readiness_assessment_cli.py}
app/model/ (existing activity artifacts; read-only)
```

## Design

1. Validate the task profile before processing media. A local profile is DECLARED_UNVERIFIED.
2. Run the existing activity inference and retain artifact id, status, and abstention.
3. Run technical preflight and optional visual candidates independently; missing tools become unavailable evidence.
4. Optionally validate the existing human-reference exchange; preserve EXPERT_REVIEW_REQUIRED and exclude MODEL_PREDICTION from references.
5. Compose target semantics conditionally: reviewed absence when required fails; unknown is insufficient; a validated non-text task makes target NOT_APPLICABLE.
6. Emit ACCEPTED only when all required constructs have evidence from explicitly validated sources. Current artifacts may not satisfy that gate. Conflicts request review; missing evidence stays insufficient.
7. For folders, process sorted files independently and summarize counts without a dataset-level decision.

## Risks and mitigations

- Weak source labels or signer/source shortcuts: retain reliability and group provenance; no human-reference FP/FN claims.
- Missing media tools: report unavailable measurements and continue other evidence.
- Over-trusted annotation claims: preserve expert-review-required status.
- Aggregation hides edge cases: preserve full per-video results.
- False acceptance: fail closed on unknown required constructs and experimental model status.

## Validation

Use focused tests, full app suite, one small actual CLI smoke with an existing held-out video, harness prepare, and converge. Do not rerun full-corpus analysis. No lock removal; wait for any existing Graphify update before convergence.
