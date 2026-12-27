# Research: Hybrid Readiness Evidence Integration

**Scope**: Bounded design research over existing project contracts and primary papers. No new data inspection, annotation, model training, or metric calculation.

## Existing evidence and limits

- Feature 006 records technical video facts; successful probing is not readiness.
- Feature 007 records candidate blur/luminance observations; it leaves perceptual quality, framing, visibility, occlusion, continuity, and language/task conclusions unassessed.
- Feature 008 checks annotation structure but leaves expert review REQUIRED and does not authenticate claims or establish gold labels.
- Feature 011's activity model uses preliminary Libras positives and weak HMDB negative candidates; probabilities are uncalibrated and the model is not scientifically validated.
- Feature 012 evaluates signer-group behavior on limited groups and weak labels; this is not population generalization or human-reference error estimation.

These are repository implementation facts, not proof that the constructs are validly measured.

## Scientific considerations

Selective classification describes a risk-coverage trade-off for abstention; it does not justify an operating point without a defined target risk and suitable evaluation evidence (Geifman & El-Yaniv, 2017). Probability calibration is empirical agreement between confidence and correctness frequency (Guo et al., 2017); that neural-network study does not validate this logistic-regression model. Both require reliable labels and an evaluation design appropriate to the target construct.

Signer dependence can materially affect sign-language translation evaluation (Artiaga et al., 2025); preserve source/signer provenance and do not generalize feature 012 beyond the observed groups.

## Design decision

This increment composes evidence and triages uncertainty. It introduces no scalar readiness score, probability cutoff, weight, or threshold. Acceptance requires validated evidence for every task-required construct; because current artifacts are experimental and reference evidence is unavailable, the current model cannot result in ACEITO. Reference package structure alone remains an unverified claim.

## References

- Geifman, Y. & El-Yaniv, R. (2017). Selective Classification for Deep Neural Networks. NeurIPS 30. https://papers.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html
- Guo, C., Pleiss, G., Sun, Y. & Weinberger, K. Q. (2017). On Calibration of Modern Neural Networks. ICML, PMLR 70, 1321–1330. https://proceedings.mlr.press/v70/guo17a.html
- Artiaga, M. et al. (2025). Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation. Findings of EMNLP 2025. https://aclanthology.org/2025.findings-emnlp.997/
- Internal contracts: features 006, 007, 008, 011, and 012 under `specs/`.

## Integration behavior confirmed in feature 013

The runtime keeps detector predictions, technical/visual observations, task declarations, and matched human-reference claims in separate provenance fields. It serializes a status for all readiness constructs so missing language identity, target text, or task suitability cannot disappear inside an aggregate result. Candidate activity without a task profile is routed to human review; missing evidence without an activity candidate remains insufficient. Human-reference package structure and claimed judgments remain unverified until specialist review. These are contract decisions implemented in software, not empirical validation of the measurements or decision policy.

A bounded CLI smoke on the previously held-out MINDS fixture confirmed an experimental candidate is reported as `REVISÃO NECESSÁRIA`, with the limitation that activity does not identify Libras. This is an integration check on an existing held-out example, not a new performance estimate or independent validation. Runtime video inspection returned `ERROR` because FFprobe is unavailable in this environment; technical and optional visual evidence therefore remain unavailable for this run.
