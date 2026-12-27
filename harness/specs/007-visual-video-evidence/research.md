# Research: Visual Video Evidence for Readiness

**Date**: 2026-12-06  
**Status**: Literature and tool documentation reviewed; no video analyzed.

## Decisions

### Frame-level candidate observations

- **Decision**: Use FFmpeg `blurdetect` as a candidate edge-spread blur observation and `signalstats` for per-frame luma minimum, 10th percentile, mean, 90th percentile and maximum. Preserve the raw observation and frame timestamp; do not convert these values into a readiness score or pass/fail gate.
- **Rationale**: FFmpeg documents `blurdetect` as based on Marziliano et al.'s no-reference perceptual blur metric and exposes its frame metadata as `lavfi.blur`. `signalstats` exposes per-frame luma statistics. These produce inspectable technical observations without a model download.
- **Alternatives considered**: BRISQUE/learned no-reference quality score; pose/hand/face detectors; frame-difference or freeze detection. Defer learned scoring because its model and subjective labels would need locally validated provenance and use domain. Defer pose-based coverage because the application has no validated detector or human reference for Libras. Defer interpreting frame differences as continuity because signing motion itself creates large changes.

### Sampling and output semantics

- **Decision**: Use a deterministic sample-rate setting and record it with every report. The initial CLI default is 1 frame per second as a bounded technical sampling policy, not a linguistically adequate sampling rate or a readiness threshold. Persist per-sampled-frame observations and timestamps.
- **Rationale**: The FFmpeg `fps` filter deterministically selects/drops/duplicates frames to produce a requested rate. Atwell et al. (2024) use BRISQUE-derived video features in an ASL Citizen isolated-sign study, but their population, task and trained system are specific to that experiment; no rate or metric transfers as a universal readiness rule.
- **Alternatives considered**: Analyze every decoded frame (unbounded work for long videos); select a few fixed timestamps (may miss frames and relies on arbitrary points); treat frames as independent samples (invalid for video-level inference).

## Scientific evidence and limits

1. **Marziliano, Dufaux, Winkler & Ebrahimi (2002), “A No-Reference Perceptual Blur Metric,” ICIP, 3, 57–60, DOI 10.1109/ICIP.2002.1038902.** The authors define blur from edge spread and report subjective validation on their test material. This supports a candidate blur observation, not a Libras-specific legibility threshold. [EPFL publication record](https://infoscience.epfl.ch/entities/publication/4693a9fb-ebf2-495f-89d4-2688cf4af9f7).
2. **Mittal, Moorthy & Bovik (2012), “No-Reference Image Quality Assessment in the Spatial Domain,” IEEE Transactions on Image Processing 21(12), 4695–4708, DOI 10.1109/TIP.2012.2214050.** BRISQUE uses natural-scene statistics and learned mapping to subjective image-quality scores; it is not a hand/face visibility detector and its model/labels are not used here. [IEEE record](https://ieeexplore.ieee.org/document/6272356).
3. **Sun, Ding & Chen (2021), “Blind video quality assessment based on multilevel video perception,” Signal Processing: Image Communication, article 116485, DOI 10.1016/j.image.2021.116485.** Their blind video quality model combines scene statistics, global motion and temporal correlation, and is evaluated on LIVE/CSIQ natural-video databases against subjective quality. This supports keeping perceptual VQA distinct from simple frame measurements; it does not validate those observations for Libras. [Publisher record](https://doi.org/10.1016/j.image.2021.116485).
4. **Atwell, Bragg & Alikhani (2024), “Studying and Mitigating Biases in Sign Language Understanding Models,” EMNLP, 268–283, DOI 10.18653/v1/2024.emnlp-main.17.** In an ASL Citizen isolated-sign recognition study, the authors examine BRISQUE and other video-level features in relation to model performance and experiment with resampling. The result is corpus/task/model-specific and is not evidence of Libras gloss-free translation readiness. [ACL Anthology](https://aclanthology.org/2024.emnlp-main.17/).
5. **Özdemir, Baytaş & Akarun (2023), “Multi-cue temporal modeling for skeleton-based sign language recognition,” Frontiers in Neuroscience 17:1148191, DOI 10.3389/fnins.2023.1148191.** Their isolated sign recognition work distinguishes manual and non-manual cues and models temporal information. It motivates keeping hand/face/body visibility and temporal preservation as separate questions; it does not validate the proposed low-level metrics or their thresholds. [Primary article](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1148191/full).

## Technical sources

- FFmpeg filter documentation describes `blurdetect`, its Canny parameters and the underlying Marziliano metric; `signalstats` exports per-frame YMIN/YLOW/YAVG/YHIGH/YMAX; `metadata=mode=print` writes per-frame metadata; `fps` sets a regular output rate. Tool availability and exact version remain runtime facts and must be recorded. [FFmpeg filters manual](https://ffmpeg.org/ffmpeg-filters.html).
- The app already invokes FFmpeg as an external video tool for metadata-validation toolchain checks. NumPy is already declared in `app/pyproject.toml`; no new Python dependency is required for this candidate extraction.
- No FFmpeg executable was found on the current host PATH during planning. Tests must use a fake runner; an actual local CLI run is conditional on a compatible FFmpeg installation.

## Evidence versus hypothesis

- **Published evidence**: the cited studies report methods/results in their stated natural-image/video or sign-language tasks.
- **Local deterministic observations planned here**: FFmpeg filter metadata about sampled frames, linked to one video and exact tool/method provenance.
- **Methodological hypotheses**: whether blur/luma observations predict perceptual legibility of hands/face/body, whether one frame per second is adequate for any purpose, and whether these properties predict training or translation performance. None is validated.
- **Not measured or inferred**: framing, body-region visibility, occlusion, sign activity, Libras identity, domain, target text quality, continuity of signing, gloss-free suitability, false-accept rate, model generalization, score or decision.

## Open validation questions

- Compare candidate blur observations with independent human judgments of sign-relevant region legibility before defining any threshold.
- Validate luminance observations against human judgments under varied capture conditions; global frame statistics may hide local visibility failures.
- Decide sampling protocol only after evaluating temporal coverage; the current 1 fps default is an engineering setting, not scientific evidence.
- Obtain specialist human references before training or evaluating a linguistic or region-visibility component.

## Existing application interface confirmed

- `libras video inspect` already requires one `--input`, accepts derived `--output`, and calls `inspect_video()`; errors are printed in Portuguese.
- `video_readiness.inspect_video()` hashes the explicit input before and after the technical probe, rejects output beneath `app/data/raw/`, writes a versioned JSON report atomically without overwrite, and currently injects `ffprobe` through a callable parameter.
- Current report schema is version `1.0`; technical metadata is grouped under `technical_fields`, statuses under `dimension_status`, and no score or global decision is part of the contract.
- `metadata_validation.py` already records FFmpeg as an external video toolchain executable and probes its version; no new Python package is needed.
- This design extends the single-video core behind an opt-in CLI flag. The technical-only invocation must remain backward compatible.