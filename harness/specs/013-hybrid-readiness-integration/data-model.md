# Data Model: Hybrid Readiness Assessment

## TaskProfile

- `schema_version`: literal `libras-readiness-task-profile.v1`.
- `profile_id`: safe stable token.
- `training_purpose`: `GLOSS_FREE_TRANSLATION_SUPERVISED`, `ISOLATED_SIGN_RECOGNITION`, or `OTHER_DECLARED_TASK`.
- `text_target_requirement`: `REQUIRED`, `NOT_REQUIRED`, or `UNKNOWN`.
- `required_constructs`: explicit construct names; not inferred from filenames.
- `evidence_status`: `DECLARED_UNVERIFIED` for this increment.

## EvidenceItem

- `evidence_id`, `construct`, component-specific `status`, `source_kind`, `source_ref`, `reliability`, optional `time_interval_s`, and required `limitations`.
- Source kinds: `DETERMINISTIC_OBSERVATION`, `EXPERIMENTAL_MODEL_PREDICTION`, `HUMAN_REFERENCE_CLAIM`, and `DECLARED_TASK_PROFILE`.
- Composition never upgrades source reliability.

## VideoDecision

- Schema `libras-hybrid-readiness-assessment.v1`; assessment id/time/run id.
- Fingerprinted source, task profile id/status, canonical decision and Portuguese label.
- Rationale, ordered evidence, missing required constructs, limitations, recommendations, and model validation status.

## FolderAssessment

- Schema/version, folder identity, ordered per-video results, item failures, and descriptive decision counts.
- No aggregate readiness decision or score.

## Invariants

1. Activity is not Libras identity, continuous linguistic content, or gloss-free task suitability.
2. Experimental/unvalidated model output cannot satisfy an acceptance-required construct.
3. Feature 008 structural validity and reference claims do not authenticate annotators or establish gold truth.
4. For a supervised text task: reviewed ABSENT fails; UNKNOWN is insufficient; proven non-text task is NOT_APPLICABLE.
5. Conflict needing adjudication is REVIEW_REQUIRED; missing required evidence is INSUFFICIENT_EVIDENCE.
6. No score, weights, or probability cutoff.

## Runtime evidence serialization

Each per-video result serializes all supported constructs under `evidence.constructs`. An `EvidenceItem` is represented by `status`, `source_kind`, boolean `validated`, nullable `review_status`, and zero or more `evidence_ids`. The report separately preserves raw activity output under `activity_prediction`, technical preflight under `technical_inspection`, optional candidate measures under `visual_observations`, and structurally matched reference claims under `human_reference_claims`.

A task-profile declaration does not authenticate language or target evidence. `DECLARED_TASK_PROFILE` may explain `text_target=NOT_APPLICABLE` only when the declared task explicitly does not require text. It cannot convert missing/unknown evidence into a validated construct.
