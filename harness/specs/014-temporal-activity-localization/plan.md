# Implementation Plan: Temporal Sign Activity Evidence

**Branch**: feature/014-temporal-activity-localization | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from specs/014-temporal-activity-localization/spec.md

## Summary

Extend the frozen video-level signing-activity detector with ordered landmark-motion windows, an experimentally trained window classifier, temporal candidate intervals and controlled synthetic mixed-video diagnostics. Reuse only the frozen feature 011 inventory, group/split assignments, existing V-LIBRASIL and MINDS-Libras positive sources, selected HMDB51 weak-negative candidates, and the feature 011 baseline. Synthetic mixed examples inherit the source labels and reliability of their parents; they are not real gold negatives or reviewed temporal ground truth.

## Technical Context

**Language/Version**: Python 3.13, managed with uv.  
**Primary Dependencies**: Existing MediaPipe pose/hand tasks, NumPy, pandas, scikit-learn, joblib, imageio-ffmpeg and the pinned video-processing container. No new runtime dependency planned.  
**Storage**: Read existing raw videos and canonical inventories; write temporal features, derivatives, manifests, predictions and reports only under app/data/processed/signing-activity-temporal/<run_id>/; write new model files under app/model/ without overwriting existing weights.  
**Testing**: Deterministic unittest fixtures and fakes via uv; bounded integration and actual model training against existing frozen records in the pinned video-processing environment.  
**Target Platform**: Windows host with existing pinned Linux video-processing container. Docker daemon was started by the user; container image and read-only raw mount are verified before raw-video processing.  
**Project Type**: Existing Python CLI in the pragmatic flat hybrid architecture.  
**Performance Goals**: No unvalidated latency target. Record extraction and inference duration for reproducibility.  
**Constraints**: No new data acquisition, no raw writes, no new split, no baseline overwrite, no thresholds claimed scientifically validated, no readiness score, no Libras identity/translation model. Preserve weak label qualifiers and all source group boundaries.  
**Scale/Scope**: Re-extract temporal pose/hand sequences only for the frozen feature 011 selected rows needed by this experiment; do not rerun EDA or alter canonical raw data.

## Constitution Check

- Reproducibility and provenance: PASS; exact source fingerprints, frozen split, model/run hashes and processing versions are recorded.
- Application/harness separation and flat architecture: PASS; Python modules/tests remain in app/, Spec Kit documents remain under harness/specs/.
- Deterministic test coverage: PASS; fixtures cover temporal windows, interval boundaries, mixing, failure paths and source immutability.
- Data safety: PASS conditional on the pinned container running with data/raw mounted read-only and data/processed writable.
- Scientific scope: PASS; weak source labels remain weak, synthetic-boundary diagnostics remain synthetic, no acceptance decision or scientific validation claim.

## Project Structure

### Documentation

    specs/014-temporal-activity-localization/
    ├── spec.md
    ├── plan.md
    ├── research.md
    ├── data-model.md
    ├── quickstart.md
    ├── contracts/temporal-activity-output.md
    ├── checklists/requirements.md
    └── tasks.md

### Application

    app/dataset/src/libras_translation/
    ├── model/activity_detector.py
    ├── model/temporal_activity.py
    └── cli.py

    app/dataset/tests/
    ├── test_temporal_activity.py
    └── test_temporal_activity_cli.py

    app/data/processed/signing-activity-temporal/<run_id>/
    ├── temporal-feature-sequences/
    ├── synthetic-mixtures/
    ├── predictions.csv
    ├── temporal-report.json
    └── run-manifest.json

    app/model/
    ├── signing-activity-temporal-experimental-<run_id>.joblib
    ├── signing-activity-temporal-experimental-<run_id>.json
    └── signing-activity-temporal-experimental-<run_id>.md

**Structure Decision**: Keep the existing flat model package and add one focused temporal module. Preserve activity_detector.py's existing 19-feature inference behavior so the current baseline and readiness CLI remain compatible.

## Design

1. Load and validate the frozen feature 011 inventory, exact fingerprints, source-group fields, role/reliability labels and train/validation/test assignments. Refuse if any parent is missing, duplicated across partitions or changed from the canonical inventory.
2. In the pinned video-processing container, sample the same general pose/hand representation at the existing 10 FPS. Retain each temporal flow/visibility row with source timestamp and extraction status; also retain the existing video-level feature vector for baseline comparison. Cache using source hash, feature schema and extractor assets.
3. Create deterministic one-to-one synthetic mixtures only from existing candidate rows within each partition, pairing preliminary-positive parents with weak HMDB candidates without reusing a parent in that partition; balance ordering across source-qualified signer groups and HMDB source-action labels and record unmatched eligible parents. Derive train mixtures only from train parents and separate validation/test diagnostics from their matching held-out parents. Re-encode with explicit parameters, record each parent interval and output offset, and verify duration/frame metadata and parent/derivative hashes with ffprobe. Mark windows intersecting a splice uncertain and omit them from single-class window metrics.
4. Build non-overlapping 1.0-second candidate windows from per-frame landmark flow/visibility, retaining source and output times. The 1.0-second duration is a provisional implementation parameter, not an evidence-based or scientifically validated threshold. An incomplete final window remains present with its actual duration; insufficient features remain explicitly missing.
5. Fit a small scikit-learn window classifier on training windows using inherited video-level weak labels and the feature 011 class-weight handling where compatible. Normalize each parent's total sample weight across its windows to reduce duration-driven weighting. Report the changed class/window handling explicitly. This is a weakly labeled baseline, not a claim of true frame-level supervision. Freeze feature settings and model before validation threshold/coverage diagnostics; never tune on test.
6. Generate ordered intervals from the temporal candidate and compare video-level pooled predictions against the frozen feature 011 classifier. Select any exploratory operating point on validation only using parent-video balanced accuracy after max pooling window probabilities; record it as unvalidated because validation targets are weak video labels. Keep probabilities uncalibrated.
7. Evaluate each original and synthetic mixture by source, supervision reliability, signer/source group and partition. Report video-level weak-label confusion counts, per-group support, temporal window metrics on inherited labels, synthetic parent-boundary agreement and abstention/coverage curves separately. Do not call these expert-reference FPR/FNR or true sign boundaries.
8. Save new weights, metadata/model card, feature schema, training lineage, output contract, hashes, predictions and run manifest. Verify baseline hash and raw-input hashes remain unchanged.
9. Integrate the model as optional temporal evidence in the existing Portuguese validation CLI. Preserve current four-state decision semantics; activity intervals alone cannot produce ACEITO.
10. Verify focused tests, complete app test suite, model-loading CLI inference on held-out material, frozen input/baseline integrity and Spec Kit/Graphify convergence.
11. Stage a Hub release containing only the trained temporal artifact, metadata, MediaPipe feature assets, minimal Python SDK and dependency/readme files. Provide Python `from_pretrained`, `predict_video` and `predict_folder` entry points independently of the Typer CLI. Upload only after a license-review manifest records an SPDX license and evidence references; retain the `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED` status.

## Risks and Mitigations

- **Weak frame labels**: distinguish bag/video labels from inferred windows and report label-conditional metrics.
- **Source/camera shortcuts**: use landmark features, group/source stratification and held-out groups; these controls do not prove shortcut absence.
- **Splice artifacts**: record re-encoding and offsets, mark boundary-crossing windows mixed/uncertain and inspect metadata.
- **Landmark failures**: preserve missingness and abstain for unsupported windows instead of assigning inactivity.
- **Misleading segmentation**: label intervals as candidate activity evidence; no claim of Libras identity or linguistic boundary.
- **Docker unavailable**: do not silently process raw video on the host; resolve the pinned container runtime before processing.
- **No external temporal gold labels**: synthetic interval agreement remains a pipeline diagnostic; specialist-reference temporal precision/recall remains not estimable.

## Validation

Use deterministic unit tests, the full app suite, and one actual temporal training/evaluation run on the frozen existing inventory. Verify held-out source/signer groups, parent-fingerprint disjointness, raw hashes, baseline artifact hash, exact derivative lineage, model load and Portuguese CLI output. Run harness prepare before application implementation and harness converge after all feature tasks complete. Do not download IPN Hand or any other external dataset in this feature.

The temporal extraction and synthetic-mixture commands must execute inside the pinned `video-processing` Compose service. Its `data/raw` bind is read-only and `data/processed` is the only data output mount. The Docker image installs the already locked `activity-model` extra so MediaPipe pose/hand tasks are available in that environment. A host path recorded in the frozen inventory is mapped only by its `data/raw` suffix and then confined to the mounted raw root.

## Complexity Tracking

No constitution violations.


