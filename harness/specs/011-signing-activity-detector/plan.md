# Implementation Plan: Signing Activity and Content Confounder Detector

**Branch**: `feature/009-isolated-sign-classifier` | **Date**: 2026-12-06 | **Spec**: [spec.md](spec.md)

## Summary

Acquire one pinned HMDB51 archive, preserve source labels and weak-supervision status, prepare signer/source-held-out sequences from the existing 4,886 preliminary positives and selected HMDB negative candidates, use pretrained MediaPipe pose/hand extraction with a locally trained video-level activity classifier, and export a loadable experimental inference artifact for the Portuguese CLI. Evaluate on held-out groups with source- and reliability-stratified diagnostics and an exploratory abstention/coverage analysis. The model reports sign activity evidence only.

## Technical Context

**Language/Version**: Existing app Python package, managed with `uv`; MediaPipe Tasks and `imageio-ffmpeg` run in the existing Python 3.13 environment.
**Primary Dependencies**: `huggingface_hub` (already present), MediaPipe Pose/Hand task bundles, `imageio-ffmpeg` for decoding, and scikit-learn for the video-level classifier. The DGS checkpoint is retained as a candidate but not used pending clarification of its training-corpus terms.
**Storage**: New source corpus in `app/data/raw/hmdb51-raw/`; generated inventories, pose sequences and run reports in `app/data/processed/signing-activity/`; weights and metadata in `app/model/`.
**Testing**: `uv run python -m unittest` from `app/`; no test requires network or reads real corpus files by default. Authorized local data processing treats raw videos as immutable inputs and writes derived features and reports only under `data/processed/`. The full v2 run executed in the Windows `uv` environment rather than a read-only container mount; a source SHA-256 check matched the frozen inventory for all 8,384 extraction rows, and the run manifest records `raw_sources_written: false`.
**Target Platform**: Windows host for both CLI and inference in the existing `uv` environment; FFmpeg decoding uses the pinned `imageio-ffmpeg` binary package.
**Project Type**: Existing flat Python CLI package; no formal architecture layers.
**Performance Goals**: Complete a reproducible first experiment over the 4,886 existing positives and a declared HMDB weak-candidate subset; report throughput and failures, with no arbitrary runtime SLA.
**Constraints**: No change to existing raw corpora, manifests, canonical results, or feature009/010 models/runs. HMDB labels are weak candidates only. No fixed scientific threshold, final FPR/FNR, Libras identity, gloss-free readiness, or readiness score claim.

## Constitution Check

- Reproducible dataset revision, one-file scope, SHA-256 and manifest: required and testable.
- Existing raw videos and canonical manifests remain unchanged; raw videos are treated as read-only inputs, outputs go only to processed storage, and source SHA-256 values are checked against the frozen inventory. This run did not use an OS/container read-only mount.
- Source labels and evidence reliability are separate persisted fields.
- Data splitting is grouped by signer/source/video identity; derivatives cannot cross partitions.
- Python remains managed by `uv`; app stays flat and all code/tests stay under `app/`.
- Every behavioral change receives deterministic tests; integration tests use tiny fixtures and mocks.
- **Runtime/license decision gate**: official MediaPipe pose/hand task assets must load in Windows. The DGS checkpoint is retained but not used until rights for this non-linguistic-research application are clarified. The classifier must not use full-frame pixels or source identity.

## Research Decisions

1. Use only the user-authorized HF file `hmdb51_org.rar` at the pinned revision and verify the Hub LFS digest and byte size before accepting it.
2. Retain all 6,849 HMDB source action labels. Apply a versioned selection map to create weak negative candidates; do not treat all videos as confirmed negative or discard ambiguous hand/arm actions.
3. Treat the existing 4,086 V-LIBRASIL and 800 MINDS examples as preliminary positive evidence within their own isolated vocabulary labels; inventory records 9 V-LIBRASIL files missing locally and does not reacquire them. Preserve dataset and signer distinctions.
4. Review the MIT-licensed Moryossef et al. DGS checkpoint and its Public DGS Corpus terms. Preserve it without use pending permission; use MediaPipe general pose/hand features for this experiment. The DGS checkpoint remains unused pending corpus-derived weight-use permission.
5. Prefer pose/hand sequences with confidence and visibility features over full-frame pixels to reduce background/camera shortcuts. Normalize coordinates relative to the body when the input contract allows it; retain source/domain metadata for stratified checks, never as model predictors.
6. Split by signer for positive data and by original HMDB source video/official source lists for HMDB. Deduplicate exact fingerprints before partitioning. Keep validation and test separate from weight updates and abstention selection.
7. Report preliminary-positive recall and weak-HMDB-label errors with explicit reliability labels. Report true FPR/FNR only if an independently reviewed reference subset exists; none is assumed.
8. Examine abstention coverage and conditional errors on held-out data. The validation labels are noisy, so no operating cutoff is called scientifically validated.
9. Preserve feature009/010 results and artifacts as historical references; do not optimize the 20 isolated-sign classes as the primary goal.

## Project Structure

```text
app/dataset/src/libras_translation/
  activity_data.py                 # acquisition manifest, label provenance, grouped split
  model/activity_detector.py       # pose sequence contract, video-level classifier training/export, inference
app/dataset/tests/
  test_activity_data.py
  test_activity_detector.py
app/data/raw/hmdb51-raw/            # pinned archive and unpacked original clips (ignored by Git)
app/data/processed/signing-activity/<run_id>/
  inventory.csv, partitions.csv, pose sequences, predictions.csv, report.json
app/model/
  signing-activity-experimental-<run_id>.<format>
  signing-activity-experimental-<run_id>.json
```

**Structure Decision**: Keep the two focused modules in the current flat package. Training, preprocessing and inference share a versioned data/model contract; do not introduce service/repository layers.

## Risks and Controls

- **Source/domain shortcut**: all positives come from Libras datasets and HMDB is sourced from movies/web. Use pose/hand input, group-holdout, duplicate checks, and per-dataset reporting. Domain-specific performance cannot establish broad real-world generalization.
- **Weak HMDB labels**: an action label is not proof of no signing. Keep weak status throughout training/evaluation and avoid unqualified FPR/FNR claims.
- **Limited signer diversity**: V-LIBRASIL has 3 articulator IDs and MINDS has 8 signer IDs. Report per-signer results and limitations; do not overstate population generalization.
- **Observed signer instability**: on one MINDS signer group the validation-label error rate was 35% at full coverage, while the held-out MINDS test signer group had 0 errors among 100 examples at full coverage. This instability, with very few groups, prevents a generalization claim and makes the exploratory margin-abstention curves unsuitable as an operating policy.
- **Temporal labels**: existing positives and HMDB labels are primarily video-level. Window outputs/localization remain exploratory until temporal references are independently annotated.
- **Runtime drift**: the pretrained checkpoint targets an older TensorFlow stack. Pin its source commit and create a reproducible exporter/runtime contract before training.

## Completed experiment record

The complete v2 feature extraction selected 8,384 source rows: 4,514 train, 1,954 validation and 1,916 test. It produced 8,016 successful feature rows and 368 `INSUFFICIENT_EVIDENCE` rows with no extraction errors. The run sampled at 10 FPS, letterboxed to 640×640, and used MediaPipe stateless `IMAGE` mode. All 8,384 source hashes matched the frozen inventory; no raw source writes are recorded.

Training run `20261208T131500Z-full-v2-r2` fitted a 19-feature logistic regression with seed `20261206`; `C=10` was selected using validation only. Training used 1,947 preliminary positives and 2,296 weak HMDB candidates; validation used 1,453 and 458 respectively. The held-out test includes 1,449 preliminary positives and 413 weak candidates. Against those declared labels, the confusion matrix is `[[408, 5], [3, 1446]]` (rows HMDB weak candidate / preliminary positive), with balanced accuracy 0.9929. These are label-conditional diagnostics, not expert-validated error rates. Five HMDB candidates were predicted positive and three preliminary positive videos were predicted negative. There are zero researcher-reviewed and zero specialist-reference examples; gold-reference FPR/FNR are not estimable.

Exploratory abstention-margin curves were generated by source and evidence reliability but are not calibrated or deployed as cutoffs. The CLI currently abstains when pose evidence is absent. MINDS signer-group disagreement (35% validation conditional error versus 0% among 100 held-out test examples at full coverage) is a material instability signal. No Libras identity, temporal segmentation, target-text, or gloss-free readiness conclusion is supported. The serialized probabilities are not calibrated. The MediaPipe `NORM_RECT without IMAGE_DIMENSIONS` warning and mirrored-input laterality caveat remain unresolved.

## Complexity Tracking

No architecture violation. Any training/export runtime added beyond existing dependencies must be justified by the verified pretrained checkpoint and remain isolated from normal CLI inference when possible.
