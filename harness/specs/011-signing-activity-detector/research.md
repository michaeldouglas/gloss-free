# Research: HMDB51 and Experimental Sign Activity Detection

**Last source check**: 2026-12-07. Targeted primary-source review; not a systematic review. Since the initial note, the explicitly authorized HMDB51 archive and official MediaPipe pose/hand task assets have been acquired and verified; the DGS checkpoint remains unused pending rights clarification.

## Authorized HMDB51 acquisition

The official Serre Lab page describes HMDB51 as 6,849 short videos across 51 human-action classes collected from movies and web videos. It provides the original unstabilized archive at about 2 GB and declares CC BY 4.0. Our verified archive has 51 inner class archives and extracts cleanly to 6,766 videos, 83 fewer than the published count; no missing IDs can be reconstructed from the archive alone, so inventory completeness is limited to the files actually present. The requested Hugging Face repository is identified as the Serre Lab's official release, lists `cc-by-4.0`, and names `hmdb51_org.rar` as the original, approximately 2 GB archive. The Hugging Face API currently reports the repository public and not gated, at revision `1f1e6df3fccdfe34a230e60c00a799b82905b35f`; the one requested file is 2,124,008,126 bytes with LFS SHA-256 `9e714a0d8b76104d76e932764a7ca636f929fff66279cda3f2e326fa912a328e`.

**Acquisition scope**: download only `hmdb51_org.rar`, pin that revision, require exact size and SHA-256, record the license/provenance, and stop if the repository becomes gated, asks for additional terms, or imposes cost. The three official split lists and stabilized archive are not part of this authorization.

**Label interpretation**: HMDB's original labels name actions such as talk, wave, clap hands, walk, sports, and object interaction. These are human-action labels, not `no sign language` annotations. The official page also exposes viewpoint, video-quality, and illumination meta-labels. Such metadata are useful for understanding domain shifts, not as evidence of signing absence. The same class action may contain hand movements that resemble or co-occur with signs. Therefore HMDB records retain `source_action_label`; only an explicit subset may be used as `WEAK_NEGATIVE_CANDIDATE`, never as a verified negative without review.

## Existing positive-source evidence

- **V-LIBRASIL**: 4,086 canonical manifest entries and 4,086 annotation rows. The annotation schema includes `class`, `user_id`, video dimensions, FPS, and source URLs; the observed signer field has three `Articulador` values. Treat those as curated vocabulary/example labels and signer groups, not as expert temporal activity intervals or linguistic-quality judgments.
- **MINDS-Libras**: 800 canonical manifest entries, 20 isolated-sign classes, and 8 `user_id` signer groups. This supports preliminary positive examples and signer-held-out protocol design. It does not provide negative/gesture examples or continuous sign-boundary ground truth.
- Keep both corpora separately represented. Their labels, identifiers, cameras and acquisition context differ; do not harmonize away source origin.

## Pretrained model candidates and license review

**MediaPipe pose/hand tasks used for extraction**: official Google MediaPipe Pose Landmarker Full and Hand Landmarker task bundles, downloaded from official Google Cloud Storage. The Pose Landmarker returns 33 body landmarks and the Hand Landmarker returns 21 per hand. The pinned task asset sizes, ETags, and SHA-256 values are recorded in `app/model/`. The upstream MediaPipe model documentation and task package identify Apache-2.0 coverage. These are general pose/hand extractors, not a sign detector, Libras identifier, or linguistic validator. They provide pretrained, scene-reduced representations for a small classifier trained on this project's labeled cohorts.

**DGS sign-activity checkpoint reviewed but not used**: Moryossef et al. (2020), “Real-Time Sign Language Detection using Human Pose Estimation.” The pinned `sign-language-processing/detection-train` commit declares MIT and includes a 461,632-byte H5 checkpoint. Its expected tensor is 75 per-frame landmark-motion magnitudes (33 pose landmarks plus 21 points per hand), normalized by the sequence-average shoulder midpoint/width, with lower-leg points masked. The upstream implementation differentiates pose by time, takes per-point Euclidean motion, and multiplies by FPS. The checkpoint architecture/weights were locally reconstructed and loaded; original H5 model deserialization alone fails under current Keras because of historical dynamic-input/time-major metadata.

The upstream model card says the checkpoint was trained on the Public DGS Corpus. The corpus's primary license page permits use for linguistic research and directs other research to contact the project. Since this feature's purpose is an ML dataset-readiness evaluator, the DGS checkpoint is preserved locally as a reviewed candidate but **not used for feature extraction, training, evaluation, inference, or release** until that permission is clarified. Its MIT code/repository notice does not establish permission for every use of model weights derived from corpus material. No DGS video data was acquired.

**Feature representation used for this experiment**: MediaPipe pose and hands are normalized with the upstream sequence-level convention (mean shoulder midpoint and mean shoulder width), then converted to temporal per-landmark motion magnitudes at 10 sampled frames/s. The video-level adapter uses summaries of overall, body, left-hand, and right-hand motion and detection visibility. It does not use raw pixels, dataset identity, signer ID, or source action label as predictors. This is a methodological control against background/color shortcuts, not proof that all source/domain confounding is removed.

**Interpretation boundary**: source videos only have video-level isolated-vocabulary or HMDB action labels. Temporal sign boundaries cannot be learned or evaluated from those labels, so this first model outputs a video-level activity candidate only. It does not identify Libras, determine linguistic validity, assess target text, or decide gloss-free readiness.
## Alternatives considered

- **SignCLIP** (Jiang et al., 2024) is a multilingual video-text representation pretrained on approximately 500k Spreadthesign pairs from up to 44 sign languages. It is not itself an open-world sign-vs-gesture classifier. The paper reports its best out-of-domain use after few-shot prompting/fine-tuning. Checkpoint/task compatibility is less direct for this first activity detector; do not download or use it in this feature absent a new technical finding.
- **MediaPipe Pose/Hand tasks** are used only as general pretrained landmark extractors. They do not classify signing, identify Libras, or validate linguistic content. A locally trained video-level classifier consumes derived body/hand motion summaries.
- **Feature009/010** remain references for isolated-sign class prediction and controlled synthetic perturbations. They do not supply true sign/non-sign labels or replace this activity task.

## Label reliability and evaluation design

| Evidence level | Source in this feature | Permitted interpretation |
|---|---|---|
| `SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE` | Existing V-LIBRASIL/MINDS vocabulary videos | Preliminary evidence of a curated sign example; not a frame-by-frame expert activity annotation. |
| `SOURCE_ACTION_LABEL` | HMDB51 action category | Original action-class target only. |
| `WEAK_NEGATIVE_CANDIDATE` | Explicitly selected HMDB records used for weak training/evaluation | Candidate non-sign activity based on the original action task; not a verified non-sign label. |
| `RESEARCHER_REVIEWED` | Empty until a documented reviewer inspects and records a judgment | Human-reviewed sample with reviewer/protocol/interval provenance; not automatically specialist validation. |
| `SPECIALIST_REFERENCE` | Empty unless a qualified sign-language specialist supplies adjudicated activity references | Only this evidence can support specialist-reference error estimates within its sampling scope. |
| `UNKNOWN_OR_AMBIGUOUS` | Unreviewed, failed, mixed, or disputed content | Do not force into a verified positive or negative class. |

Report held-out preliminary-positive recall and weak-HMDB rejection/errors with these labels. If no reviewed/expert examples are available, true-reference FPR/FNR remain **not estimable**; do not rename weak-label error counts as validated FPR/FNR. Report abstention coverage and conditional error by source and reliability level, with no validated operating threshold.

## Leakage and shortcut controls

- Partition first; all clips/windows/derived outputs from the same original and all exact duplicates stay in one partition.
- Group positive videos by `user_id`; preserve V-LIBRASIL and MINDS signer namespace separately.
- Preserve the HMDB official class labels and use its official split metadata if the selected file contains compatible split lists; otherwise create a deterministic source-video grouped split and record the policy.
- Feed pose/hand sequences and visibility evidence rather than full-frame color/background features, if the pinned model contract supports the input. Keep dataset/source IDs out of model predictors.
- Report per-corpus, per-class, per-signer, image-size, illumination and landmark-failure strata. A test-only HMDB source domain does not prove robust generalization to real Libras-domain negative video.

## References

1. Kuehne, H., Jhuang, H., Garrote, E., Poggio, T., & Serre, T. (2011). “HMDB: A Large Video Database for Human Motion Recognition.” ICCV. [Official Serre Lab page and download/license](https://serre.lab.brown.edu/hmdb51.html); [Serre Lab Hugging Face card](https://huggingface.co/datasets/Serrelab/hmdb51).
2. Moryossef, A., Tsochantaridis, I., Aharoni, R., Ebling, S., & Narayanan, S. (2020). “Real-Time Sign Language Detection using Human Pose Estimation.” SLRTP. [Paper](https://arxiv.org/abs/2008.04637); [MIT implementation and included pretrained weights](https://github.com/sign-language-processing/detection-train).
3. Hanke, T., Schulder, M., Konrad, R., & Jahn, E. (2020). “Extending the Public DGS Corpus in Size and Depth.” LREC 2020 Workshop on Sign Language Resources. [Public DGS Corpus](https://www.sign-lang.uni-hamburg.de/dgs-korpus/).
4. Google AI Edge. [MediaPipe Pose Landmarker documentation](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker); [Hand Landmarker documentation](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker).
5. Google AI Edge. [LandmarkProjectionCalculator source](https://github.com/google-ai-edge/mediapipe/blob/master/mediapipe/calculators/util/landmark_projection_calculator.cc) and [pose detection-to-ROI graph](https://github.com/google-ai-edge/mediapipe/blob/master/mediapipe/modules/pose_landmark/pose_detection_to_roi.pbtxt), consulted for the `NORM_RECT` warning and square-ROI handling.
6. Jiang, Z., Sant, G., Moryossef, A., Müller, M., Sennrich, R., & Ebling, S. (2024). “SignCLIP: Connecting Text and Sign Language by Contrastive Learning.” [Paper](https://arxiv.org/abs/2407.01264).
7. V-LIBRASIL and MINDS-Libras locally acquired dataset manifests and annotation files. Their pinned source revisions and canonical profiles are recorded in `app/data/manifests/` and the Stage 1/2 reports; this feature reuses those references without modifying them.

## Unresolved questions

- Can a sign-trained checkpoint be used for this task under the corpus terms? No: the Public DGS Corpus license directs other research to contact the project. The candidate remains unused pending rights clarification. General MediaPipe pose/hand task bundles load in the Windows `uv` environment.
- Do landmark coverage and hand-presence behavior vary substantially by source, video resolution, or signer? The feature pipeline records these strata; thresholds for rejecting low-quality evidence are not validated.
- How much label noise exists in HMDB action clips that contain communicative or sign-like movement?
- Do the three V-LIBRASIL articulator IDs and eight MINDS IDs permit a useful signer-disjoint test split for the target population? They are too few to claim generalization to all Libras signers.
- Independent specialist activity labels, temporal boundaries, Libras identity, language validity, and task-purpose references are not currently established.

## Implementation smoke-check (not model performance evidence)

A v1 smoke check used one existing MINDS-Libras clip and two HMDB51 action clips. It confirmed finite 19-feature vectors in stateless `IMAGE` mode; v1 fed non-square decoded frames and is superseded for expanded training. The current v2 extractor letterboxes every sampled frame to 640x640 while preserving aspect ratio. Initial v2 probes on a MINDS clip and an HMDB clip also produced finite features.

The `NORM_RECT without IMAGE_DIMENSIONS` projection warning persists with 640x640 task inputs. The upstream MediaPipe projection implementation warns when a normalized ROI is supplied without image dimensions; it falls back to normalized width/height and scales Z by ROI width. The Python Tasks interface used here does not expose that graph input. Square letterboxing removes variation in input frame aspect ratio, but does not prove projection is exact when the internal ROI is rotated or non-square; geometry and resulting feature sensitivity remain limitations. This warning is recorded as an unresolved implementation limitation, not a successful fix or model-performance result. Hand visibility currently uses MediaPipe's handedness-category confidence repeated over a detected hand's landmarks; it is a detection-confidence proxy, not landmark-specific visibility or calibrated uncertainty. The official task documentation describes the pose task as a general 33-landmark body estimator and the hand task as a 21-landmark hand estimator with handedness output; neither is a sign-language classifier ([Pose Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/pose_landmarker), [Hand Landmarker](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker)).

A handedness caveat remains: MediaPipe defines left/right relative to the subject and documents that horizontally mirrored input inverts those labels. The present feature schema has separate left/right hand channels and does not detect or normalize mirroring. This is a source/camera shortcut risk; predictions and per-source scores must be interpreted accordingly until mirror status is characterized or a laterality-invariant schema is evaluated.

## Full v2 execution and measured diagnostics

**Execution run**: `20261208T131500Z-full-v2-r2`; full extraction cache: `video-features-20261208T131300Z-full-v2.csv`. The acquired HMDB archive and the existing positive-source data were reused; no source dataset was reacquired. The frozen inventory contains 4,886 positive-source rows, with 9 unavailable V-LIBRASIL files excluded from local extraction, and HMDB contains 6,766 extracted clips versus the published corpus count of 6,849. All 3,536 selected HMDB rows remain `WEAK_NEGATIVE_CANDIDATE`; the other 3,230 HMDB action rows remain unlabeled for this binary task. No researcher-reviewed or specialist-reference examples are present.

The v2 extractor produced 8,016 `SUCCESS` rows and 368 `INSUFFICIENT_EVIDENCE` rows across 8,384 selected source rows (4,514 train, 1,954 validation, 1,916 test), with zero recorded extraction errors. The 19-feature classifier is a logistic regression trained with seed `20261206`; `C=10` was selected using validation labels. It used 1,947 training preliminary positives and 2,296 training weak HMDB candidates. Source-group and exact-fingerprint overlap checks reported no cross-partition overlap.

On the held-out test set, against the declared labels only, the confusion matrix is `[[408, 5], [3, 1446]]`, where rows are HMDB weak-negative candidates and preliminary positives; balanced accuracy is 0.9929. The five HMDB weak-label false-positive candidates and three preliminary-positive false-negative candidates are not gold-reference FP/FN rates. The per-source breakdown is 5/413 HMDB candidates classified as activity, 0/100 MINDS preliminary positives classified as inactive, and 3/1,349 V-LIBRASIL preliminary positives classified as inactive. Gold-reference FPR/FNR are not estimable because no independently reviewed reference subset exists.

The held-out diagnostic reveals a substantial MINDS signer-group instability: one validation signer group had 35% conditional error at full coverage while the held-out MINDS test signer group had 0 errors among 100 records at full coverage. There are only eight MINDS signer groups and three V-LIBRASIL articulator groups, so the result does not establish population-level generalization. Exploratory margin-based coverage/error curves are recorded by source and reliability, but are not calibrated and do not define a deployed cutoff. Runtime abstention is currently triggered only when pose evidence is missing. The probability output is uncalibrated.

The actual Portuguese CLI loaded the saved model for one held-out video and a two-video folder and emitted structured evidence. Those outputs establish execution/integration, not scientific validity. The model remains `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`. It detects a candidate for visible signing activity only; it does not identify Libras, provide temporal sign boundaries, validate linguistic content, inspect translation text annotations, or approve gloss-free readiness.

**Execution deviation and integrity**: full extraction ran in the Windows `uv` environment, not in a container with a read-only mount as originally planned. No raw writes were recorded; source fingerprints matched the frozen inventory for all 8,384 extracted rows. Outputs, predictions, and run records were written under `app/data/processed/signing-activity/`. This is an integrity check, not a claim of operating-system-enforced read-only isolation. The MediaPipe `NORM_RECT without IMAGE_DIMENSIONS` warning and horizontally mirrored laterality caveat remain unresolved.

**Reproducibility artifacts**: combined features and manifest, per-partition feature files/manifests, held-out predictions, run archive, model metadata/card, joblib weights and CLI JSONL outputs are retained under `app/data/processed/signing-activity/` and `app/model/`. See feature task T019 and the execution closeout for paths and digests.
