# Implementation Plan: Libras Content Identification and Live Feasibility

**Branch**: `015-libras-content-identification` | **Date**: 2026-12-27 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/015-libras-content-identification/spec.md`

## Summary

Evolve the existing temporal sign-activity model lineage so its next experimental version can report evidence of Libras content as well as sign-like activity. Reuse the frozen 4,886 local Libras videos as preliminary isolated-sign positives, HMDB51 as weak action candidates, and the user-authorized IPN Hand videos as weak HCI gesture/background candidates. Preserve IPN Hand’s official subject-disjoint 148/52 train/test split and keep its 52 test videos out of fitting and model selection. First compare the current checkpoint and justified transferable representations under signer/source-disjoint evaluation, preserve unknown/abstention behavior, and save the trained version without overwriting the current checkpoint. Publish the evolution to the existing Hugging Face repository, preserving its URL and previous artifact. Then assess whether the evolved artifact and required features can run on an Android live camera stream. Do not claim Libras identification, calibration, or real-time performance beyond the evidence actually collected.

## Technical Context

**Language/Version**: Python 3.13.7 for model preparation, training, evaluation and API; Kotlin/Android only for the minimal live-stream feasibility prototype if a suitable device/runtime is available.

**Primary Dependencies**: Existing `uv` environment, NumPy, pandas, scikit-learn and MediaPipe assets. Candidate pretrained sign-language representations (including SignCLIP) are evaluated only after model, data, license and dependency inspection. Android candidates are MediaPipe Tasks live-stream mode and LiteRT; neither is preselected as the final runtime.

**Storage**: Immutable originals and frozen manifests under `app/data/raw/` and `app/data/manifests/`; derived inventory, features, predictions and evaluation runs under `app/data/processed/libras-identification/<run_id>/`; new weights/metadata under `app/model/`. Android package assets, if used, live under the minimal `app/android/` prototype.

**Testing**: Deterministic Python tests with `uv run python -m unittest discover -s dataset/tests -v`; isolated model-loading, export and Android runtime tests only when the corresponding runtime exists. No default test requires external data, a credential, or a phone.

**Target Platform**: Existing Windows/Python application for training and recorded-video inference; Android on-device live-stream feasibility, with device and Android version recorded per run. No target device is specified yet.

**Project Type**: Existing Python research application with an optional, narrowly scoped Android proof of feasibility.

**Performance Goals**: No numeric latency, frame-rate, memory, or accuracy gate is established. Record measured video-level and class/source metrics, abstention/coverage, model size, Android latency, throughput, memory, skipped frames, and device/runtime conditions. Any pass threshold remains pending validation.

**Constraints**: No new data download, cost, or term acceptance without prior authorization. Keep all acquired originals, manifests, fingerprints, canonical feature 011–014 artifacts and the existing activity/isolated-sign weights unchanged. Do not train a translation model or make translation output. Human references limit claims but do not block exploratory training from documented labels. No arbitrary thresholds, weights, calibration claim, or readiness score.

**Scale/Scope**: Reuse the existing 4,086 V-LIBRASIL and 800 MINDS-Libras records and the already-acquired HMDB51 selection/inventory. Additional datasets are not included until their license, source, count, estimated size and role are reviewed and acquisition is authorized. The 20 isolated-sign classes are baseline evidence only, not the primary success target.

## Constitution Check

- **I. Reproducible Data Acquisition**: Pass. No new acquisition is planned by default. Existing revisions, manifests, fingerprints, and any future dataset proposal remain traceable.
- **II. Explicit Application Boundaries**: Pass with a narrow planned extension. Python/model artifacts stay in `app/`; specifications stay in `harness/`. A minimal `app/android/` prototype is justified only by the explicit live-camera question and must not restructure the Python application.
- **III. Testable and Safe Changes**: Pass. Deterministic tests will cover data/provenance contracts, held-out accounting, unknown/abstention, model loading and API output. Android performance requires a real-device observation; unit tests will not stand in for it.
- **IV. Traceability and Preservation**: Pass. Preserve original source data, source label semantics, group/split lineage, hashes, model versions and terms. Store a distinct checkpoint and never overwrite prior models.
- **V. Maintainable Simplicity**: Pass. Compare the smallest justified candidate first; add a dependency or Android module only when evidence requires it.

**Gate status**: Pass for planning. No scientific threshold or external data acquisition is assumed. The availability of specialist references and an Android device is an evidence dependency, not a reason to block legitimate preliminary experiments.

## Research-Derived Decisions

1. Keep activity detection, evidence of Libras, other-language/open-set handling and translation-data suitability as distinct outcomes.
2. Reuse feature 011–014 artifacts as immutable baselines. Do not reinterpret an existing activity output as language identity.
3. Use existing task labels as weak/preliminary supervision, with source-qualified reports. Do not create frame labels from video labels or claim specialist ground truth.
4. Compare a lightweight candidate using current pose/hand evidence and at least one suitable transfer-learning candidate. SignCLIP is a candidate only after checkpoint/model/data terms and input/runtime requirements are audited.
5. Hold out signer/source groups and exact duplicates before model selection. Separate real-source results from synthetic/derived evidence.
6. Build a minimal live Android proof only after a candidate can be exported and its feature contract is reproducible. Measure it on a named device; if no device is available, record the missing evidence without a real-time claim.
7. Treat Signing in the Wild as a lead for sign-versus-speaking/other detection, not as a currently authorized acquisition: the repository reports 1,120 URLs and 53.4 GB but no explicit license file was found. Never use the repository's explicitly unvetted candidate URL list.

## Implementation Structure

### Documentation (this feature)

```text
harness/specs/015-libras-content-identification/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/content-identification-output.md
└── tasks.md
```

### Application (only after the corresponding tasks are approved by the gates)

```text
app/
├── dataset/src/libras_translation/model/
│   ├── activity_detector.py          # preserved baseline
│   ├── temporal_activity.py          # preserved baseline
│   └── libras_identification.py      # new experimental content candidate/API
├── dataset/src/libras_translation/   # existing Portuguese CLI integration
├── dataset/tests/                    # deterministic contracts and regressions
├── data/processed/libras-identification/<run_id>/
├── model/                            # distinct new weights and metadata
└── android/                          # minimal Kotlin live-camera prototype only if device/export feasibility is established
```

**Structure Decision**: Keep model code and experiment control in the existing Python package. Add only the model-specific module and tests. A small Kotlin Android project is an explicit, bounded proof-of-feasibility surface because the requested camera-stream runtime is not provided by the current CLI; it does not move model training or scientific evaluation out of Python.

## Validation and Execution Order

1. **Source and supervision audit**: verify canonical feature 011 inventory and current 4,886 video identifiers, check HMDB supervision roles, identify usable signer/source groups and duplicate rules. Do not read or rewrite original video bytes unless a later authorized pipeline task explicitly needs them.
2. **Task-aligned reference review**: enumerate available labeled categories and gaps. Make any required exploratory training rows from source labels with reliability preserved. Obtain additional specialized references only through a separately approved annotation plan.
3. **Candidate model comparison**: freeze grouped partitions first; evaluate existing activity and isolated-sign baselines, a small temporal/content classifier, and one transferable candidate where licensing and compute permit. Use one common manifest and report missing outputs/exclusions.
4. **Train and save**: fit an actual experimental model, save a distinct checkpoint and complete metadata/provenance, then run inference on held-out source/signer groups. Do not select settings from the test partition.
5. **Open-set and human-reference analysis**: report class/source false-positive and false-negative observations, unknown and abstention behavior, and confidence/coverage diagnostics with actual label quality. If independent specialist labels are unavailable, mark expert rates and scientific calibration not estimable.
6. **Android proof**: attempt conversion/export only after the candidate contract is stable. If a phone is available, test camera input and on-device inference and record exact hardware/software/settings. If unavailable, document that the Android live claim remains unmeasured.
7. **Integration and package**: integrate the Libras evidence into the existing Portuguese API/CLI without replacing the activity model or allowing activity alone to identify Libras. Save a new version in the existing temporal model lineage and publish it to the existing `mdba/libras-temporal-sign-activity-detector` repository at the same URL, retaining the prior checkpoint. Public Hub distribution is contingent on an explicit artifact/data license audit.
8. **Closeout**: run the complete `uv` test suite, applicable Android checks, inspect all provenance and artifact hashes, update task evidence, and refresh only canonical `harness/graphify-out/` after code changes.

## Operational status note (2026-12-28)

The user directed publication of the experimental v2 to the existing Hub repository before the planned evidence-backed source-rights review was complete. The package is public and remotely loadable; scientific status remains experimental and the license-review task remains open. The Feature 014 checkpoint remains in `app/model/`; obsolete top-level Hub artifacts were removed at the user's direction.

## Constitution Exceptions

None. The optional Android prototype is explicitly justified by FR-014/FR-015 and remains isolated; it does not change the flat Python architecture or add a backend service.
