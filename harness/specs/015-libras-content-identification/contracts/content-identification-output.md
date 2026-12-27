# Contract: Libras Content Identification Output

## Scope

The contract describes experimental evidence of Libras content in one recorded video or an Android stream window. It is not a translation output, sign transcript, or dataset-readiness score.

## Required JSON fields

```json
{
  "schema_version": "libras-content-identification.v1",
  "input_id": "<stable local id or privacy-safe fingerprint>",
  "model": {
    "id": "<trained model id>",
    "version": "<immutable version/hash>",
    "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"
  },
  "status": "LIBRAS_EVIDENCE | NO_LIBRAS_EVIDENCE | OTHER_SIGN_LANGUAGE_EVIDENCE | UNKNOWN | INSUFFICIENT_EVIDENCE | ERROR",
  "confidence_status": "UNCALIBRATED | CALIBRATED_ON_REVIEWED_REFERENCE | NOT_AVAILABLE",
  "class_scores": {},
  "evidence_intervals": [],
  "abstention_reason": null,
  "label_context": {
    "reference_kind": "MODEL_PREDICTION",
    "validation_reference_available": false
  },
  "limitations": [],
  "device_runtime": null
}
```

## Semantics

- `LIBRAS_EVIDENCE`: model has evidence for the trained Libras task and its tested scope. This is not a linguistic or specialist certification.
- `NO_LIBRAS_EVIDENCE`: model did not detect evidence. It is not proof that the video contains no Libras.
- `OTHER_SIGN_LANGUAGE_EVIDENCE`: emitted only if a separately trained and evaluated class supports it; otherwise use `UNKNOWN`.
- `UNKNOWN`: available features cannot distinguish trained classes or detect an out-of-scope input.
- `INSUFFICIENT_EVIDENCE`: input quality, visible duration, missing observations, or processing coverage prevents a usable decision.
- `class_scores` are raw model outputs, not a human-readable certainty percentage. Use calibrated language only after independent validation.
- `evidence_intervals` use source timestamps and include the actual evidence type/reliability. Never infer semantic sign boundaries from fixed windows without references.
- Model output never overwrites source annotations or reviewer decisions.

## Live stream semantics

Each result references the model hash and stream window/timestamps. Asynchronous frame drops, stale output, camera errors and unavailable inference must be explicit. The application must not turn an old result into a current positive decision.

## Versioning and compatibility

Unknown fields may be added in later minor versions. Changes to status meaning, score semantics, or timestamp units require a new major schema version. Every report records the exact schema and model version.
