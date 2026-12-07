# Data Model

- **Example**: `video_id` (unique source filename), `class` (one of the 20 observed isolated labels), `user_id` (signer group), and declared source hash/manifest reference where available. Raw media remains immutable.
- **Fold**: integer fold ID plus disjoint train/test signer ID lists. Group membership is the indivisible split unit.
- **OOF prediction**: `video_id`, true class, predicted class, fold, held-out signer, decision score vector and feature/extractor version. A row exists once per source video.
- **Feature vector**: fixed-size numeric representation produced from uniform temporal samples, grayscale full-frame letterbox, spatial gradients, and temporal differences. Cache is derived/recomputable and keyed by video digest plus extractor configuration.
- **Experiment report**: dataset and annotation fingerprints, file-resolution audit, model configuration, software versions, fold assignments, pooled/per-class/per-signer metrics, descriptive signer bootstrap intervals, run status, and scope limitations.
- **Final model artifact**: classifier fit on all 800 examples, class order, feature configuration and source/code hashes. It is not the model used to produce its own validation metrics.

States: input inventory `VALIDATED` only if all rows and files resolve; fold evaluation `COMPLETE` only if each video has one OOF prediction; otherwise `FAILED`. There is no readiness state or score.
