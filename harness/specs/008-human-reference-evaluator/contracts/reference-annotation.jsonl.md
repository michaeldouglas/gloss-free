# Contract: Human Reference Annotation JSONL

## Exchange format

UTF-8 JSON Lines; one JSON object per line, no header row. Schema version is `libras-readiness-reference.v1`. A malformed line is reported with its one-based line number; other records may be parsed for diagnostics, but any invalid record keeps the package `INVALID`.

```json
{
  "schema_version": "libras-readiness-reference.v1",
  "evidence_id": "opaque-record-id",
  "evidence_kind": "HUMAN_REFERENCE",
  "source": {
    "dataset_id": "declared-dataset-key",
    "video_id": "declared-video-key",
    "video_sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  },
  "protocol": {"id": "approved-protocol-id", "version": "declared-version"},
  "construct": "language_identity",
  "judgment": "UNKNOWN",
  "annotator": {"annotator_id": "pseudonym-01", "qualification_ref": "opaque-qualification-reference"},
  "annotated_at": "2026-12-06T12:00:00-03:00",
  "segments": [{"start_time_s": 0.0, "end_time_s": 2.5}],
  "confidence": {"value": "declared-value", "scale_id": "declared-scale-version"},
  "uncertainty_note": "optional text subject to privacy policy"
}
```

The example is illustrative and is not a real annotation. It does not certify that a protocol, annotator or video exists.

## Allowed judgments

- `sign_activity`: `PRESENT`, `ABSENT`, `MIXED`, `UNKNOWN`.
- `language_identity`: `LIBRAS`, `OTHER_SIGN_LANGUAGE`, `GESTURE_OR_MIME`, `UNKNOWN`.
- `domain_status`: `IN_DOMAIN`, `OUT_OF_DOMAIN`, `MIXED`, `UNKNOWN`.
- `task_suitability`: task-specific `PASS`, `FAIL`, `UNKNOWN`; the record must name the task/protocol context. It cannot be inferred from `language_identity`.
- `visual_quality`: a non-empty descriptive value supplied under a specialist-approved manual; because this feature defines no label vocabulary, the validator preserves it as opaque and never interprets it.
- `text_target`: `PRESENT`, `ABSENT`, `UNKNOWN`, `NOT_APPLICABLE` with task requirement and pairing/source provenance.
- `evidence_kind`: exactly `HUMAN_REFERENCE` or `MODEL_PREDICTION`; prediction rows are counted as non-reference evidence and excluded. Unknown kinds are invalid.

## Adjudication event

When present, `adjudication` is an object with exactly: `adjudication_id`, `adjudicator_id`, `protocol_version`, `outcome`, `adjudicated_at`, and `judgment_ids`. `judgment_ids` must identify existing records in this exchange with the same source video and fingerprint, construct and exact segment tuple. The outcome must use the vocabulary for that construct. The validator reports structural linkage only and does not authenticate the human decision.

## Identifiers and privacy

All IDs/references (`evidence_id`, dataset/video IDs, protocol IDs/versions, annotator/qualification/adjudication IDs, task/pairing references and confidence `scale_id`) are opaque tokens matching `[A-Za-z0-9][A-Za-z0-9._:-]{0,127}`; path separators, spaces and direct identity fields are not accepted in identifier slots. Free-text `uncertainty_note` is optional, is not inspected for identifying content, and is not copied into output. Annotation teams must apply their privacy protocol before transfer. Target content and local paths are not fields in this exchange.

## Structural validation

- Allow only contract-defined keys at each level. Require unique, non-empty `evidence_id`; valid JSON object; known schema version; valid 64-hex declared fingerprint; protocol ID/version; supported construct; construct-compatible judgment; pseudonymous annotator and qualification reference; timezone-aware timestamp.
- Segment boundaries must be finite numbers with `0 <= start_time_s < end_time_s`. The validator cannot check whether the end exceeds actual video duration because it does not open source video.
- When `confidence` is supplied, both `value` and `scale_id` are required; value must be a finite number or string and scale ID an opaque token. The validation report retains scale ID/presence, while the original exchange remains unchanged.
- When target status is applicable, the record must state whether the task requires a target and provide target language/pairing provenance as relevant. The tool must not access target contents or infer language quality.
- Records with the same source/video/construct/segment tuple but conflicting labels remain distinct and are reported for review. Label differences are compared only for the same source video, construct and exact segment tuple; differing segmentations produce `SEGMENT_ALIGNMENT_REVIEW_REQUIRED`. An optional embedded adjudication event must link the exact records considered; the report status remains `ADJUDICATION_RECORDED_REQUIRES_HUMAN_REVIEW`, not a machine-verified resolution.
- The schema uses an allowlist and rejects direct-identity fields, credentials, raw video bytes and fields for local absolute paths. The validator does not inspect free-text note contents. Diagnostics MUST NOT echo arbitrary field values or free-text notes; they identify safe record IDs and field names only. The original input is never rewritten.

## Report states and limits

The report includes safe line/evidence identifiers, construct judgments, source/protocol references, segments, target requirement states, findings, unresolved disagreement groups and `input_sha256`. It does not copy uncertainty-note text or model-prediction payloads.

`STRUCTURALLY_VALID` means only that checked records conform to this contract. It does not mean annotations are correct, sufficient, representative, adjudicated, gold, fit for training or scientifically valid. Every report yields `expert_review_status=REQUIRED`; this feature does not accept a sign-off artifact. `ADJUDICATION_RECORDED_REQUIRES_HUMAN_REVIEW` means only that a linked record is present; it does not authenticate the adjudicator or establish correctness. No score, threshold, global readiness decision, split or model output is included.
