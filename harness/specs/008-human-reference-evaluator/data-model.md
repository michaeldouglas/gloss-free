# Data Model: Human Reference Intake

## ReferenceRecord (one JSON object per JSONL line)

- `schema_version`: required literal `libras-readiness-reference.v1`.
- `evidence_id`: unique opaque token matching `[A-Za-z0-9][A-Za-z0-9._:-]{0,127}` within this exchange.
- `evidence_kind`: exactly `HUMAN_REFERENCE` or `MODEL_PREDICTION`; only `HUMAN_REFERENCE` enters the reference validation result. Unknown kinds are invalid. IDs use `[A-Za-z0-9][A-Za-z0-9._:-]{0,127}`.
- `source`: safe-token `dataset_id`, `video_id`, and declared `video_sha256` (64 hexadecimal characters). The validator does not verify this claim against media.
- `protocol`: stable protocol ID and version.
- `construct`: one accepted protocol construct: `sign_activity`, `language_identity`, `domain_status`, `task_suitability`, `visual_quality`, or `text_target`.
- `judgment`: construct-specific vocabulary from the JSONL contract; unknown/uncertain states remain explicit.
- `annotator`: opaque pseudonymous `annotator_id` and `qualification_ref`, each matching `[A-Za-z0-9][A-Za-z0-9._:-]{0,127}`; direct identity fields are prohibited.
- `annotated_at`: ISO-8601 timestamp with timezone.
- `segments`: zero or more `{start_time_s, end_time_s}` intervals on the source video's original timeline. Each boundary is a finite JSON number, non-negative, and each interval satisfies `start_time_s < end_time_s`.
- `confidence`: optional `{value, scale_id}`; `value` is a finite number or string, and `scale_id` is a safe token. Original values remain in the input file; the report records scale ID/presence only.
- `uncertainty_note`: optional free-text annotation note, subject to local privacy review; it is not inspected for personal data and is never copied to the validation report.
- `adjudication`: optional human event with `adjudication_id`, `adjudicator_id`, `protocol_version`, `outcome`, timezone-aware timestamp, and the exact judgment IDs considered. It is not inferred by the validator.
- `target_evidence`: required only for `text_target` records and contains task requirement, target status, target language and a source/pairing reference. Target text itself is not required in this exchange.

## ValidationReport

- `schema_version`, `validation_id`, `input_sha256`, `validated_at`, and validator version.
- `structural_status`: `STRUCTURALLY_VALID` or `INVALID`.
- `expert_review_status`: always `REQUIRED` in this feature; no approval input is accepted or interpreted.
- `records_seen`, `human_reference_records`, `non_reference_records`, `invalid_records`, a safe record projection, target-requirement states, findings, disagreement groups, and segment-alignment review groups.
- `disagreements`: groups with same source video, construct and exact segment tuple but differing judgments; differing temporal segmentations are listed separately as alignment review. No consensus label is created.
- `interpretation_limits`: must state that correctness, expertise, sampling adequacy, representativeness, gold validity and scientific validity were not established.

## Target text states

- `PRESENT`: the target and pairing evidence are declared present; structural validation does not verify their linguistic correctness.
- `ABSENT`: proven absent in a task requiring supervised translation is a failed requirement.
- `UNKNOWN`: evidence of target existence is insufficient.
- `NOT_APPLICABLE`: the approved task definition does not require a text target.

## Adjudication and comparison

An adjudication event is embedded in one JSONL record and links the `evidence_id`s it considered. It is structurally linked only when it names a syntactically valid pseudonymous adjudicator, protocol version, timezone-aware timestamp, construct-compatible outcome, and records from the same source/fingerprint/construct/exact-segment unit. This checks structure only; it does not authenticate the adjudicator or prove the outcome. Comparisons are direct only for identical source video fingerprint, construct, and exact segment tuple. Repeated records from the same annotator/unit produce a warning; they do not create another independent annotator. Segment mismatches require review and are not counted as label disagreements.

## Invariants

1. Independent annotator records are never merged or overwritten.
2. Disagreement remains visible; a linked adjudication event is noted but still requires human review and is never treated as gold by this validator.
3. `MODEL_PREDICTION` is never a human reference.
4. A `STRUCTURALLY_VALID` result is not a gold, training-ready, or scientifically validated result.
5. Confidence values are not aggregated across different or missing scale IDs.
6. No sample-size, class-coverage, agreement, confidence or readiness threshold is inferred.
7. Source video and all Stage 1/2 artifacts remain untouched; the validator does not open videos.
