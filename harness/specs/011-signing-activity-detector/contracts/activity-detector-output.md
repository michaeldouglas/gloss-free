# Contract: Experimental Signing Activity Detector

## Inputs

- One local video or folder, read-only.
- One pinned activity-detector artifact from `app/model/`.
- A versioned pose/hand input schema and extractor model.

## Required output per video/window

- source path/reference, decode status, window timestamps, pose extraction status;
- `activity_status` (`ACTIVITY_CANDIDATE`, `NO_ACTIVITY_CANDIDATE`, `ABSTAIN`, `INSUFFICIENT_EVIDENCE`);
- model probability/logit and model/version/input contract identifiers;
- label scope and limitations: activity detection only; no Libras identity or readiness inference;
- abstention reason, processing failures, and recommendations.

Probabilities are uncalibrated unless a separate held-out calibration record proves calibration quality. No readiness score or scientific threshold is emitted by this contract.

## Training-data row

Each row retains the original source label and a separate supervision-evidence kind. A weak HMDB training label never overwrites its original action class or becomes a specialist reference.

## Raw-data invariant

The archive and extracted source videos are immutable after acquisition. Processing writes only under `app/data/processed/signing-activity/<run_id>/`; trained inference artifacts and metadata go under `app/model/`.
