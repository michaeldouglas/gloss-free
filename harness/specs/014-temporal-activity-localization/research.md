# Research: Temporal Activity Evidence from Weak Video Labels

**Date**: 2026-12-08  
**Scope**: Targeted primary-source review for a first temporal sign-activity candidate. This is not a systematic literature review.

## Scientific evidence

### Weakly supervised temporal localization

Paul, Roy, and Roy-Chowdhury (ECCV 2018) describe W-TALC, a temporal activity-localization method trained with video-level labels rather than frame-wise labels. The paper combines video similarity constraints with multiple-instance learning and reports temporal localization benchmarks on THUMOS14 and ActivityNet1.2. This supports the feasibility of studying temporal localization under weak video supervision. It does not show that the method or its benchmark performance transfers to isolated Libras clips, MediaPipe landmarks, HMDB51 candidates, or gloss-free dataset readiness.

- Paul, S., Roy, S., & Roy-Chowdhury, A. K. (2018). W-TALC: Weakly-supervised Temporal Activity Localization and Classification. ECCV 2018. [Author version hosted by CVF](https://openaccess.thecvf.com/content_ECCV_2018/papers/Sujoy_Paul_W-TALC_Weakly-supervised_Temporal_ECCV_2018_paper.pdf)

Prior work on signer-disjoint evaluation and the local feature 012 audit motivate retaining signer/source groups as indivisible units. Feature 012 found that aggregate changes can conceal group-specific regressions; its findings concern the current project data and remain descriptive because there are few signer groups and the available labels are preliminary/weak. See [feature 012 research](../../specs/012-activity-generalization-audit/research.md) and [feature 012 closeout](../../artifacts/reports/executions/feature012-activity-generalization-closeout-2026-12-08.md).

## Current local evidence

- Feature 011 provides a real saved video-level detector, its frozen split inventory, a cache of aggregate features and an experimental baseline. The extractor samples landmarks at 10 FPS, derives 75-point motion magnitudes, then reduces a video to 19 summary features. It currently discards temporal positions.
- The frozen inventory contains 4,886 preliminary positive source rows, 3,536 selected HMDB weak-negative candidates and 3,230 HMDB rows left unlabeled for the binary task. Nine positive V-LIBRASIL files were unavailable locally in that execution. The existing train/validation/test partition and group fields must remain authoritative.
- The acquired HMDB labels describe human actions; they do not prove absence of signing. Libras vocabulary/example labels do not provide specialist-reviewed activity intervals.
- No independent researcher/specialist temporal reference labels are currently recorded. Therefore expert-reference temporal false-positive/false-negative rates and scientific calibration are not estimable.

## Methodological hypothesis for this increment

A sequence of short temporal windows over the existing pose/hand motion representation may expose localized activity that a 19-value whole-video summary hides. Training windows from video-level source labels is weak supervision: window labels inherit the parent video label as a candidate training signal and must never be represented as verified frame truth. Longer parents contribute more windows under fixed-duration windowing; this distribution is reported by parent and group. Do not introduce a manually chosen readiness weight.

Controlled synthetic mixtures can test whether the pipeline preserves parent order, offsets and source transitions. Their labels remain inherited from weak parent labels. A splice boundary is known from the construction manifest, but it is not a gold boundary for sign production; windows crossing the splice are mixed/uncertain and excluded from single-class segment metrics.

The candidate will be compared to the frozen feature 011 baseline using only existing source rows and split assignments. Any candidate operating point is selected on validation only and reported as weak-label-conditioned and scientifically unvalidated. The locked test partition will not tune features, model settings or thresholds. Probabilities remain uncalibrated; coverage/risk diagnostics do not establish a deployed abstention rule.

## Candidate and excluded alternatives

- Reuse the official MediaPipe pose and hand assets as general landmark extractors; train a small window classifier with existing scikit-learn. This keeps the application dependency set and the existing flat Python architecture.
- Retain the feature 011 video-level model as the baseline; do not overwrite or promote it automatically.
- Keep the DGS-trained checkpoint unused. Its code license does not resolve the Public DGS Corpus usage restriction recorded in feature 011.
- Do not download IPN Hand or any other dataset in this feature. IPN Hand has temporal gesture annotations and an official CC BY 4.0 statement, but the user's specific acquisition authorization has not been granted. Its official page is documented for future review: [IPN Hand](https://gibranbenitez.github.io/IPN_Hand/).
- Do not use SignCLIP or multimodal foundation checkpoints here: the current scientific task is temporal candidate activity evidence, while model/data-use rights and task compatibility would need separate verification.

## Decisions and limitations

1. Keep every parent, derivative, window and prediction tied to the frozen inventory, exact parent fingerprints, source-qualified signer group and existing partition.
2. Use only same-partition parents in each synthetic mixture; produce train derivatives from train parents and held-out derivatives only for their matching validation/test partitions.
3. Record FFmpeg/ffprobe version, commands, frame rate, time base, encoding, source and output offsets, hashes, failures and decoded metadata for each derivative.
4. Treat all temporal labels inherited from video labels as weak; keep synthetic construction-boundary metrics separate from localization metrics against reviewed natural intervals.
5. Do not infer Libras identity, linguistic correctness, target text presence/quality or gloss-free readiness from activity scores.
6. If the pinned video container is unavailable, do not silently replace its isolation contract with host processing. Record the runtime failure and resolve it before a raw-video processing run.

## Open scientific questions

- How much of a positive video is actual signing activity, rather than preparation, pause or transition?
- Do temporal windows reduce the current source/signer instability or merely add another source shortcut?
- How often do HMDB weak candidates contain gesture/sign-like activity?
- Does a validation-selected operating point survive a source/signer-disjoint test under weak labels?
- Can uncertainty and abstention be empirically characterized without independent expert references?
- Which interval evaluation claims are defensible before a separately authorized, temporal-annotation dataset or specialist review is available?

