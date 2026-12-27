# Readiness Contract — Gloss-Free Dataset Readiness Assessment

## Rastreabilidade dos critérios de aceitação

A especificação é a fonte normativa dos ACs; esta matriz liga cada critério às partes do plano, às tarefas que o formalizam ou verificam futuramente e às cláusulas deste contrato. Os ACs não significam que as tarefas pendentes já foram executadas.

| AC | Plano | Tarefas | Contrato |
|---|---|---|---|
| AC-001 | Partes 1, 7 e 8 | T006, T023, T027 | Unidade de decisão; Relatório futuro |
| AC-002 | Partes 1, 2 e 7 | T005, T008, T023 | Proveniência da evidência; Dimensões e limites obrigatórios; Gating e thresholds |
| AC-003 | Partes 1 e 4 | T006, T013 | Decisão por tarefa e target |
| AC-004 | Partes 2 e 4 | T008, T014–T016 | Estados de evidência; Decisão por tarefa e target |
| AC-005 | Parte 4 | T013–T016 | Decisão por tarefa e target |
| AC-006 | Parte 2 | T007–T008 | Entradas canônicas; Proveniência da evidência |
| AC-007 | Partes 2 e 7 | T008, T024–T025 | Gating e thresholds; Score |
| AC-008 | Parte 5 | T017–T019 | Dimensões e limites obrigatórios; Determinismo, publicação e preservação |
| AC-009 | Parte 6 | T020–T022 | Decisão por tarefa e target |
| AC-010 | Partes 7 e 8 | T025, T029–T030 | Score; Relatório futuro |
| AC-011 | Partes 2, 3 e 8 | T007–T012, T027–T029 | Determinismo, publicação e preservação |
| AC-012 | Todas as partes | T005–T006, T012, T016–T017, T019, T022, T026, T030, T038 | Status; checkpoints internos definidos em cada parte do plano; dependências especializadas explícitas |
| AC-013 | Partes 3 e 4; complemento transversal | T031–T036 | Campos de validade de conteúdo; Dimensões e limites obrigatórios; Validação experimental necessária; Decisão por tarefa e target |
| AC-014 | Parte 3; complemento transversal | T031–T034, T036 | Campos de validade de conteúdo; Validação experimental necessária |
| AC-015 | Partes 3 e 6; complemento transversal | T020–T022, T031, T033, T037 | Campos de validade de conteúdo; Decisão por tarefa e target; Validação experimental necessária |
| AC-016 | Partes 5 e 8; complemento transversal | T029, T033–T035, T037–T038 | Validação experimental necessária |

T005–T006 foram concluídas após revisão humana condicionada de 2026-12-06 e incorporação das correções em `research.md`, `spec.md` e neste contrato. T007–T009 foram executadas como mapeamento documental de evidências canônicas na [matriz da Parte 2](../evidence-map.md). A aprovação da Parte 2 foi registrada em 2026-12-06. T017–T019 definiram o protocolo futuro de leakage e mapearam lacunas documentais na [Parte 5](../part-5-leakage-readiness.md); não executaram auditoria empírica nem criaram splits. T020–T022 definiram um perfil multimodal opcional e registraram compatibilidades documentais e lacunas na [Parte 6](../part-6-model-profile.md), sem download ou inferência. T023–T026 formalizaram estados contextuais e precedência lógica na [Parte 7](../part-7-decision-framework.md); thresholds continuam não validados e nenhum score/decisão global foi produzido. T027–T029 consolidaram um assessment documental, evidence map com provenance e protocolo experimental futuro, sem dados novos ou experimento. T031–T038 definiram e revisaram o protocolo de validade de conteúdo na [matriz de referência](../content-validity-protocol.md); referência humana especializada não está disponível e os estados linguísticos permanecem `INSUFFICIENT EVIDENCE`. Isso não declara validação científica nem decisão global de readiness.

## Status

Contrato metodológico `Draft`. A Parte 1 foi aprovada condicionalmente e corrigida; a Parte 2 foi aprovada em 2026-12-06. O objetivo global agora usa checkpoints internos, sem aprovações humanas rotineiras por parte. Referência/anotação humana especializada permanece dependência científica quando a evidência de conteúdo exigir. Este contrato não implementa o score; a feature permanece `Draft`.

## Unidade de decisão

Uma avaliação só é identificável pelo contexto completo:

```text
dataset_id + dataset_version/fingerprint + task_id +
model_or_architecture_profile + training_protocol_id
```

Se tarefa, perfil aplicável ou protocolo de treinamento não estiver especificado, a decisão geral deve ser `INSUFFICIENT EVIDENCE`. Avaliações de datasets distintos e tarefas distintas são registros separados; não mesclar populações.

## Entradas canônicas

### Stage 1 — integridade e proveniência

- Fechamento global: `app/data/processed/metadata-validation/stage1_global_closeout.json`, que registra `stage_status = completed` e `global_stage1_decision = GO`.
- V-LIBRASIL: `app/data/processed/metadata-validation/v-librasil-raw/manifests/v_librasil_validated.parquet`, SHA-256 `f0a2259e6094409a59f0f02a77eee478a91967fcc928a6055a5e1e1a33bc9177`, 4.086 linhas.
- MINDS-Libras: `app/data/processed/metadata-validation/minds-libras-raw/manifests/minds_libras_validated.parquet`, SHA-256 `913c4c185ef4fae21bfded0a78c4c8360a31f2cba51284df45f97aec13596e0a`, 800 linhas.
- Fechamentos rastreados: `artifacts/reports/executions/v-librasil-stage1_20261028T234556Z.md` e `artifacts/reports/executions/minds-libras-raw_20261025_193252.md`.

### Stage 2 — descrição analítica

- Run canônico: `20261107T190651Z-bacdbe5`, selecionado em `app/data/processed/eda/provenance/CURRENT.json`.
- Execução e fingerprints: `app/data/processed/eda/archive/20261107T190651Z-bacdbe5/provenance/execution.json`.
- Closeout rastreado, decisão e revisão: `artifacts/reports/executions/stage2-eda-documentation-closeout-2026-11-17.md` (`stage2_status = completed`, `stage2_decision = COMPLETE WITH NOTES`, `human_review_status = approved`).
- Tabelas e relatórios referenciados no closeout são evidência descritiva. IQR, MAD, percentis, tolerância FPS e regras de cobertura herdadas não se tornam automaticamente thresholds de readiness.

O uso de artefatos locais ignorados exige que cada afirmação essencial também tenha referência rastreada com run ID, caminho relativo e hash. Se a versão/fingerprint não corresponder à fonte declarada, bloquear a interpretação dependente dessa fonte e registrar a divergência. Não criar novo run analítico como atalho documental.

## Evidências permitidas

- Artefatos Stage 1/2 identificados acima, com seus fingerprints e limites publicados.
- Inventários futuros de anotações, targets e vídeos, somente quando escopo, origem, versão e método forem registrados.
- Documentação autoritativa e versionada do modelo escolhido para o perfil de compatibilidade.
- Novas métricas somente mediante tarefa futura, método reproduzível e validação do denominador; usar checkpoint interno e envolver especialista quando a interpretação exigir anotação linguística.

Ausência de campo no manifest não prova ausência universal em todo material associado. Se o inventário não cobrir as fontes candidatas, registrar `INSUFFICIENT EVIDENCE`, não `NOT APPLICABLE`.

## Protocolo de generalização e leakage

O protocolo deve declarar o estimando antes de avaliar desempenho ou gerar partições. Para validação científica do avaliador desta feature, o estimando primário é desempenho em vídeos não vistos de sinalizadores não vistos, agrupando pelo identificador de sinalizador validado dentro de cada corpus. Vídeos novos de sinalizadores conhecidos podem ser reportados como cenário secundário separado. Frames, janelas e derivados permanecem agrupados ao vídeo de origem; não são unidades independentes.

Esse protocolo do avaliador não define o protocolo de um futuro tradutor. Para tradução, devem ser considerados sinalizadores não vistos e, se existirem alvos textuais recorrentes, sobreposição de sentenças entre partições. IDs não são comparáveis entre corpora sem evidência de identidade compartilhada. A auditoria deve verificar duplicatas exatas/aproximadas, relações de sessão/captura/origem, versões e alvos repetidos, com método, parâmetros e validação documentados. Limiares de similaridade e critérios de equivalência permanecem `THRESHOLD NOT YET VALIDATED` até validação no domínio.

A presença de `user_id` nos metadados não prova que seja completo ou estável como identidade; unicidade de IDs ou integridade de arquivo também não prova independência visual/semântica. Se os vínculos necessários não forem observáveis, a alegação correspondente fica `INSUFFICIENT EVIDENCE`. O protocolo não cria splits automaticamente e não transforma a definição de grupo em validação empírica de leakage.

## Registros de evidência

Cada observação futura deve ter, no mínimo:

| Campo | Semântica |
|---|---|
| `evidence_id` | Identificador estável da observação. |
| `dataset_id`, `dataset_fingerprint` | Dataset e versão exatos avaliados. |
| `task_id`, `model_profile_id`, `training_protocol_id` | Contexto da interpretação. |
| `dimension`, `metric_id` | Dimensão e métrica definida no método aprovado. |
| `value`, `unit`, `denominator` | Resultado, unidade e população aplicável, preservando missingness. |
| `source_artifact`, `source_run_id`, `source_sha256` | Proveniência do dado ou documento-fonte. |
| `method_version`, `parameters` | Método e parâmetros efetivamente usados. |
| `evidence_kind` | `OBSERVED`, `DERIVED`, `INTERPRETATION` ou `DECISION`. |
| `interpretation_limit` | O que a evidência não demonstra. |
| `threshold_status` | Threshold validado, `THRESHOLD NOT YET VALIDATED` ou `NOT APPLICABLE`, com referência justificativa. |

Evidência observada, transformação derivada, interpretação e decisão não podem ser armazenadas como se fossem o mesmo fato.

### Registro específico de validade do conteúdo

Para `Sign Language Content Validity`, a evidência futura deve poder ser associada ao vídeo e, quando necessário, a intervalos com `start_time_s` e `end_time_s`. Anotações humanas independentes/adjudicadas são referência científica para o treinamento e a avaliação do futuro avaliador. Predições automáticas são saídas para vídeos novos, não labels gold. Evidência determinística (como integridade, metadados e associação textual registrada) deve ser separada da predição e da interpretação. Uma decisão automatizada só opera no suporte demonstrado experimentalmente; casos incertos podem resultar em abstenção e revisão humana. A necessidade de referência humana para validação científica não exige avaliação manual de cada vídeo novo. O registro deve distinguir:

| Campo | Valores ou semântica mínima |
|---|---|
| `sign_activity` | `PRESENT`, `ABSENT`, `MIXED` ou `UNKNOWN`; indica atividade, não idioma. |
| `language_identity` | `LIBRAS`, `OTHER_SIGN_LANGUAGE`, `GESTURE_OR_MIME` ou `UNKNOWN`; não inferir identidade quando a anotação não sustenta a distinção. |
| `domain_status` | `IN_DOMAIN`, `OUT_OF_DOMAIN`, `MIXED` ou `UNKNOWN`; inclui trechos como animais, paisagens e pessoas sem sinalizar quando forem irrelevantes ao contexto. |
| `content_interval` | Intervalo temporal, com timestamps e vínculo ao vídeo original. |
| `example_role` | `POSITIVE`, `NEGATIVE` ou `MIXED`, sem propor proporção ou threshold não validado. |
| `annotation_provenance` | Anotador/revisor, versão do protocolo, adjudicação e fonte; sugestão de modelo deve ser marcada como não verificada. |
| `uncertainty_status` | `CONFIDENT`, `REVIEW` ou `INSUFFICIENT EVIDENCE`, conforme o protocolo aprovado. |

O protocolo detalhado de anotação/validação está em [content-validity-protocol.md](../content-validity-protocol.md). `sign_activity = PRESENT` não autoriza `language_identity = LIBRAS`. `language_identity = LIBRAS` não autoriza uma decisão de tradução gloss-free. Uma descrição gerada por Qwen3-VL, outro modelo multimodal ou sistema híbrido pode apoiar a triagem, mas não substitui anotação ou verificação humana.

Métricas candidatas de avaliação futura do avaliador automático incluem falsos positivos e falsos negativos; calibração da confiança; taxa de abstenção; taxa de aceitação indevida de vídeos inadequados; desempenho em vídeos não vistos; e qualidade da segmentação temporal. Definições, denominadores, protocolos e thresholds ainda não estão validados.

## Dimensões e limites obrigatórios

| Dimensão | Evidência candidata | Limite obrigatório |
|---|---|---|
| Integridade e proveniência | Validação de arquivo/metadata, reconciliação, duplicatas, missingness, fingerprints | Stage 1 `GO` cobre seu contrato de integridade, não aptidão de treinamento. |
| Qualidade técnica | Técnica: resolução, aspecto, codec, FPS, frames, duração, legibilidade e decodificação. Perceptual: nitidez/desfoque, iluminação, enquadramento, oclusão, visibilidade de mãos/rosto/corpo, continuidade visual, estabilidade e artefatos perceptíveis de compressão. Qualidade linguística fica separada nas dimensões de conteúdo/tarefa. | Heterogeneidade técnica não equivale automaticamente a baixa qualidade; metadados não medem percepção. Métricas perceptuais são candidatas sem protocolo ou threshold validado. |
| Adequação temporal | FPS/frames/duração e sampling previsto, com análise de mãos, transições e sinais não-manuais quando houver evidência | Metadados sozinhos não demonstram preservação perceptual. |
| Cobertura | Classes, `user_id`, `class × user_id`, repetições e combinações ausentes | Cobertura não prova balanceamento desejável ou diversidade suficiente. |
| Diversidade | Variação de execução/visual/técnica e domínios de captura documentados | Sem dados explícitos, não inferir demografia, equipamento, ambiente ou causalidade. |
| Sign Language Content Validity | Anotação humana de atividade de sinalização, identidade linguística, conteúdo dentro/fora de domínio, intervalos relevantes/irrelevantes e exemplos positivos, negativos e mistos | Atividade de sinalização não equivale a Libras; Libras presente não equivale a adequação para tradução gloss-free; descrição de modelo não verificada não é evidência suficiente. |
| Leakage readiness | Relações por vídeo, sinalizador, classe, origem/captura, duplicata e versão | Definir o estimando de generalização antes dos splits; este contrato não os cria. |
| Adequação à tarefa | Natureza isolada/contínua, unidade supervisora e compatibilidade target–task | Classe de sinal isolado não é sentença de tradução. |
| Qualidade do alvo textual | Presença, língua, normalização, duplicação, tamanho, alinhamento e qualidade linguística | Aplicar somente quando o inventário confirmar alvos textuais relevantes. |
| Compatibilidade com modelo | Perfil/versão, entrada de vídeo, resolução, duração, frames, sampling, contexto e saída | Compatibilidade técnica não é evidência de desempenho. |

## Semântica dos estados

Estados por dimensão:

- `PASS`: requisito contextual atendido por evidência suficiente e critério validado.
- `PASS WITH NOTES`: requisito atendido com limitações explicitadas e aceitáveis no protocolo.
- `FAIL`: requisito definido não foi atendido, com evidência suficiente.
- `NOT APPLICABLE`: dimensão logicamente não se aplica à finalidade; registrar por quê.
- `INSUFFICIENT EVIDENCE`: fonte, protocolo ou threshold necessário está ausente/não validado.

Decisões contextuais:

- `GO`: requisitos críticos definidos para o contexto foram atendidos.
- `GO WITH NOTES`: uso pode prosseguir sob notas/mitigações documentadas.
- `NO-GO`: incompatibilidade crítica com finalidade ou protocolo explicitados.
- `NOT APPLICABLE`: o pedido de decisão não se aplica ao contexto registrado.
- `INSUFFICIENT EVIDENCE`: não há base validada para escolher uma das decisões de uso.

`NOT APPLICABLE` não significa sucesso. `INSUFFICIENT EVIDENCE` não significa falha do dataset. Para qualidade do alvo textual: alvo comprovadamente ausente em tarefa que exige tradução supervisionada implica requisito não atendido (`FAIL`/`TASK MISMATCH` contextual); existência desconhecida ou inventário incompleto é `INSUFFICIENT EVIDENCE`; `NOT APPLICABLE` somente quando a tarefa comprovadamente não exige alvo textual. A ausência de traduções não aprova corpus para treinamento supervisionado de tradução. Nenhuma regra transforma automaticamente um status de dimensão em decisão global sem tabela de gates aprovada e documentada.

## Gating e thresholds

Gates candidatos:

- `CRITICAL FAIL`: integridade necessária para a tarefa não estabelecida, por exemplo arquivo requerido ilegível.
- `TASK MISMATCH`: tipo de dado/target não corresponde à tarefa, por exemplo tentar usar corpus de sinais isolados como corpus único de tradução contínua sem sentenças portuguesas alinhadas.
- `LEAKAGE RISK`: contaminação entre futuros conjuntos incompatível com um protocolo que exige generalização para novos sinalizadores/origens.
- `CONTENT VALIDITY UNCERTAIN`: não há anotação humana ou evidência verificável suficiente para distinguir atividade, Libras, conteúdo fora de domínio e intervalos relevantes no contexto exigido; o estado candidato é `INSUFFICIENT EVIDENCE`, não um threshold universal.

Esses são exemplos para validação humana; não são regras universais nem estão implementados. Qualquer threshold numérico deve registrar justificativa, domínio de validade, fonte, versão e status. Se não validado, usar literalmente `THRESHOLD NOT YET VALIDATED`. Não reutilizar tolerância FPS de Stage 1, limiares operacionais de confiança, cercas IQR ou percentis como thresholds de readiness.

## Score

`Dataset Readiness Score 0–100 = NOT IMPLEMENTED / NOT VALIDATED`.

Não definir nem calcular pesos ou agregação nesta fase. Antes do score, validar dimensões, métricas, thresholds e pesos e testar relação com resultados reais de treinamento/generalização e métricas apropriadas, incluindo BLEU/ROUGE apenas quando válidas para a tarefa. Sem validação, o score não deve aparecer como número estimado nem como falsa precisão.

## Validação experimental necessária

Antes de transformar esta dimensão em gate operacional, a validação futura deve:

1. produzir anotações humanas independentes ou adjudicadas para atividade de sinalização, identidade de Libras, conteúdo fora de domínio e intervalos temporais;
2. avaliar falsos positivos e falsos negativos por tipo de conteúdo e por estado de incerteza, sem fixar thresholds antes de validar o protocolo;
3. separar sinalizadores entre treino e teste quando o estimando exigir generalização para sinalizadores novos, sem executar essa separação nesta formalização;
4. analisar generalização para vídeos não vistos, incluindo vídeos com trechos positivos, negativos e mistos;
5. comparar qualquer apoio de modelo multimodal ou sistema híbrido com a referência humana, sem presumir que Qwen3-VL seja suficiente ou que o sistema já esteja validado.

Sem essas evidências, a dimensão deve permanecer `INSUFFICIENT EVIDENCE` ou `REVIEW`, conforme o protocolo humano aprovado.

## Decisão por tarefa e target

- Relatar separadamente representação visual, reconhecimento isolado, reconhecimento contínuo, tradução gloss-free e fine-tuning multimodal.
- Para tradução gloss-free direta, exigir evidência de vídeo contínuo em Libras ligado a sentença-alvo em português. Sinal isolado e classe não substituem esse par.
- Se o alvo está comprovadamente ausente em tarefa de tradução supervisionada, registrar `FAIL`/`TASK MISMATCH`; se sua existência é desconhecida, `INSUFFICIENT EVIDENCE`; usar `NOT APPLICABLE` apenas se a tarefa comprovadamente não exige alvo textual.
- Para fine-tuning multimodal, registrar um perfil de modelo versionado. Qwen3-VL pode ser o primeiro perfil e outros modelos podem coexistir.
- Para validade de conteúdo, não aceitar atividade de sinalização como identificação de Libras, nem Libras presente como prova de adequação para tradução gloss-free.
- Não aceitar descrição de Qwen3-VL, outro modelo multimodal ou sistema híbrido como evidência suficiente sem verificação humana rastreada.
- Não emitir avaliação atual para V-LIBRASIL ou MINDS-Libras neste contrato.

## Relatório futuro

`Gloss-Free Dataset Readiness Report` deve incluir:

1. Identificação/fingerprint do dataset e contexto tarefa × modelo × protocolo.
2. Matriz por dimensão com métrica, evidência, interpretação, limite e status.
3. Gates candidatos/aplicados e justificativa rastreável.
4. Decisão contextual, ou `INSUFFICIENT EVIDENCE` quando faltarem critérios.
5. Limitações, riscos, lacunas e próximos requisitos de evidência.
6. `Dataset Readiness Score = NOT IMPLEMENTED / NOT VALIDATED` até validação formal.
7. Proveniência de entradas, método, parâmetros, versões e hashes dos outputs.
8. Intervalos de conteúdo, anotações humanas, estados de incerteza, exemplos positivos/negativos/mistos e limites de validação da dimensão `Sign Language Content Validity`.

## Determinismo, publicação e preservação

- O mesmo conjunto de entradas, fingerprints, método, versão e parâmetros deve produzir a mesma tabela/matriz de evidência.
- Registrar timestamps, runs/fingerprints de origem, versão do método, perfil de modelo, parâmetros e hashes dos outputs.
- Preservar observações e missingness; não corrigir, imputar, remover ou substituir registros automaticamente.
- Escrever apenas derivados em `app/data/processed/dataset-readiness/`; nunca escrever em `data/raw/` nem sobrescrever manifests.
- Separar versões/avaliações por contexto; preservar relatórios anteriores e indicar a fonte canônica de cada execução.
- Não criar splits nem iniciar treinamento/fine-tuning nesta feature.






