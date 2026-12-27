# Parte 2 — Mapa documental de evidências para métricas candidatas

**Feature:** `005-gloss-free-dataset-readiness`  
**Etapa:** 3, Parte 2 — Mapeamento evidência → métrica  
**Estado:** aprovado pelo usuário em 2026-12-06; checkpoint concluído  
**Data:** 2026-12-06  
**Tasks:** T007–T009  
**Escopo:** documentação de evidências já publicadas nas Etapas 1 e 2. Não abre arquivos de vídeo, manifests locais ou outputs ignorados; não recalcula EDA, métricas ou fingerprints; não cria splits, inferência, anotação, treinamento, score ou decisão de readiness.

## Método e limites

O mapa usa como fontes os fechamentos rastreados das Etapas 1 e 2, que referenciam os artefatos canônicos e suas tabelas. Os valores abaixo são reproduzidos somente quando já constam desses documentos. “Métrica candidata” é uma hipótese de operacionalização futura, não uma métrica validada nem um resultado deste trabalho. Denominadores, métodos, limiares e regras de decisão permanecem pendentes, salvo quando uma contagem descritiva histórica é explicitamente citada.

Os conjuntos permanecem separados. Nenhuma ausência, diferença de cobertura ou propriedade observada é interpretada como causa, atributo demográfico, qualidade linguística ou prontidão para treinamento. Para toda métrica candidata sem threshold validado aplica-se literalmente `THRESHOLD NOT YET VALIDATED`.

## Ledger de fontes canônicas

| ID | Fonte rastreada | Identificação/proveniência publicada | Limite de uso neste mapa |
|---|---|---|---|
| S1 | `app/data/processed/metadata-validation/stage1_global_closeout.json` | Fechamento global Stage 1; `stage_status = completed`, decisão `GO`. | O GO cobre o contrato de integridade da Etapa 1, não readiness para tarefa. Não foi reaberto nem revalidado nesta Parte 2. |
| S2 | `app/data/processed/metadata-validation/v-librasil-raw/manifests/v_librasil_validated.parquet` | Fingerprint SHA-256 `f0a2259e6094409a59f0f02a77eee478a91967fcc928a6055a5e1e1a33bc9177`; 4.086 linhas conforme registros canônicos. | Hash/contagem transcritos do contrato/spec e dos fechamentos; arquivo local não foi lido. |
| S3 | `app/data/processed/metadata-validation/minds-libras-raw/manifests/minds_libras_validated.parquet` | Fingerprint SHA-256 `913c4c185ef4fae21bfded0a78c4c8360a31f2cba51284df45f97aec13596e0a`; 800 linhas conforme registros canônicos. | Hash/contagem transcritos do contrato/spec e dos fechamentos; arquivo local não foi lido. |
| S4 | `artifacts/reports/executions/v-librasil-stage1_20261028T234556Z.md` | Closeout Stage 1 individual V-LIBRASIL; run `20261028T234556Z-12866758`. | Referência histórica; o fechamento global posterior é a fonte de estado global. |
| S5 | `artifacts/reports/executions/minds-libras-raw_20261025_193252.md` | Closeout Stage 1 individual MINDS-Libras. | Limites de integridade conforme escopo Stage 1. |
| S6 | `app/data/processed/eda/provenance/CURRENT.json` e `app/data/processed/eda/archive/20261107T190651Z-bacdbe5/provenance/execution.json` | Run EDA canônico `20261107T190651Z-bacdbe5`; entradas referem S2 e S3. | Proveniência consultada indiretamente via closeout rastreado; arquivos locais ignorados não foram lidos nesta tarefa. |
| S7 | `artifacts/reports/executions/stage2-eda-documentation-closeout-2026-11-17.md` | Stage 2 completed, decisão `COMPLETE WITH NOTES`, revisão humana aprovada em 2026-11-17. | Fonte versionada da síntese e do mapa de evidências Stage 2; sem recálculo. |

## Matriz de evidência por dimensão

| Dimensão | Métricas/campos candidatos e unidade futura | Evidência disponível e fonte | Lacuna / limite interpretativo | Critério candidato e validação |
|---|---|---|---|---|
| Integridade e proveniência | Itens conciliados, campos completos, ausências/extras/duplicatas, legibilidade e fingerprints; unidade: item/manifest e versão. | Stage 1 reporta fechamento global `GO`, 4.086 itens V-LIBRASIL e 800 MINDS-Libras, sem ausências/extras/duplicatas ou ilegíveis na reconciliação reportada (S1–S5). Fingerprints: S2/S3. | Não prova correção de rótulo, validade linguística, qualidade visual ou suitability. Verificação desta Parte 2 é referência documental, não recomputação de hash. | Comparar proveniência e escopo com requisito versionado. Threshold de readiness: `THRESHOLD NOT YET VALIDATED`. Divergência futura exige bloquear afirmação dependente e reconciliar fonte. |
| Qualidade técnica e perceptual | Técnica: resolução, proporção, codec, FPS, quadros, duração, decodificação. Perceptual: nitidez/desfoque, iluminação, enquadramento, oclusão, visibilidade de mãos/rosto/corpo, continuidade visual e artefatos de compressão; unidade: vídeo/trecho/quadros conforme protocolo futuro. | Stage 2 publica distribuições técnicas separadas por dataset: tabelas `technical_distribution_statistics.csv`, `technical_frequency_tables.csv` e figuras técnicas citadas no S7. H.264 consta para ambos; os perfis de resolução e FPS diferem. | Metadados não medem nitidez, iluminação, enquadramento, oclusão, visibilidade ou continuidade; nenhuma inspeção audiovisual ocorreu. Qualidade perceptual e linguística não podem ser inferidas das distribuições técnicas. | Relacionar requisitos explicitamente versionados a medições reproduzíveis; validar protocolo perceptual. Não fixar corte sem experimento: `THRESHOLD NOT YET VALIDATED`. |
| Adequação temporal | FPS, quadros/duração, cobertura do intervalo, retenção sob sampling candidato; preservação observável de mãos, transições e sinais não-manuais; unidade: vídeo/intervalo e protocolo de sampling. | Stage 2 publica `actual_frame_count`, `actual_duration`, `actual_fps`, estatísticas, percentis e candidatos extremos (S7; tabelas `temporal_distribution_statistics.csv`, `temporal_percentiles.csv`, `temporal_extreme_candidates.csv`). | Os resumos não mostram se sampling preserva formas de mão, movimentos rápidos, transições ou marcadores não-manuais; flags exploratórias não são erros. | Definir fenômenos e método, comparar quadro/trecho amostrado com referência temporal; validação audiovisual/linguística necessária. `THRESHOLD NOT YET VALIDATED`. |
| Cobertura | Frequência de classe, número de sinalizadores, cobertura `class × user_id`, combinações ausentes e denominadores declarados. | V-LIBRASIL: 1.364 classes observadas vs. 1.366 no card; seis combinações ausentes, três registradas em `error.csv` e três sem causa documentada (S7). MINDS-Libras: cobertura publicada `20 × 8 × 5 = 800`, 160 combinações classe × sinalizador (S7). | Universo observado e card são bases distintas; ausências não autorizam inferir causa. Cobertura não mede representatividade populacional, qualidade de rótulo nem suficiência para tradução. | Relatar população e denominador por corpus/tarefa, sem juntar corpora ou criar percentuais mínimos arbitrários. `THRESHOLD NOT YET VALIDATED`. |
| Diversidade observável | Frequências/cruzamentos de sinalizadores, classes e atributos técnicos documentados; unidade e estrato têm que ser explicitados por corpus. | V-LIBRASIL: 3 `user_id`; MINDS-Libras: 8; dados de participação e cobertura estão em `signer_counts.csv`, `signer_coverage.csv` e tabelas relacionadas citadas no S7. Distribuições técnicas em S7. | Identificadores de corpus diferentes não são equiparados a pessoas iguais. Não há base para inferir demografia, proficiência, dialeto, ambiente ou causa de captura. | Descrever somente atributos registrados e sua missingness; relacionar ao estimando de generalização após revisão. Nenhuma diversidade mínima aprovada: `THRESHOLD NOT YET VALIDATED`. |
| Sign Language Content Validity | Referência humana independente/adjudicada; atividade, identidade Libras/outra língua/gesto, domínio e intervalos; avaliador futuro: FP/FN, calibração, abstenção, falsa aceitação, segmentação e vídeos não vistos. | Nenhuma anotação de atividade/identidade/intervalo ou target alinhado é relatada como evidência Stage 1/2 (S4–S7). Há metadados de classe/sinalizador, que não são referência linguística. | Detecção de atividade ≠ identificação de Libras ≠ adequação para tradução gloss-free. Predição futura não é referência gold. A inferência para cada vídeo novo não exige avaliação manual por princípio, mas a automação depende de validação científica e deve abster-se/revisar incerteza além dos limites comprovados. | Requer protocolo e referência humana para treinamento e avaliação científica do avaliador. Métricas/limiares ainda não validados: `THRESHOLD NOT YET VALIDATED`. Nenhum julgamento de conteúdo foi feito. |
| Leakage readiness | Identidades repetidas, duplicatas exatas/aproximadas, dependência por sinalizador, origem, classe e sobreposição de alvo/sentença; estimando de generalização explicitado. | Stage 1 reporta unicidade/reconciliação de identificadores dentro do contrato; Stage 2 documenta classe × sinalizador e distribuição por corpus (S4–S7). Parte 5 define estimando primário do avaliador em sinalizadores não vistos e cenário intra-sinalizador secundário. | Não houve auditoria de duplicatas visuais/quase duplicatas, sobreposição de sentença, origem compartilhada ou dependência para modelagem. IDs locais não garantem independência; nenhum split criado. Prontidão empírica `INSUFFICIENT EVIDENCE`. | Auditar relações conforme `part-5-leakage-readiness.md` antes de avaliar; validar método de deduplicação. Threshold de similaridade: `THRESHOLD NOT YET VALIDATED`. |
| Adequação à tarefa | Tipo de unidade, supervisão e proporção de itens compatíveis com finalidade; associação vídeo contínuo ↔ target quando requerida. | Stage 1/2 descrevem vídeos, classes e sinalizadores; closeouts não estabelecem que as classes de clipe sejam sequência contínua de tradução (S4–S7). | Metadados e rótulos conhecidos não demonstram supervisão contínua; nenhuma decisão de tarefa/dataset emitida nesta Parte 2. | Exigir alinhamento entre unidade, label/target e tarefa. Para tradução, classe de sinal isolado não é sentença-alvo. `THRESHOLD NOT YET VALIDATED`. |
| Qualidade do alvo textual | Presença, língua, proveniência, completude, normalização, duplicação, alinhamento e julgamento linguístico de targets; unidade: par vídeo–texto. | Os manifests conhecidos não apresentam campo de sentença-alvo em português, conforme spec/closeouts referenciados (S1–S7). | Ausência do campo em manifest não prova ausência em toda fonte de anotação ainda não inventariada; não foi realizado inventário. Se comprovadamente ausente em tarefa que exige tradução supervisionada: requisito não atendido; desconhecido: `INSUFFICIENT EVIDENCE`; `NOT APPLICABLE` somente para tarefa sem requisito textual. | Não aprovar tradução supervisionada por ausência de target. Inventariar todas as fontes do escopo primeiro. `THRESHOLD NOT YET VALIDATED`. |
| Compatibilidade com modelo | Requisitos versionados de modalidade, formato, resolução, duração, sampling, contexto e saída por perfil de arquitetura. | Stage 1/2 fornecem metadados de vídeo técnicos (S1–S7); não há perfil de modelo versionado avaliado nos closeouts. | Compatibilidade de formato não implica capacidade linguística, desempenho, qualidade ou licença; nenhuma consulta/inferência de modelo nesta Parte 2. | Confrontar documentação autoritativa de perfil futuro e dados do corpus; qualquer compatibilidade é por requisito e versão. `THRESHOLD NOT YET VALIDATED`. |

## Especificidade por dataset e finalidade

- **V-LIBRASIL**: fonte de contagem/fingerprint S2; descrições Stage 2 têm denominadores próprios. A discrepância entre 1.364 classes observadas e 1.366 declaradas e as seis lacunas mantêm suas classificações históricas, sem atribuição causal. `user_id` é local a este corpus.
- **MINDS-Libras**: fonte de contagem/fingerprint S3; cobertura publicada `20 × 8 × 5 = 800`. `user_id` é local a este corpus e não deve ser equiparado ao V-LIBRASIL.
- **Representação visual/reconhecimento isolado**: evidência publicada descreve metadados e organização de rótulos, não desempenho, qualidade perceptual ou validade semântica.
- **Reconhecimento contínuo/tradução gloss-free**: evidência Stage 1/2 mapeada aqui não demonstra vídeo contínuo com sentença em português alinhada. Isso é lacuna, não conclusão de ausência universal.
- **Fine-tuning multimodal**: sem perfil versionado ou evidência de validação de capacidade; permanece fora do escopo avaliado.

## Estado das medidas e decisões

| Classe | Estado nesta entrega |
|---|---|
| Métricas descritivas Stage 1/2 | Evidência publicada e herdada, sob o escopo e limites dos closeouts; não recalculada. |
| Métricas candidatas de qualidade perceptual, conteúdo e avaliador | Hipóteses metodológicas; protocolo/validade pendentes. |
| Thresholds de Dataset Readiness | `THRESHOLD NOT YET VALIDATED`; nenhum valor novo criado ou herdado como threshold. |
| Pesos e score | `Dataset Readiness Score = NOT IMPLEMENTED / NOT VALIDATED`; sem pesos ou cálculo. |
| Decisões por dataset/tarefa | Não avaliadas nesta Parte 2; dependem das Partes 4–7 e dos critérios internos/evidência pertinentes. |

## Resultado das tarefas e gate

- **T007** concluída documentalmente: ledger de S1–S7 com run ID e fingerprints canônicos.
- **T008** concluída documentalmente: mapeamento de integridade, proveniência, qualidade técnica/perceptual e adequação temporal com métricas candidatas e lacunas.
- **T009** concluída documentalmente: cobertura, diversidade observável e missingness separadas por dataset, sem inferência demográfica ou causal.
- **Gate da Parte 2**: aprovado pelo usuário em 2026-12-06. O checkpoint de qualidade e consistência documental passou; a aprovação não é validação científica e não autorizou cálculos específicos nem altera o estado dos dados.

## Referências de proveniência

- `artifacts/reports/executions/v-librasil-stage1_20261028T234556Z.md`
- `artifacts/reports/executions/minds-libras-raw_20261025_193252.md`
- `artifacts/reports/executions/stage2-eda-documentation-closeout-2026-11-17.md`
- `spec.md` e `contracts/readiness-contract.md` para fingerprints e semântica herdada.

