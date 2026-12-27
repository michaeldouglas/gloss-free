# Research: Signer and Source Generalization Audit

**Scope**: Targeted evidence map for the feature 011 signer-instability finding. This is not a systematic review. Literature supports evaluation design only; none of the reported metrics transfer to Libras or to this activity detector.

## Local evidence and limits

The feature 011 training run used six MINDS signer groups (100 examples each), one V-LIBRASIL articulator group (1,347 rows), and HMDB candidates grouped by source video. Its validation partition contains one MINDS group (`Sinalizador10`, 100 rows) and one V-LIBRASIL group (`Articulador3`, 1,353 inventory rows); test contains a different MINDS group (`Sinalizador11`, 100 rows) and V-LIBRASIL `Articulador2` (1,349 rows). The v2 metadata reports 35% validation conditional error on the held-out MINDS signer and 0 errors among 100 held-out MINDS test examples. These are comparisons against preliminary vocabulary labels, not human adjudications. V-LIBRASIL has only three signer/articulator groups in total, and one group is present in each partition; MINDS has eight total.

The previous random grouped test also reports 5/413 HMDB weak-negative candidates predicted as activity and 3/1,449 preliminary positives predicted inactive. Since HMDB is a distinct video source and action labels are not non-signing annotations, these do not estimate generalization to negative Libras-domain video. There are no researcher-reviewed or specialist-reference examples. The new evaluation therefore targets signer-group instability in preliminary-positive recall and reports weak-HMDB outcomes only where the already frozen validation/test partition contains those candidates.

## Protocol decision

- Run leave-one-positive-signer-group-out folds only over the feature 011 training partition. Keep the held-out signer group entirely out of fitting. HMDB training candidates can remain in each fold because these folds estimate recall transfer to an unseen positive signer; they do not estimate negative transfer in that signer's domain.
- Compare the unchanged feature 011 estimator (`C=10`, fixed 19-feature schema) to exactly one predeclared sample-weighted variant. For the candidate, define group-balanced weights within each reliability class: each row receives `class_row_count / (class_group_count × rows_in_its_group)`. Positive groups are source-namespaced signer IDs; HMDB weak-candidate groups are source-video groups. The baseline `class_weight="balanced"` remains unchanged; this sample weight equalizes total weight among groups within each class while retaining the existing class balancing. It is a methodological hypothesis, not an established improvement.
- Do not use validation/test data for fitting, cross-validation, weight construction, or hyperparameter selection. After both configurations are frozen, report validation once as a diagnostic and test once for the candidate; retain the feature 011 baseline test result as historical evidence. No candidate is selected as a winner or promoted to CLI default in this feature.
- Report every signer group, sample support, usable-feature coverage, positive recall, and any class-conditional metric only when that class is present. Provide macro-by-signer summaries only as descriptive values alongside the individual groups. Do not compute a population confidence interval from three V-LIBRASIL groups or infer significance from the small group count.
- Preserve the model's existing uncalibrated decision behavior and label reliability qualifiers. Do not establish a new threshold or call weak-label counts gold-reference FPR/FNR.

## External scientific evidence

1. Pal, A., Huber, S., Chaabani, C., Manzotti, A., & Koller, O. (2023). “On the Importance of Signer Overlap for Sign Language Detection.” arXiv preprint, not peer-reviewed. [arXiv:2303.10782](https://arxiv.org/abs/2303.10782). The study reports lower DGS and Signing in the Wild results under signer-independent partitions than under overlapping splits. It motivates group separation but is not evidence for this classifier's expected metric.
2. Artiaga, K., Kamila, S., Afli, H., Lynch, C., & Hasanuzzaman, M. (2025). “Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation.” Findings of EMNLP 2025. DOI: `10.18653/v1/2025.findings-emnlp.997`. [ACL Anthology](https://aclanthology.org/2025.findings-emnlp.997/). The authors compare signer-dependent and signer-independent evaluation and report large differences on PHOENIX14T for translation systems. This supports testing a signer-independent protocol; it does not validate a Libras activity detector.
3. Mukushev, M., Ubingazhibov, A., Kydyrbekova, A., Imashev, A., Kimmelman, V., & Sandygulova, A. (2022). “FluentSigners-50: a signer independent benchmark dataset for sign language processing.” PLOS ONE 17(9), e0273649. DOI: `10.1371/journal.pone.0273649`. [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0273649). The paper defines speaker-independent and signer/sentence-independent benchmark splits and discusses group-aware cross-validation where group counts permit it. Its 50 signers and task differ substantially from the current small Libras corpus.
4. Vaezi Joze, H. R., & Koller, O. (2019). “MS-ASL: A Large-Scale Data Set and Benchmark for Understanding American Sign Language.” BMVC 2019. [Microsoft Research](https://www.microsoft.com/en-us/research/publication/ms-asl-a-large-scale-data-set-and-benchmark-for-understanding-american-sign-language/) · [arXiv:1812.01053](https://arxiv.org/abs/1812.01053). The benchmark defines signer-independent train/test participants. This is protocol precedent, not direct detector evidence.
5. Fu, H., Zhang, L., Fu, B., Zhao, R., Su, J., Shi, X., & Chen, Y. (2024). “Signer Diversity-driven Data Augmentation for Signer-Independent Sign Language Translation.” Findings of NAACL 2024. DOI: `10.18653/v1/2024.findings-naacl.140`. [ACL Anthology](https://aclanthology.org/2024.findings-naacl.140/). This evaluates methods for signer-independent translation. It does not justify adding synthetic augmentation to the current detector, so augmentation remains out of scope.

## Interpretation

**Evidence**: local validation/test signer results differ; the partitions are signer-group disjoint; published sign-language studies show signer-independent evaluation can differ from signer-overlapping evaluation.

**Methodological hypothesis**: equalizing training weight by signer/source group may reduce sensitivity to group size. The experiment tests this hypothesis while preserving a frozen baseline.

**Unknown**: real false-positive rate on non-signing Libras-domain videos, specialist-valid activity, calibration, open-world performance, and population-level generalization. These remain unmeasured and cannot be solved by the existing weak HMDB labels alone.


## Resultados da execução experimental 012

**Execução**: `20261208T141152Z-source-generalization`. Foram usados apenas os CSVs de features/inventário congelados da feature 011; nenhum vídeo foi aberto, nenhum dado bruto foi escrito e nenhum split foi criado ou alterado. O detector baseline permaneceu byte-idêntico (`a1a639185d577bcac1850d2b12a8e8d6e23b65e1a983c68c51062788bd2ea45f`). A variante de grupo foi treinada apenas com a partição `train`, `C=10`, `class_weight="balanced"`, seed `20261206`, e peso por linha `class_row_count / (class_group_count × rows_in_group)` dentro de cada classe.

O LOPO no treino avaliou seis grupos MINDS de 100 exemplos e um grupo V-LIBRASIL de 1.347 exemplos. As linhas abaixo medem somente recall contra rótulos positivos preliminares; em cada fold os HMDB candidatos permaneceram no ajuste, portanto esses folds não estimam falso-positivo nem transferência de negativos ao domínio Libras.

| Grupo de sinalizador retido | n | Recall baseline | Recall variante balanceada |
|---|---:|---:|---:|
| MINDS Sinalizador01 | 100 | 0,96 | 1,00 |
| MINDS Sinalizador02 | 100 | 1,00 | 1,00 |
| MINDS Sinalizador05 | 100 | 0,78 | 0,94 |
| MINDS Sinalizador06 | 100 | 0,95 | 0,96 |
| MINDS Sinalizador08 | 100 | 1,00 | 1,00 |
| MINDS Sinalizador12 | 100 | 0,96 | 0,92 |
| V-LIBRASIL Articulador1 | 1.347 | 1,00 | 1,00 |

A média descritiva sem ponderar os sete grupos é 0,9500 para baseline e 0,9743 para a variante; não é uma estimativa populacional nem sustenta superioridade. Há heterogeneidade entre grupos, inclusive regressão em Sinalizador12.

Na validação congelada (1.911 features utilizáveis; 43 sem evidência suficiente), o balanced accuracy contra os rótulos declarados foi 0,9756 baseline e 0,9789 na variante. O recall do grupo MINDS Sinalizador10 passou de 0,65 para 0,83; V-LIBRASIL Articulador3 foi 0,9993 e 1,00. A taxa de rejeição dos candidatos HMDB foi 447/458 (0,9760) e 444/458 (0,9694), respectivamente. O ganho agregado não foi usado para escolher ou promover modelo.

No teste congelado avaliado depois de ambas as configurações fixadas (1.862 features utilizáveis; 54 sem evidência suficiente), balanced accuracy condicional foi 0,9929 baseline e 0,9920 na variante. O recall positivo foi 0,9979 e 0,9986; a rejeição dos candidatos HMDB foi 408/413 (0,9879) e 407/413 (0,9855). Ambos tiveram recall 1,00 nos 100 exemplos do grupo MINDS Sinalizador11; V-LIBRASIL Articulador2 teve recall 0,9978 e 0,9985. A diferença do agregado é pequena, oposta em algumas métricas e condicionada a rótulos de confiabilidade limitada. Nenhuma configuração é declarada vencedora.

O artefato `signing-activity-group-balanced-experimental-20261208T141152Z-source-generalization.joblib` tem SHA-256 `f3d053642467d2df62e88807b087ce9dc89d4f8d34c059aec10442e9dd02ada0`; está marcado `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`, não é o default da CLI e não substitui o baseline. Predições, relatório JSON, metadados, model card e manifest estão sob `app/data/processed/signing-activity/20261208T141152Z-source-generalization/` e `app/model/`. Metadados do candidato foram complementados depois da execução para incluir avisos de licença; pesos e predições não foram reescritos nessa atualização, e o manifest registra essa atualização.

**Limitação principal**: os negativos disponíveis vêm de HMDB, não de vídeos não sinalizados gravados nas mesmas fontes/sinalizadores Libras. A auditoria não mede especificidade para sinalizadores Libras retidos, atividade linguisticamente válida, identificação de Libras, calibração, generalização populacional nem readiness. O HMDB continua sendo candidato negativo fraco. Os folds de treino respondem a variabilidade de recall positivo por grupo apenas. Nenhum limiar foi calibrado e nenhum novo vídeo foi avaliado.

Post-run, source-label and output-path guards plus Windows UTF-8 console handling were added. They do not modify the fixed estimator, features, sample weights, predictions, or test outputs; the locked test was not rerun. The candidate metadata separately records the post-run implementation hash, and the run manifest records the metadata refresh.
