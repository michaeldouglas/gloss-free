# Feature 009 Closeout — Experimental Isolated-Sign Classifier

**Date**: 2026-12-06  
**Branch**: `feature/009-isolated-sign-classifier`  
**Status**: Experiment executed; model remains experimental and the global hybrid readiness goal remains active.

## Delivered

- Implemented the model package in `app/dataset/src/libras_translation/model/` with deterministic video feature extraction, signer-grouped OOF training/metrics, artifact loading and video/directory inference.
- Added Portuguese CLI group `libras modelo` with `treinar-isolados`, `prever-video` and `prever-pasta`.
- Added the writable `app/model/` container mount. The pinned local image was reused without building, pulling, downloading dependencies or network access; `data/raw` remained read-only.
- Trained and saved a final all-data LinearSVC artifact separately from OOF fold models. All metrics below come only from OOF predictions, never from this all-data model's training predictions.
- Extracted and cached versioned features for all 800 existing MINDS clips. No source data was copied or altered.

## Data and protocol

The acquired MINDS annotation file contains 800 unique videos, 20 isolated class labels, and 8 signers; each class×signer cell has 5 examples. All 800 referenced MP4s resolved. All 800 source video SHA-256 values were distinct. The dataset manifest points to the existing repository revision, which is stored with the model/report provenance. The workspace still contains 4,086 V-LIBRASIL and 800 MINDS videos (4,886 total).

The feature vector uses eight uniform grayscale full-frame samples, preserving aspect ratio by letterboxing, spatial gradient histograms, and adjacent-frame differences. A fixed `StandardScaler + LinearSVC(C=0.1, class_weight=balanced)` was evaluated with deterministic four-fold GroupKFold by `user_id` (six signers/600 examples train, two unseen signers/200 test in each fold). There was no hyperparameter tuning on OOF results.

## Actual empirical results

| Metric (out-of-fold) | Result |
|---|---:|
| Accuracy | 0.25125 |
| Balanced accuracy | 0.25125 |
| Macro-F1 | 0.25201 |
| Descriptive signer bootstrap interval for mean signer accuracy (95%) | 0.1725–0.3225 |

Uniform random choice among 20 labels has expected accuracy 0.05, shown only as a mathematical reference; no paired statistical comparison or significance claim was run. The interval resamples only eight signer-level accuracies and is descriptive, not confirmatory.

| Held-out signer | Clips | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| Sinalizador01 | 100 | 0.05 | 0.0048 |
| Sinalizador02 | 100 | 0.36 | 0.3226 |
| Sinalizador05 | 100 | 0.25 | 0.2378 |
| Sinalizador06 | 100 | 0.39 | 0.3272 |
| Sinalizador08 | 100 | 0.27 | 0.2582 |
| Sinalizador10 | 100 | 0.31 | 0.2312 |
| Sinalizador11 | 100 | 0.26 | 0.2085 |
| Sinalizador12 | 100 | 0.12 | 0.0466 |

The substantial per-signer spread is a material limitation. The model is a weak exploratory baseline and has not been scientifically validated for broad generalization.

## Executable verification

- Feature/model tests: 5 passed.
- CLI tests: 3 passed.
- Full application suite: 122 passed. Two existing pandas constant-input correlation warnings occurred in Stage 2 tests; those tests still passed.
- Actual single-video CLI inference ran on `01AcontecerSinalizador01-1.mp4` and returned `Acontecer` with an uncalibrated SVM margin. This final-model prediction is a functional check, not a held-out accuracy result.
- Actual folder CLI inference completed on 800/800 MP4s and wrote one JSONL result per file.
- Saved OOF CSV recomputation matched the report for accuracy, balanced accuracy and macro-F1 to 1e-12. All 800 videos had exactly one OOF prediction; each of eight signers was held out once; train/test signer sets were disjoint; all model files loaded successfully.
- Training code snapshot SHA-256 matches the `code_sha256` recorded at training time. The post-training directory inference optimization is outside the training snapshot and did not change OOF results or weights.
- Graphify `update .` completed with no lock/process intervention. A pre-refresh snapshot was preserved at `graphify-out/2026-12-06/pre-feature009-refresh-20261206T231500/`. The app code graph was extracted to staging and merged into canonical `graphify-out/graph.json` using `repo=app` and `../app/...` source paths; query finds `grouped_fold_indices()` and `predict_directory()`. Current canonical graph has 16,995 nodes and 60,743 links; new app nodes have no community assignment, and existing labels were retained. Graphify reported 52 extraction-field warnings on its harness refresh; no LLM labeling was run. The regenerated `graph.html` and `GRAPH_REPORT.md` reflect the harness update before the app subgraph merge (16,868 nodes), so those visual/report summaries lag the canonical graph JSON and should be regenerated with a label-preserving procedure in a future graph maintenance pass.
- `bun run check`, Spec Kit prepare and Spec Kit verify passed; Spec Kit confirms 16/16 feature tasks complete.
- Container image: `sha256:175a9ec96137af0d7c4fc4172b123c64d7fa409de6d528c457938a347e16546f`; Python 3.13.7, scikit-learn 1.9.1, NumPy 2.5.3, pandas 3.0.6, Pillow 12.3.0, FFmpeg 5.1.9.

## Artifact paths

- Model weights: `app/model/isolated-sign-minds-experimental-20261206T230544226750Z.joblib` (381,058 bytes)
- Model metadata: matching `.json` beside the weights
- OOF predictions: `app/data/processed/isolated-sign-experiment/oof-predictions-20261206T230544226750Z.csv`
- Fold membership: matching `folds-*.json`
- Full per-class, per-signer, confusion matrix and provenance report: `app/data/processed/isolated-sign-experiment/experiment-report-20261206T230544226750Z.json`
- Post-run audit: `app/data/processed/isolated-sign-experiment/post-run-audit-20261206T230544226750Z.json`
- Training code snapshot: `app/data/processed/isolated-sign-experiment/training-source-20261206T230544226750Z/`
- Folder inference: `app/data/processed/isolated-sign-experiment/directory-inference-20261206T231114Z.jsonl`

## Scientific boundary and remaining evidence

This model only predicts one of 20 isolated MINDS class labels. Its output is not a readiness score and must not be interpreted as sign-activity detection, Libras identification, gloss-free translation suitability, target-text validation, or dataset approval. Scores are uncalibrated SVM decision margins. The corpus has no non-sign/negative or mixed-content labels, no independent language-identity judgments, and no specialist judgments of gloss-free task suitability. The model cannot abstain from its closed class set and may confidently misclassify out-of-domain or non-sign video.

No metric threshold, weight for a readiness score, score implementation, or readiness decision was created. Those remain scientifically unvalidated/not implemented. Next work should locate complementary negative/mixed-content evidence, obtain any required access/license authorization before download, and design an independent reference protocol. Captar-Libras is a potential continuous Libras source, but its project page gates access, Hugging Face lists CC-BY-NC-ND-4.0 and 4.33 TB, and the public description does not establish curated negative/mixed suitability labels. No access request or download was made. A separate Mozilla Data Collective Libras Healthcare release lists US$31,500 and 40.30 GB; no purchase or download was made. LSFB-CONT is a different sign language. Details and links are in [research.md](../../../specs/009-isolated-sign-classifier/research.md).

## Scientific references

- Lim, K. M., Tan, A. W. C., & Tan, S. C. (2016). “Block-based histogram of optical flow for isolated sign language recognition.” *Journal of Visual Communication and Image Representation*, 40(B), 538–545. DOI: https://doi.org/10.1016/j.jvcir.2016.07.020. The paper motivates motion/spatial descriptors generally; it does not validate this simpler feature design.
- Artiaga, K., Kamila, S., Afli, H., Lynch, C., & Hasanuzzaman, M. (2025). “Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation.” *Findings of EMNLP 2025*, 18379–18391. DOI: https://doi.org/10.18653/v1/2025.findings-emnlp.997. It motivates signer-independent evaluation, but its results are not performance evidence for this classifier.
- MINDS-Libras dataset card, maintainer documentation: https://huggingface.co/datasets/ibmectech/minds-libras-raw. It documents the existing 800/20/8 isolated-sign corpus; it is not a peer-reviewed performance study.
