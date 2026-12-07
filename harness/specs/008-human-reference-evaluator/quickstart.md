# Quickstart: Human Reference Intake

## Validate an exchange file

From `app/`:

```powershell
uv run libras reference validate --input C:\path\to\specialist-reference.jsonl --output data\processed\readiness-references
```

The command reads only the selected JSONL file. It does not access video files. It writes a new report under a generated validation ID and will not overwrite an existing report. Structural errors produce exit code `2`; input/destination failures produce exit code `1`; structurally valid input produces exit code `0` while still requiring expert review.

The report contains record/line findings, safe record identifiers, construct-specific human judgments, declared source/protocol references, segment references, target-requirement states, disagreement/alignment-review groups, and the input file SHA-256. It does not include arbitrary input values, free-text uncertainty notes, automatic prediction payloads, or local file paths.

## Local tests

```powershell
uv run python -m unittest discover -s dataset/tests -p test_annotation_reference.py -v
uv run python -m unittest discover -s dataset/tests -p test_cli.py -v
uv run python -m unittest discover -s dataset/tests -v
```

## Interpretation

`STRUCTURALLY_VALID` means only that checked records match the exchange contract. Every report keeps `expert_review_status=REQUIRED`. The tool does not assess annotation correctness, expertise, sample adequacy, representativeness, gold status, training readiness, or scientific validity. Unresolved disagreement and differing temporal segmentation remain visible for human review. Automatic predictions are not human references. No splits, model training, inference, score, threshold, video access, or dataset changes occur in this feature.
