# Research: Libras Content Identification and Live Feasibility

**Date**: 2026-12-27
**Scope**: Targeted technical evidence scan for an experimental Libras-content identifier and a later Android live-camera feasibility test. This is not a systematic review, a benchmark run, or a validation of the current project models.

## Project evidence

- The feature 014 temporal model was trained for candidate sign-like activity and interval evidence. Its contract explicitly says activity alone does not identify Libras or establish translation readiness.
- The current acquired sources remain 4,086 V-LIBRASIL videos and 800 MINDS-Libras videos. Their available task labels are useful as preliminary isolated-sign positives, not independent language-level references for natural continuous Libras.
- HMDB51 labels remain weak human-action candidates. They do not certify absence of signing.
- Feature 009's 20 isolated-sign classes may provide an additional baseline. Recognition of those classes alone does not establish that a complete, natural video is Libras.
- No independent specialist-reviewed, continuous Libras-versus-common-gesture reference set or Android target-device measurement is recorded in the current feature artifacts.

### Local implementation and artifact reuse map

- Feature 009's isolated-sign experiment is implemented in `app/dataset/src/libras_translation/model/experiment.py`, `features.py`, and `isolated_sign.py`; its checkpoint and report remain a closed-set isolated-vocabulary reference.
- Feature 014's activity baseline is implemented in `app/dataset/src/libras_translation/model/activity_detector.py` and the temporal extension in `temporal_activity.py`. The current checkpoint remains an activity-only version; its activity score cannot be renamed as Libras identity.
- Feature 014's model API and Hub packaging are implemented in `app/dataset/src/libras_translation/model/hub.py`. The existing public repository is `mdba/libras-temporal-sign-activity-detector`; the planned content-identification capability is an evolution published to this same repository and URL after training and license review, preserving the existing checkpoint/version.
- The canonical source inventory to reuse is `app/data/processed/signing-activity/source-inventory-20261207T040200Z-full-v2.csv`; it already carries source label meaning, signer/source groups, reliability, fingerprints, exclusions and frozen partitions. Existing temporal feature/cache and held-out predictions under `app/data/processed/signing-activity-temporal/` must not be regenerated without an evidence-based reason.
- Feature 015's metadata snapshot `app/data/processed/libras-identification/inventory/feature015-metadata-inventory-20261227T184140Z.json` contains only path/stat/manifest metadata; no video was decoded or modified.
- The canonical inventory contains 11,652 source rows: 4,886 preliminary Libras source-task rows, 3,536 HMDB weak-negative candidates, and 3,230 HMDB rows left unlabeled for the prior binary activity task. These are supervision-role counts, not verified Libras/non-Libras ground truth.
- The snapshot shows 11,643 currently present paths and 9 absent V-LIBRASIL paths, all 9 also lacking recorded SHA-256 values. The acquisition manifest's declared paths do not reconcile with these 9 frozen inventory paths, so those rows stay excluded until identity/provenance is resolved; no download was attempted. File-size metadata matches for all present paths.
- There are 19 repeated SHA-256 groups. Six span old partitions, but all such rows are marked `EXCLUDED_DUPLICATE_CONFLICT`; no included duplicate hash group crosses partitions. There are 44 excluded rows total (32 duplicate-conflict, 3 exact-duplicate, 9 missing-file).
- V-LIBRASIL and MINDS-Libras acquisition manifests have repository revisions but no license statement. This is a release-rights gap: do not publish derived weights until the exact training and redistribution terms are verified. HMDB51's acquisition record lists CC-BY-4.0, ungated access and no additional terms, with archive size and hash recorded.

### Local implementation and artifact reuse map

- Feature 009's isolated-sign experiment is implemented in `app/dataset/src/libras_translation/model/experiment.py`, `features.py`, and `isolated_sign.py`; its checkpoint and report remain a closed-set isolated-vocabulary reference.
- Feature 014's activity baseline is implemented in `app/dataset/src/libras_translation/model/activity_detector.py` and the temporal extension in `temporal_activity.py`. The current checkpoint remains an activity-only version; its activity score cannot be renamed as Libras identity.
- Feature 014's model API and Hub packaging are implemented in `app/dataset/src/libras_translation/model/hub.py`. The existing public repository is `mdba/libras-temporal-sign-activity-detector`; the planned content-identification capability is an evolution published to this same repository and URL after training and the license review, preserving the existing checkpoint/version.
- The canonical source inventory to reuse is `app/data/processed/signing-activity/source-inventory-20261207T040200Z-full-v2.csv`; it already carries source label meaning, signer/source groups, reliability, fingerprints, exclusions and frozen partitions. The temporal feature/cache and held-out predictions already exist under `app/data/processed/signing-activity-temporal/` and must not be regenerated without an evidence-based reason.
- Acquisition revisions and current local availability are recorded in `app/data/manifests/v-librasil-raw.json`, `minds-libras-raw.json`, and `app/data/raw/hmdb51-raw/acquisition.json`. A metadata-only snapshot for this feature is written under `app/data/processed/libras-identification/inventory/`; it does not decode or modify media.
- The canonical inventory contains 11,652 source rows: 4,886 preliminary Libras source-task rows, 3,536 HMDB weak-negative candidates, and 3,230 HMDB rows left unlabeled for the prior binary activity task. These are supervision-role counts, not verified Libras/non-Libras ground truth.

## Scientific evidence and implications

### Activity detection is a narrower task than Libras identification

Pal et al. define sign-language detection as deciding whether someone is signing. Their signer-overlap study reports relative accuracy decreases of 4.17% on DGS and 6.27% on Signing in the Wild when overlap is removed. The paper supports signer-independent evaluation for detection; it does not establish Libras language identification.

Borg and Camilleri's Signing in the Wild work annotates signing, speaking, and other content and uses dynamic visual/motion features. This is a useful activity-versus-gesture precedent. The repository says the vetted set has 1,120 YouTube video URLs, sampled manual labels at 5 fps, and estimates 53.4 GB for the original videos. Its candidate URL list is explicitly unvetted and should not be used. The dataset repository has no explicit license file, and the video URLs point to third-party hosted material. Treat it as a research lead only; do not download or redistribute it until rights/access conditions are independently resolved.

### Isolated Libras examples do not establish natural continuous Libras

Silva, Estevam, and Menotti (SIBGRAPI 2024) describe V-LIBRASIL as 4,089 isolated sign videos. The project's canonical inventory is 4,086 videos; the paper's published count must not overwrite the frozen project count. The paper itself distinguishes short isolated sign videos from generated sentence-scale translation data. This supports using the local annotations as preliminary isolated-sign evidence while keeping continuous-language validity unproven.

Duarte et al. introduce How2Sign as over 80 hours and more than 35,000 sentence-aligned clips of **ASL**, with gloss, English text, and keypoints. The official site states CC BY-NC 4.0 and research-only use, says original How2 data cannot be redistributed, and lists very large RGB video partitions. It is a reference for continuous annotation and modeling, not a positive Libras source; its scale and terms do not fit a small selective acquisition without a separate license review.

AUTSL and FluentSigners-50 are Turkish and Kazakh-Russian sign-language resources, respectively. Their signer-independent and unseen-signer/sentence protocols can inform evaluation design. Their labels cannot be relabeled as Libras. No acquisition is planned for this feature unless a source and terms are reviewed and acquisition is authorized.

### Candidate model families

- Keep the feature 014 activity model and feature 009 isolated-sign model as separate baselines.
- SignCLIP (Jiang et al., EMNLP 2024) learns multilingual video/text representations from SpreadTheSign and reports retrieval and isolated-sign recognition experiments. This makes it a transfer-learning candidate, not evidence that it detects Libras in continuous real-world video. The exact checkpoint, preprocessing, model/code terms, and underlying data rights must be reviewed before reuse or redistribution.
- A small temporal classifier over existing pose/hand/face evidence is a lower-cost candidate, but using only hand motion risks confusing ordinary gesture with signing; facial and body evidence may matter. Compare alternatives on the same frozen groups rather than assume a model family is superior.
- Do not treat MediaPipe, a sign-language embedding, or a pretrained sign detector as a Libras classifier without empirical validation on relevant Libras and confusing negative examples.

### Android feasibility

Google documents MediaPipe Tasks for image, video, and live-stream modes. In live-stream mode, callbacks are asynchronous and frames may be dropped if processing is busy. The official LiteRT documentation demonstrates on-device Android inference and camera-based reference applications, and its Android performance guidance emphasizes measuring on the target device. These sources establish available engineering paths, not the performance of this project's weights.

A live claim therefore requires a named phone, Android/runtime versions, model hash, warm-up and steady-state measurements, latency, throughput, memory, skipped frames, and sustained behavior. No FPS or latency target is set in this plan because neither a target device nor a scientifically justified product threshold has been supplied. A measured prototype is not the same as a validated Libras identifier.

## Data and access review

| Resource | Evidence available | Relevance | Current decision |
|---|---|---|---|
| V-LIBRASIL | 4,086 canonical local videos; isolated-sign tasks | Preliminary Libras sign examples | Reuse existing data; do not redownload or change originals |
| MINDS-Libras | 800 canonical local videos; isolated-sign tasks | Preliminary Libras sign examples | Reuse existing data; do not redownload or change originals |
| HMDB51 | Acquired official archive; generic action labels | Weak motion/gesture confounder candidates | Reuse only with existing weak-label policy |
| Signing in the Wild | 1,120 vetted video URLs; S/P/other/? at 5 fps; ~53.4 GB stated by project; no explicit license located | Sign-like activity vs speaking/other | No download; license and third-party video access remain unresolved |
| How2Sign | >80 hours ASL; official site states CC BY-NC 4.0 and research-only; large RGB partitions | Continuous-language annotation and modeling reference | No download; not Libras; no model-positive relabeling |
| AUTSL / FluentSigners-50 | Other sign languages and signer-independent protocols | Split and evaluation design references | No download; not Libras positives |

### Supplemental real gesture data: IPN Hand acquired and inventoried

The existing V-LIBRASIL/MINDS-versus-HMDB labels are fully aligned with dataset source, so their held-out-group performance cannot establish source-independent Libras identification. A small real gesture corpus would directly improve the negative/confounder coverage.

| Resource | Primary source, license, scale and size | Scientific role and limits | Decision |
|---|---|---|---|
| IPN Hand | [Official project](https://gibranbenitez.github.io/IPN_Hand/) states CC BY 4.0 for data/annotations, 200 source videos at 640×480/30 fps (~4.6 GB; local archives contain 200 AVI files), 50 subjects, 13 HCI gestures, and a 364 KB annotation bundle. The peer-reviewed ICPR 2020 paper reports over 4,000 gesture instances and 800,000 RGB frames. | Real dynamic/static hand gestures and natural non-gesture movement segments; useful ordinary-gesture confounders and temporal negatives. It does not contain Libras, conversational video, or other sign languages. | Acquired with user authorization on 2026-12-27; use only as weak HCI gesture/background candidates, not expert-reviewed negatives. |
| GESRes | The 2025 *Scientific Data* article reports 2,373 gesture annotations and 6.7 GB for the full repository. Annotation data use CC BY; the associated videos use CC BY-NC-SA or are linked externally where the original owner has no explicit reuse license. | Spontaneous co-speech gesture examples are relevant to influencer-like/confusing motion, but the exact subset of videos that can be acquired under compatible terms is not specified by the summary and commercial reuse is restricted. | Do not acquire until per-video rights, count and size are established and the terms are reviewed. |
| Signing in the Wild | Project reports 1,120 vetted YouTube URLs and an estimated 53.4 GB for all videos; its dataset repository has no explicit video-reuse license located. | Includes signing, speaking with gestures, other, and unknown labels; strong task relevance, but large and rights unresolved. | No acquisition. |

The user authorized acquisition of the IPN Hand dataset. The five official archives and the public annotation folder are now local under `app/data/raw/ipn-hand-raw/`; `acquisition.json` records license, provenance, archive sizes and SHA-256 values, annotation-file hashes, and interpretation limits. All 200 AVI files were extracted into the separate `videos/` directory after safe-member validation. The inventory under `app/data/processed/libras-identification/ipn-hand-inventory-20261227T000000Z.csv` preserves the official 148/52 train/test split and weak-label status. The annotations comprise temporal HCI gestures and non-gesture intervals; these do not provide specialist-reviewed Libras negatives.

Any additional dataset still requires source, access/license terms, sample count, approximate size, and scientific role review before acquisition. No other data source has been acquired.

## Decisions

1. Define the target as **evidence of Libras content**, separately from sign-like activity and translation readiness.
2. Keep source labels, weak supervision, researcher review, specialist references, predictions, deterministic media facts, and automated decisions distinct.
3. Train exploratory candidates from lawful available labels when useful; missing expert references limit scientific claims but do not automatically prohibit exploratory training.
4. Freeze signer/source group and duplicate-aware splits before feature/model selection. Keep derivatives with their parent group.
5. Report class/source-specific confusion and false positives/negatives, open-set/unknown behavior, abstention/coverage, and generalization with denominators and label reliability. Calibration, thresholds, weights, and any aggregate score stay unvalidated until justified with independent evidence.
6. Compare at least the existing activity/isolated-sign baselines with a lightweight transfer candidate where licensing and reproducibility permit. Do not select SignCLIP in advance.
7. Keep Android deployment as an experimental feasibility measure. Use a target device and real stream measurements before making a real-time claim.

## Unresolved evidence

- Current source labels do not provide specialist-verified natural continuous Libras intervals.
- IPN Hand provides licensed ordinary HCI gestures and background intervals, but real conversational/influencer-like videos and specialist-reviewed non-sign references remain unavailable.
- Other-language sign examples can support unknown/out-of-scope tests only when source and labels are reliable; they cannot be called Libras.
- The appropriate target Android device, runtime, user experience, and measurable latency target remain unspecified.
- SignCLIP and other pretrained checkpoint reuse depends on a separate license, data-use, compute, and compatibility check.

## References

- Pal, A., Huber, S., Chaabani, C., Manzotti, A., & Koller, O. (2023). *On the Importance of Signer Overlap for Sign Language Detection*. arXiv:2303.10782. https://arxiv.org/abs/2303.10782
- Borg, M., & Camilleri, K. P. (2019). *Sign Language Detection “In the Wild” with Recurrent Neural Networks*. ICASSP paper and dataset description: https://mark-borg.github.io/papers/icassp_mb.pdf ; repository: https://github.com/mark-borg/Signing-in-the-Wild-dataset
- Silva, D. V. da, Estevam, V., & Menotti, D. (2024). *Less is more: concatenating videos for Sign Language Translation from a small set of signs*. SIBGRAPI 2024. https://arxiv.org/abs/2409.01506 ; DOI: https://doi.org/10.48550/arXiv.2409.01506
- Duarte, A., Palaskar, S., Ventura, L., Ghadiyaram, D., DeHaan, K., Metze, F., Torres, J., & Giró-i-Nieto, X. (2021). *How2Sign: A Large-Scale Multimodal Dataset for Continuous American Sign Language*. CVPR 2021. DOI: https://doi.org/10.1109/CVPR46437.2021.00276 ; official dataset/licensing: https://how2sign.github.io/
- Jiang, Z., Sant, G., Moryossef, A., Müller, M., Sennrich, R., & Ebling, S. (2024). *SignCLIP: Connecting Text and Sign Language by Contrastive Learning*. EMNLP 2024, pp. 9171–9193. DOI: https://doi.org/10.18653/v1/2024.emnlp-main.518
- Artiaga, K., Kamila, S., Afli, H., Lynch, C., & Hasanuzzaman, M. (2025). *Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation*. Findings of EMNLP 2025, pp. 18379–18391. DOI: https://doi.org/10.18653/v1/2025.findings-emnlp.997
- Sincan, O. M., Keles, H. Y., & Kındıroğlu, A. A. (2021). *ChaLearn LAP Large Scale Signer Independent Isolated Sign Language Recognition Challenge*. CVPR Workshops 2021. https://openaccess.thecvf.com/content/CVPR2021W/ChaLearn/papers/Sincan_ChaLearn_LAP_Large_Scale_Signer_Independent_Isolated_Sign_Language_Recognition_Challenge_CVPRW_2021_paper.pdf
- Google AI Edge. *MediaPipe Tasks for Android* and *LiteRT on Android*. https://developers.google.com/edge/mediapipe/solutions and https://developer.android.com/ai/custom
- Benitez-Garcia, G., Olivares-Mercado, J., Sanchez-Perez, G., & Yanai, K. (2021). *IPN Hand: A Video Dataset and Benchmark for Real-Time Continuous Hand Gesture Recognition*. ICPR 2020. https://arxiv.org/abs/2005.02134 ; official project and license/size: https://gibranbenitez.github.io/IPN_Hand/
- *A richly annotated dataset of co-speech hand gestures across diverse speaker contexts*. Scientific Data (2025). https://doi.org/10.1038/s41597-025-06020-6


### IPN Hand acquisition and first content-head baseline (2026-12-27)

- The five official archives matched the source-listed byte sizes; streaming SHA-256 values and safe relative archive-member paths are recorded in `app/data/raw/ipn-hand-raw/acquisition.json`. The official project page describes original MP4, but the downloaded archives contain 200 AVI files. All eight files returned from the annotation folder were preserved; the page describes six TXT and one CSV, so the extra workbook is recorded separately.
- `app/data/processed/libras-identification/ipn-hand-inventory-20261227T000000Z.csv` records one row per source video, file SHA-256, official split, interval count and label set. Labels remain `WEAK_NEGATIVE_CANDIDATE` and `NOT_SPECIALIST_REVIEWED`. The official split is subject-disjoint (148 train / 52 test); this is an IPN source-level protocol and does not make its labels a Libras reference.
- The preserved frozen feature-011 inventory contains 4,049 eligible V-LIBRASIL records, 800 MINDS-Libras records and 3,535 HMDB51 candidates. Its remaining 37 V-LIBRASIL rows are already recorded as 28 `EXCLUDED_DUPLICATE_CONFLICT` and 9 `EXCLUDED_MISSING_FILE`; this was not changed or repaired by reopening the data. The separate current acquisition metadata still reports 4,086 local V-LIBRASIL files, so the frozen-inventory reconciliation gap remains explicit. The combined feature-015 inventory `app/data/processed/libras-identification/training-inventory-20261227T212719Z-ipn/training-inventory.csv` adds all 200 IPN rows and has 8,584 eligible records; its sibling `training-inventory-report.json` records source/partition denominators and leakage checks. It reuses the existing splits and does not alter or remove any of the 4,886 acquired originals.
- The first feature-015 baseline already trained before IPN acquisition is `app/model/libras-temporal-content-head-experimental-feature015-20261227T194500Z-v1.joblib`; its metadata and exact weak-label results are next to the checkpoint. It was trained on existing V-LIBRASIL/MINDS isolated-sign source labels versus HMDB weak action candidates, before IPN features entered the experiment.
- The baseline's held-out group comparison is conditional on source labels and remains source-confounded. On the weak held-out partition it marked 28 of 413 HMDB action candidates as positive and 0 of 1,449 isolated-sign preliminary positives as negative. These are source-label error candidates, not specialist-measured false-positive/false-negative rates.
- The positive-source holdout diagnostics found 10 HMDB weak false-positive candidates when MINDS was held out, and 35 when V-LIBRASIL was held out; each held-out set comprised isolated-sign source videos. These results are exploratory and do not establish generalization to natural continuous Libras.
- The audiovisual preflight used one official train and one official test AVI. The existing extractor produced `SUCCESS` for both, with 1,269 and 1,329 sampled frames, respectively; wall time was 3m51s. This is pipeline compatibility evidence only, not model-performance evidence. The complete 200-video temporal extraction is in progress in the pinned Docker image; raw is read-only and processed output is writable. Toolchain details are in `app/data/processed/libras-identification/ipn-temporal-extraction-plan-20261227T000000Z/toolchain.json`.
- The official test extraction completed with 52/52 `SUCCESS`, zero insufficient-evidence sequences and zero errors, recorded in `app/data/processed/signing-activity-temporal/feature015-ipn-docker-20261227T204000Z-test/run-manifest.json`. Both official training chunks completed with 74/74 `SUCCESS`, zero insufficient-evidence sequences and zero errors each. Together, the three manifests cover all 200 IPN videos; test rows were excluded from fitting and hyperparameter selection.
- The trainer now reports a validation-derived candidate abstention-margin curve and evaluates its coverage and candidate errors on held-out videos. These are explicitly conditional on preliminary/weak source labels; they do not select a scientific or production abstention threshold. No score is calibrated. No confidence, threshold, abstention cutoff, or aggregate readiness score is scientifically validated.

### IPN-aware content-head v2 (2026-12-27)

- Read-only consolidation joined the frozen 8,384-row feature sequence manifest with the 200 IPN temporal extraction rows. All 8,584 inventory parents are represented; 8,216 sequences succeeded and 368 existing sequences remain `INSUFFICIENT_EVIDENCE`. There were no missing cache files for successful sequences. The preparation report is `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/preparation-report.json`; the 66,616-row window table is in the same run directory. Labels remain inherited video-level preliminary/weak labels, not gold temporal annotations.
- The new checkpoint is `app/model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib` with sidecar metadata. SHA-256: `d1dafd592b19774c8f61bc731fbe4a950b1e4ffc09b250f4325b493afecedf12`. It extends the same `libras-temporal-sign-activity-detector` lineage while preserving the Feature 014 activity checkpoint and Feature 015 v1 checkpoint. It is a content head over the temporal feature schema, not an independently validated Libras-language recognizer.
- The model used 148 official IPN training videos as weak HCI-gesture/background candidates. The official 52-video subject-disjoint IPN test set was excluded from fitting and hyperparameter selection. Validation selected `C=10.0` among four candidates on weak/preliminary parent labels. The held-out confusion matrix, ordered `[weak negative candidate, preliminary sign positive]`, is `[[387, 78], [0, 1449]]`; this includes HMDB and IPN weak-negative candidates and source-positive V-LIBRASIL/MINDS examples. Balanced accuracy `0.9161` is conditional on these labels only, not scientific identification accuracy.
- By test source, the model marked 50/52 IPN weak HCI gesture/background candidates as positive Libras-sign-example candidates, and 28/413 HMDB action candidates as positive. These are weak-label false-positive candidates, not specialist-confirmed false positives. The held-out IPN finding warns that ordinary HCI gestures are not separated by this content head. It prevents interpreting positive-source retention as language identification or readiness for publication.
- Validation-derived abstention margins were inspected, without selecting a calibrated operating threshold. At the validation 0.25 margin quantile, test coverage was 79.5%; among accepted weak negatives, 17 HMDB plus 50 IPN candidates were predicted positive. At the 0.5 quantile, coverage was 53.9%, with 10 candidate errors among accepted weak negatives (including 10 of 52 IPN). These counts remain conditional on source labels; raw scores are not confidence percentages.
- A full CLI inference was executed on IPN official test video `1CM1_1_R_#217.avi`, whose hash is recorded in its report. The CLI returned `LIBRAS_EVIDENCE` with nine candidate windows, while the activity component did not produce a candidate activity interval. This is a failure case against an IPN weak HCI/background candidate, not proof that the video contains or does not contain Libras. The report is `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/run-v2/heldout-ipn-test-video-inference.json`.
- Public release remains blocked: local V-LIBRASIL terms do not explicitly permit derived public weights, and the exact local MINDS subset-to-license mapping is unresolved. The checkpoint remains local; no Hugging Face upload occurred.


## License and model-release review (2026-12-27)

This is a data-use and publication gate. It does not block private exploratory training with the locally acquired data, but it does block public upload of a model trained on V-LIBRASIL until the rights holder grants written permission.

| Source | Primary evidence and local correspondence | Private research training | Public model weights |
|---|---|---|---|
| V-LIBRASIL local mirror (4,086 videos) | The [IEEE DataPort V-LIBRASIL record](https://ieee-dataport.org/documents/v-librasil-new-dataset-signs-brazilian-sign-language-libras) lists 4,089 signs and research/education use terms, and says the dataset may not be redistributed without permission. The local `ibmectech/v-librasil-raw` mirror has no declared license; its 4,086 files are not yet mapped to the licensed DataPort revision. | Research/education use is described in the DataPort terms. | **Blocked** until written permission for derived model weights is obtained; the terms do not explicitly authorize public weights. No videos, frames or clips may be included in a public bundle. |
| MINDS-Libras local mirror (800 videos) | The official [Zenodo 2019 record](https://zenodo.org/records/2667329) and [RGB-D record](https://zenodo.org/records/4322984) state CC BY 4.0. The local `ibmectech/minds-libras-raw` mirror has no license field and contains 800 videos/8 signers, while the cited Zenodo records describe larger releases. Exact file-to-revision correspondence is unresolved. | The official CC BY 4.0 source permits reuse with attribution, but the local subset must be tied to that record. | Not explicitly named by the dataset license as trained weights. Reassess after matching the local subset, recording attribution and reviewing image/person rights. |
| HMDB51 | The acquired official archive manifest records CC BY 4.0. | Permitted under the recorded source license. | Include attribution and provenance; still subject to the V-LIBRASIL gate for the combined model. |
| IPN Hand | The [official IPN Hand project](https://gibranbenitez.github.io/IPN_Hand/) states CC BY 4.0 for data/annotations. | Permitted under that license. | Include attribution and source metadata; labels remain weak HCI gesture/background candidates. |

The license of a paper, GitHub downloader, or mirror is not the license of source videos. The local manifests and public mirror metadata do not establish a license for either local Libras subset. The count differences remain recorded and have not been reconciled by redownloading data.

**Release decision:** keep the evolved model local and experimental. Do not upload to `mdba/libras-temporal-sign-activity-detector` until V-LIBRASIL weights permission is documented and the local MINDS subset is mapped to a licensed Zenodo revision. The same model repository and URL remain the intended publication target; no separate model repository is planned.


### IPN-aware content-head v2 (2026-12-27)

- Read-only consolidation joined the frozen 8,384-row feature sequence manifest with the 200 IPN temporal extraction rows. All 8,584 inventory parents are represented; 8,216 sequences succeeded and 368 existing sequences remain `INSUFFICIENT_EVIDENCE`. There were no missing cache files for successful sequences. The preparation report is `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/preparation-report.json`; the 66,616-row window table is in the same run directory. Labels remain inherited video-level preliminary/weak labels, not gold temporal annotations.
- The new checkpoint is `app/model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib` with sidecar metadata. SHA-256: `d1dafd592b19774c8f61bc731fbe4a950b1e4ffc09b250f4325b493afecedf12`. It extends the same `libras-temporal-sign-activity-detector` lineage while preserving Feature 014 and v1. It is a content head over temporal features, not a validated Libras-language recognizer.
- The model used 148 official IPN training videos as weak HCI-gesture/background candidates. The official 52-video subject-disjoint IPN test set was excluded from fitting and hyperparameter selection. Validation selected `C=10.0` among four candidates on weak/preliminary parent labels. The held-out confusion matrix, ordered `[weak negative candidate, preliminary sign positive]`, is `[[387, 78], [0, 1449]]`. Balanced accuracy `0.9161` is conditional on these labels only, not scientific identification accuracy.
- By test source, the model marked 50/52 IPN weak HCI gesture/background candidates as positive Libras-sign-example candidates, and 28/413 HMDB action candidates as positive. These are weak-label error candidates, not specialist-confirmed false positives. The IPN result warns that ordinary HCI gestures are not separated by this content head.
- Validation-derived abstention margins were inspected without selecting a calibrated operating threshold. At the validation 0.25 margin quantile, test coverage was 79.5%; 17 HMDB plus 50 IPN accepted weak-negative candidates were predicted positive. At the 0.5 quantile, coverage was 53.9%, with 10 candidate errors among accepted weak negatives (10/52 IPN). Raw scores are not confidence percentages.
- Full CLI inference ran on official test video `1CM1_1_R_#217.avi`. It returned `LIBRAS_EVIDENCE` with nine candidate windows, while the activity component did not produce an activity interval. This is a failure case against an IPN weak HCI/background candidate, not proof about the video’s language. Its JSON report is `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/run-v2/heldout-ipn-test-video-inference.json`.
- Public release remains blocked: local V-LIBRASIL terms do not explicitly permit derived public weights, and the exact local MINDS subset-to-license mapping is unresolved. The checkpoint remains local; no Hugging Face upload occurred.

Earlier lines saying the second extraction chunk was active or the v2 was pending describe an intermediate state and are superseded by this completed run record.


### Source-balanced weighting ablation v3 (2026-12-27)

- A direct response to the v2 source-confounding warning trained an additional preserved candidate with each dataset receiving equal total parent weight within each supervision role. The code exposes this as `source_balanced_by_dataset`; the default remains the v2 `EQUAL_PARENT_WEIGHT` policy. Artifact: `app/model/libras-temporal-content-head-experimental-feature015-20261227T231500Z-v3-source-balanced.joblib` and its metadata. SHA-256: `b010a228f0cfa668f14debed957fbd9c2f46733e8a5f66fe7ae4756b80509d59`. Run outputs are in `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/run-v3-source-balanced/`.
- The weak-label validation search selected `C=10`; parent balanced accuracy was 0.762, materially below the v2 candidate's 0.964 under its different weighting policy. The held-out weak-label diagnostic was `[[220,245],[1,1448]]`; source breakdown marked 51/52 IPN and 194/413 HMDB weak-negative candidates positive. This did not improve separation and the v3 weighting policy is not selected for the evolved candidate.
- The v3 experiment was formulated after inspecting the v2 test-set errors. Therefore its test results are post-hoc diagnostics on a test set already used to inform a modeling hypothesis; they are not an independent final evaluation and must not be presented as such. The v2 test results remain the original pre-v3 held-out estimate, though they still use weak source labels and do not establish Libras identification. A fresh, independently reviewed test set is required for confirmatory evaluation.
- A deterministic unit test checks equal source-role mass, and an end-to-end fixture trains/loads the source-balanced option. No threshold or calibration was changed; neither v2 nor v3 is scientifically validated.


### Executable folder inference and Android feasibility check (2026-12-27)

- The actual CLI folder path ran on a one-file folder containing a Windows hard link to the held-out IPN test AVI; the original raw video bytes and directory were not changed. It wrote the single consolidated report `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/run-v2/heldout-ipn-test-folder-report.json`, with one result `LIBRAS_EVIDENCE`. This reproduces the single-video candidate result and validates the local batch plumbing, not Libras correctness.
- The Python local environment successfully loaded the v2 content weights, loaded the Feature 014 activity checkpoint and MediaPipe task assets, and completed single-video and one-video-folder inference. A clean, separate environment and a remote/offline Hugging Face v2 download/cache test are not available because v2 is not published. T028 therefore remains open in part.
- Android feasibility preflight found `adb` is not installed and no connected device can be measured. The v2 content head and Feature 014 activity checkpoint are Python/joblib artifacts; no Android export or Python-to-Android parity artifact exists. Although MediaPipe task files are present for Python extraction, their Android packaging/runtime and the compound pipeline have not been verified. The current go/no-go is **NO-GO for Android implementation now**: no named target device/runtime, no export parity, and content-head confusion with IPN gesture candidates remains unresolved. This does not block local recorded-video experimentation.
- Android measurements are `NOT_MEASURED` because ADB and a target device are absent. No Android code or latency claim was produced.
