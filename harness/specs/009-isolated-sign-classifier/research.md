# Research: Experimental Isolated-Sign Classifier

**Date**: 2026-12-06  
**Evidence scope**: Read-only annotation inventory plus published primary/benchmark sources; no inference or training claims in this document.

## Local evidence

The existing `MINDS-Libras` `annotations.csv` has 800 rows, 800 unique `video_id`, 20 classes and 8 distinct `user_id` values; observed coverage is exactly 40 examples/class, 8 signers/class, and 5 clips/class×signer. Required label fields have no nulls or duplicates. The README documents it as word-level isolated sign recognition. Video files are named by `video_id` in `data/raw/minds-libras-raw/videos/`; resolve and validate all 800 before any training. These labels supervise isolated class recognition only. They do not provide negative examples, sentence targets, sign-language identity labels, task suitability judgments, temporal segment references or gloss-free adequacy judgments.

V-LIBRASIL's previously inspected label structure is 1,364 classes, 3 signers and 2–3 examples per class; this is not combined into this initial experiment because it has substantially less per-class signer coverage and a different vocabulary. This is a design limitation, not a claim that it is intrinsically unsuitable.

## Decisions

### Use a signer-disjoint grouped evaluation

**Decision**: Four deterministic folds over the eight `user_id` groups, two signers held out per fold. All examples from a signer stay together. Every clip gets one OOF prediction. Report pooled and per-signer metrics; train the final inference artifact separately on all data.

**Rationale / evidence**: Artiaga et al. (2025) experimentally demonstrate that signer-dependent SLT evaluation can overstate generalization and recommend signer-independent protocols. Their work is on SLT benchmarks, not this isolated-sign dataset, so it motivates control of signer leakage but does not guarantee external validity here. The ICCV SignEval 2025 challenge includes signer-independent tracks, reinforcing that signer-held-out evaluation is an established protocol concern.

**Methodological hypothesis**: With 8 signers, 4-fold grouping retains 6 training signers and tests 2 per fold, giving each signer held-out predictions in exactly one fold. It estimates performance on new signers sampled from this small corpus; it cannot establish generalization to the broader Libras community or other recording domains.

### Start with a compact temporal visual baseline

**Decision**: Use evenly spaced full-frame samples; grayscale letterbox; spatial gradient histograms plus inter-frame difference summaries; fixed linear SVM, without hyperparameter search.

**Evidence**: Lim, Tan & Tan (2016) investigate block-based optical-flow histograms for isolated sign recognition, showing that spatially localized motion descriptors have been studied for the task. This does not validate the simpler frame-difference/HOG features proposed here, nor does it support any expected performance.

**Engineering hypothesis**: A compact fixed descriptor avoids model downloads and fits the already pinned environment. It is a reproducible baseline; errors and resolution limits must be measured, especially for fine handshape. No person/hand detector is included and no visibility or linguistic adequacy is inferred.

### Metrics

**Decision**: From actual pooled OOF predictions compute accuracy, balanced accuracy, macro-F1, per-class precision/recall/F1, confusion matrix, per-signer accuracy/macro-F1, and signer bootstrap intervals (resampling signer groups, reporting the small number of groups). Also record fold membership and inference/decode failures (any failure blocks a complete run).

These are classification diagnostics for the 20 labels, not readiness metrics. With eight signer clusters, bootstrap intervals are descriptive and unstable; no significance claim or acceptance threshold is set. Do not select hyperparameters using the OOF results. No confidence calibration or open-set/abstention metrics are claimed.

## Bibliography (primary sources)

1. Kian Ming Lim, Alan W. C. Tan, and Shing Chiang Tan. 2016. “Block-based histogram of optical flow for isolated sign language recognition.” *Journal of Visual Communication and Image Representation*, 40(B), 538–545. DOI: [10.1016/j.jvcir.2016.07.020](https://doi.org/10.1016/j.jvcir.2016.07.020). Article page: https://www.sciencedirect.com/science/article/abs/pii/S1047320316301468. Pertinence: motion/spatial visual descriptors in isolated recognition; not direct support for the proposed feature recipe.
2. Keren Artiaga, Sabyasachi Kamila, Haithem Afli, Conor Lynch, and Mohammed Hasanuzzaman. 2025. “Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation.” *Findings of EMNLP 2025*, 18379–18391. DOI: [10.18653/v1/2025.findings-emnlp.997](https://doi.org/10.18653/v1/2025.findings-emnlp.997). ACL Anthology: https://aclanthology.org/2025.findings-emnlp.997/. Pertinence: direct signer-fold evidence in SLT; used to justify signer exclusion as a leakage control, not to infer performance for this ISLR task.
3. Mahmoud Luqman et al. 2025. “The SignEval 2025 Challenge at the ICCV Multimodal Sign Language Recognition Workshop: Results and Discussion.” ICCV Workshops 2025. Primary proceedings PDF: https://openaccess.thecvf.com/content/ICCV2025W/MSLR/papers/Luqman_The_SignEval_2025_Challenge_at_the_ICCV_Multimodal_Sign_Language_ICCVW_2025_paper.pdf. Pertinence: benchmark includes explicit signer-independent recognition tracks; protocol context only.
4. MINDS-Libras dataset card / maintainer-provided README, `ibmectech/minds-libras-raw`, locally acquired copy and source: https://huggingface.co/datasets/ibmectech/minds-libras-raw. Pertinence: dataset layout, word-level isolated label scope and stated 800/20/8 composition. This is dataset documentation, not a peer-reviewed performance study.

## Unresolved scientific questions

- Whether features preserve sufficient manual and non-manual detail for this dataset; report empirical class/signers errors and avoid linguistic interpretation.
- Whether future readiness components can detect signing activity, identify Libras, distinguish gloss-free source videos, assess text target and reject mixed/negative examples. The present labels cannot answer these.
- Whether the final classifier confidence can support calibrated abstention; this requires separate held-out calibration and human-labeled in/out-of-domain evidence.
- Whether errors reflect label noise or legitimate signer variation; no specialist adjudication exists in this training label set.

## Complementary-data reconnaissance for the global readiness goal (metadata only)

This search did not access gated files or download any data.

- **Captar-Libras** is a promising Libras continuous-sentence corpus: its project page describes over 24,000 sequences, 78 signers, 375 sentences, frame-aligned gloss annotations, Portuguese text annotations, and a signer-independent split. The Hugging Face page requires credentialized access and lists CC-BY-NC-ND-4.0 and 4.33 TB total size. It may provide continuous positive signing/context, but the public description does not establish that it contains curated non-signing negative intervals or mixed-content suitability labels. Access and license compatibility with model training and distributing weights must be confirmed before use. Sources: https://verlab.github.io/captar-libras/ and https://huggingface.co/datasets/cauamp/captarlibras.
- **Libras Healthcare Corpus** (Mozilla Data Collective) describes continuous and elicited Libras recordings with Portuguese subtitles and segment annotations, but its public purchase page lists 40.30 GB and US$31,500. It is not considered for acquisition without explicit budget authorization. Source: https://mozilladatacollective.com/datasets/cmx92disi03y408mhubd20kcg.
- **LSFB-CONT** includes continuous conversations and gloss timing, but it is French Belgian Sign Language, not Libras, and access is by contacting the maintainer. It is not a source of Libras language-identity labels. Source: https://lsfb-team.github.io/lsfb-dataset/lsfb_cont/.

None of these public descriptions is evidence that the data already carries the construct-specific negative/mixed judgments needed by the readiness evaluator. New use would require license/access review and a human annotation plan for activity, language identity, task purpose, and gloss-free suitability as applicable.
