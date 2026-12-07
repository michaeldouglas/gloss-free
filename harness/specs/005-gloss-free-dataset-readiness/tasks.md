# Tasks: Etapa 3 — Gloss-Free Dataset Readiness Assessment

**Input**: Design documents from `/specs/005-gloss-free-dataset-readiness/`

**Prerequisites**: `spec.md`, `plan.md`, `contracts/readiness-contract.md`.

**Tests**: Nenhuma análise ou teste de aplicação é executado nesta formalização. Tarefas futuras devem incluir verificações determinísticas para qualquer implementação comportamental.

**Organization**: T001–T004 formalizaram os documentos. A revisão humana de 2026-12-06 aprovou condicionalmente a Parte 1; correções e decisão estão registradas em `research.md`. T005–T006 foram concluídas com essas correções. T007–T009 foram concluídas e aprovadas pelo usuário em 2026-12-06. T010–T012 foram concluídas no checkpoint interno da Parte 3, com `part-3-visual-readiness.md`. T013–T016 foram concluídas na Parte 4, com `part-4-task-fit.md`. T017–T019 foram concluídas no checkpoint interno da Parte 5, com `part-5-leakage-readiness.md`; a prontidão empírica de leakage permanece `INSUFFICIENT EVIDENCE`. T020–T022 foram concluídas no checkpoint interno da Parte 6, com `part-6-model-profile.md`; T023–T026 foram concluídas no checkpoint interno da Parte 7, com `part-7-decision-framework.md`; T027–T029 foram concluídas para a consolidação documental, report/provenance e protocolo experimental em `app/data/processed/dataset-readiness/feature005-doc-review-20261206/` e `experimental-validation-protocol.md`; T030 foi concluída no closeout interno `artifacts/reports/executions/stage3-part8-documentary-closeout-2026-12-06.md`; T031–T038 foram concluídas documentalmente em `content-validity-protocol.md`, sem referência humana ou avaliação do modelo. A execução avança sem aprovação rotineira por tarefa/parte; só pausa quando houver dependência especializada, risco a dados originais, custo/download não autorizado ou decisão científica sem evidência. Feature status permanece `Draft`.

## Phase 1: Formalização documental

**Purpose**: Registrar a feature, plano, contrato e tarefas iniciais no padrão Spec Kit do projeto.

- [x] T001 Criar `specs/005-gloss-free-dataset-readiness/spec.md` com problema, contexto, dimensões, tarefas, saídas e limites. **Dependencies:** none. **Files:** `spec.md`. **Evidence:** spec draft registrada. **Acceptance:** inclui as dez dimensões, incluindo `Sign Language Content Validity`, separa tarefas isoladas/contínuas e proíbe score, splits e treinamento nesta formalização.
- [x] T002 Planejar as oito partes com checkpoints internos em `specs/005-gloss-free-dataset-readiness/plan.md`. **Dependencies:** T001. **Files:** `plan.md`. **Evidence:** plano por parte. **Acceptance:** cada parte lista pergunta, entrada, método, artefatos, conclusão, limitações e checkpoint interno.
- [x] T003 Definir proveniência, estados e semântica de evidência em `specs/005-gloss-free-dataset-readiness/contracts/readiness-contract.md`. **Dependencies:** T001. **Files:** `contracts/readiness-contract.md`. **Evidence:** contrato metodológico draft. **Acceptance:** distingue evidência/interpretação/decisão, `NOT APPLICABLE`/`INSUFFICIENT EVIDENCE` e proíbe pesos/score não validados.
- [x] T004 Criar esta lista de tarefas sequenciais. **Dependencies:** T001–T003. **Files:** `tasks.md`. **Evidence:** 38 tarefas agrupadas por preparação, partes 1–8 e complemento transversal. **Acceptance:** tarefas concluídas refletem evidência realizada; referências humanas especializadas nunca são simuladas.

## Parte 1 — Definição das dimensões de readiness

**Goal**: Validar a taxonomia por finalidade e contexto.

- [x] T005 Revisar a taxonomia das dez dimensões e seus estados de evidência. **Dependencies:** T001–T004. **Files:** `spec.md`, `contracts/readiness-contract.md`, `research.md`. **Evidence:** matriz com evidências/limites em `research.md`; correções solicitadas e decisão humana condicionada em 2026-12-06 registradas no documento. **Acceptance:** cada dimensão tem unidade, finalidade aplicável e separação de medição/interpretação; conteúdo distingue atividade, Libras e adequação gloss-free; qualidade técnica/perceptual/linguística separada; aprovação documental registrada, sem validar métrica ou threshold.
- [x] T006 Aprovar a definição de tarefas e do contexto completo dataset × tarefa × perfil × protocolo. **Dependencies:** T005. **Files:** `spec.md`, `plan.md`, `research.md`. **Evidence:** conceitos de representação visual, sinal isolado, reconhecimento contínuo, tradução gloss-free, fine-tuning multimodal e validade de conteúdo separados; aprovação humana de 2026-12-06 documentada. **Acceptance:** aprovação é documental e não valida modelo, métrica, threshold, peso ou decisão de dataset.

## Parte 2 — Mapeamento evidência → métrica

**Goal**: Relacionar evidências herdadas e lacunas a métricas candidatas sem recalcular a EDA.

- [x] T007 Registrar IDs, fingerprints e provenance dos manifests Stage 1 e do run Stage 2. **Dependencies:** T005. **Files:** `evidence-map.md`. **Evidence:** ledger documental inclui fechamento global Stage 1, run `20261107T190651Z-bacdbe5` e fingerprints canônicos dos dois manifests. **Acceptance:** fontes rastreadas sem copiar/alterar outputs ignorados nem recalcular dados.
- [x] T008 Mapear integridade, proveniência e qualidade técnica/temporal para métricas candidatas. **Dependencies:** T007. **Files:** `evidence-map.md`. **Evidence:** métricas candidatas ligadas aos closeouts e tabelas/relatórios citados neles; inclui mãos, transições, sinais não-manuais e sampling. **Acceptance:** sem thresholds de readiness; cada item sem validação numérica está marcado `THRESHOLD NOT YET VALIDATED`.
- [x] T009 Mapear cobertura, diversidade e missingness sem inferências demográficas ou de causa. **Dependencies:** T007. **Files:** `evidence-map.md`. **Evidence:** tabela separada por dataset, dimensão, fonte e limite. **Acceptance:** classes, sinalizadores e `class × user_id` preservam populações distintas; lacunas e repetição não viram thresholds por suposição.

## Parte 3 — Readiness para representação visual

**Goal**: Definir evidência relevante para representação visual sem antecipar desempenho.

- [x] T010 Definir requisitos de uso de vídeo e unidade para representação visual. **Dependencies:** T006, T008. **Files:** `spec.md`, `contracts/readiness-contract.md`, `part-3-visual-readiness.md`. **Evidence:** contexto visual e unidade vídeo definidos; frames/janelas são observações aninhadas. **Acceptance:** unidade vídeo; frames/sampling não tratados como amostras independentes.
- [x] T011 Avaliar evidência técnica/temporal disponível para os contextos aprovados. **Dependencies:** T010. **Files:** `part-3-visual-readiness.md`. **Evidence:** metadados Stage 2 e closeouts ligados aos fingerprints/run canônicos, sem recálculo. **Acceptance:** requisitos técnicos separados de lacunas perceptuais; metadados não são apresentados como prova de preservação visual.
- [x] T012 Registrar variação visual/execução e lacunas que exigem inspeção futura. **Dependencies:** T011. **Files:** `part-3-visual-readiness.md`, `research.md`. **Evidence:** variação técnica publicada e lacunas de nitidez, iluminação, enquadramento, oclusão, visibilidade e continuidade registradas. **Acceptance:** sem inferência demográfica, linguística ou causal; checkpoint interno documentado; anotação especializada permanece dependência explícita antes de treinamento/validação de conteúdo.

## Parte 4 — Readiness para reconhecimento e tradução gloss-free

**Goal**: Distinguir rótulos de sinais isolados de targets de tradução contínua.

- [x] T013 Definir a semântica de label e a unidade supervisora para sinais isolados versus contínuos. **Dependencies:** T006. **Files:** `spec.md`, `contracts/readiness-contract.md`, `part-4-task-fit.md`. **Evidence:** matriz task/label/unit e distinção de sinal isolado, contínuo e vídeo–sentença. **Acceptance:** classe de sinal isolado nunca é tratada como sentença de tradução.
- [x] T014 Inventariar fontes locais de anotação e possíveis pares vídeo contínuo ↔ português. **Dependencies:** T013. **Files:** `part-4-task-fit.md`. **Evidence:** schemas, documentação, paths e SHA-256 dos dois CSVs existentes, sem alteração ou download. **Acceptance:** ausência afirmada somente para o escopo local inventariado; fontes remotas não verificadas não são universalmente excluídas.
- [x] T015 Avaliar presença, língua, normalização, duplicação, comprimento e alinhamento de targets, caso existam. **Dependencies:** T014. **Files:** `part-4-task-fit.md`. **Evidence:** schemas não têm campo de sentença-alvo; READMEs e fonte MINDS descrevem classificação por sinal isolado. **Acceptance:** para tradução supervisionada o target ausente no escopo exige `FAIL`/`TASK MISMATCH`; target desconhecido permanece `INSUFFICIENT EVIDENCE`; `NOT APPLICABLE` somente para tarefa sem requisito textual.
- [x] T016 Validar internamente o gate task-fit e textual. **Dependencies:** T013–T015. **Files:** `part-4-task-fit.md`. **Evidence:** estado por tarefa e limites do inventário documentados. **Acceptance:** estados `NO-GO`, `NOT APPLICABLE` e `INSUFFICIENT EVIDENCE` seguem o contrato; julgamento linguístico sem referência especializada fica `INSUFFICIENT EVIDENCE`.

## Parte 5 — Leakage e preparação para splits

**Goal**: Definir risco de leakage relativo ao alvo de generalização sem criar splits.

- [x] T017 Especificar se o protocolo futuro exige generalização intra-sinalizador ou para sinalizadores novos. **Dependencies:** T006. **Files:** `part-5-leakage-readiness.md`, contrato e report futuro. **Evidence:** estimando primário do avaliador em sinalizadores não vistos e cenário intra-sinalizador secundário, sem misturar com o protocolo de tradução. **Acceptance:** grupos e unidade independente determinados; checkpoint interno registrado.
- [x] T018 Definir verificações futuras para duplicatas, quase duplicatas, sinalizador, classe, origem/captura e versões. **Dependencies:** T017. **Files:** `part-5-leakage-readiness.md`, `contracts/readiness-contract.md`. **Evidence:** matriz risco × auditoria × grupo × estado atual. **Acceptance:** limiares não validados rotulados; nenhuma regra de detecção executada.
- [x] T019 Avaliar leakage readiness segundo protocolo aprovado, sem materializar `train`/`validation`/`test`. **Dependencies:** T018. **Files:** `part-5-leakage-readiness.md`, `evidence-map.md`. **Evidence:** IDs de sinalizador disponíveis nos schemas; ausência de auditoria de duplicatas e metadados de captura suficiente; lacunas registradas. **Acceptance:** nenhum split criado/alterado; prontidão empírica marcada `INSUFFICIENT EVIDENCE`; checkpoint interno da Parte 5 registrado.

## Parte 6 — Compatibilidade com modelos multimodais

**Goal**: Criar perfis versionados e neutros em relação a fornecedor.

- [x] T020 Fixar um perfil versionado inicial de modelo, com documentação autoritativa. **Dependencies:** T006. **Files:** `part-6-model-profile.md`. **Evidence:** Qwen3-VL-8B-Instruct revision fixada e README/fontes oficiais registrados. **Acceptance:** perfil opcional; framework continua permitindo outros modelos.
- [x] T021 Mapear formato de vídeo, duração, resolução, frames/sampling, contexto e saída do perfil. **Dependencies:** T020. **Files:** `part-6-model-profile.md`. **Evidence:** matriz perfil × requisito × fonte × limite. **Acceptance:** estados insuficientes explícitos; compatibilidade não é chamada de desempenho.
- [x] T022 Revisar limites e estados da matriz de compatibilidade. **Dependencies:** T021. **Files:** `part-6-model-profile.md`. **Evidence:** checkpoint interno sobre versão, fonte, compatibilidade de formato e limites. **Acceptance:** requisitos não documentados ficam `INSUFFICIENT EVIDENCE`; compatibilidade linguística permanece não validada.

## Parte 7 — Framework de decisão GO / GO WITH NOTES / NO-GO

**Goal**: Formalizar gates e decisões contextuais com justificativa.

- [x] T023 Definir condições de `GO`, `GO WITH NOTES`, `NO-GO`, `NOT APPLICABLE` e `INSUFFICIENT EVIDENCE` por contexto. **Dependencies:** T008–T022. **Files:** `part-7-decision-framework.md`, contrato. **Evidence:** tabela estado/condição/evidência/escopo. **Acceptance:** nenhum estado é classificação universal do dataset.
- [x] T024 Validar thresholds candidatos ou marcá-los explicitamente `THRESHOLD NOT YET VALIDATED`. **Dependencies:** T023. **Files:** `part-7-decision-framework.md`, evidence map. **Evidence:** catálogo dos limites sem validação e justificativa de não reutilização. **Acceptance:** tolerância FPS, regras IQR/MAD e cobertura Stage 1/2 não são reciclados como readiness gates. Nenhum threshold ficou validado.
- [x] T025 Especificar a agregação lógica dos gates sem criar pesos/score. **Dependencies:** T023–T024. **Files:** `part-7-decision-framework.md`, contrato. **Evidence:** precedência lógica e tratamento de conflitos. **Acceptance:** conflito ou lacuna crítica produz `INSUFFICIENT EVIDENCE`/`NO-GO` contextual, sem score numérico.
- [x] T026 Validar internamente as regras de decisão antes de avaliar datasets. **Dependencies:** T023–T025. **Files:** `part-7-decision-framework.md`. **Evidence:** checklist de regra, fonte, domínio e limite. **Acceptance:** nenhum GO/NO-GO global foi emitido sem critérios/evidências; checkpoint interno concluído.

## Parte 8 — Relatório final e preparação para validação experimental

**Goal**: Consolidar evidência e preparar pesquisa empírica futura sem executar treinamento.

- [x] T027 Construir o `Gloss-Free Dataset Readiness Report` por dataset/task/model/protocolo. **Dependencies:** T016, T019, T022, T026. **Files:** `app/data/processed/dataset-readiness/feature005-doc-review-20261206/reports/gloss_free_dataset_readiness.md`. **Evidence:** report com seis contextos e limites. **Acceptance:** apresenta estados por dimensão, interpretações, gates e provenance; FAIL limitado à tradução supervisionada nos corpora locais inventariados; nenhuma decisão global.
- [x] T028 Produzir evidence map e provenance do assessment documental. **Dependencies:** T027. **Files:** `app/data/processed/dataset-readiness/feature005-doc-review-20261206/tables/readiness_evidence.csv`, `.../provenance/execution.json`. **Evidence:** 60 registros contextuais, fingerprints canônicos, método e hashes das fontes documentais. **Acceptance:** schema mantém provenance, denominadores vazios quando não medidos, tipo `INTERPRETATION`/`DECISION` e limite; fontes históricas Stage 1/2 não foram recalculadas.
- [x] T029 Documentar protocolo experimental futuro para testar readiness contra fine-tuning, generalização e métricas da tarefa. **Dependencies:** T027–T028. **Files:** `experimental-validation-protocol.md`. **Evidence:** perguntas testáveis, baselines, referência humana, grupos, leakage, desfechos e requisitos. **Acceptance:** não executa treinamento e não conclui relação com BLEU/ROUGE sem dados experimentais.
- [x] T030 Revisar internamente o report final e o estado da feature. **Dependencies:** T027–T029, T038. **Files:** `artifacts/reports/executions/stage3-part8-documentary-closeout-2026-12-06.md`. **Evidence:** checklist AC-001–AC-016, artefatos, estados, limites, provenance e verificação de tarefas. **Acceptance:** checkpoints internos satisfeitos para os artefatos documentais; score continua `NOT IMPLEMENTED / NOT VALIDATED`; a feature e o objetivo global não são declarados cientificamente completos.

## Complemento transversal — Sign Language Content Validity

**Goal**: Formalizar a validade do conteúdo de língua de sinais sem confundir atividade de sinalização, identificação de Libras, domínio do conteúdo ou adequação para tradução gloss-free.

- [x] T031 Definir a matriz metodológica da dimensão `Sign Language Content Validity`. **Dependencies:** T005–T006. **Files:** `content-validity-protocol.md`, `spec.md`, `contracts/readiness-contract.md`. **Evidence:** constructos, rótulos, unidades e limites distintos. **Acceptance:** atividade, identidade e domínio permanecem separados; não equipara Libras a adequação gloss-free.
- [x] T032 Definir o esquema de segmentação temporal e exemplos de conteúdo. **Dependencies:** T031. **Files:** `content-validity-protocol.md`, contrato. **Evidence:** timestamps, rótulos por constructo e conteúdo misto/fora de domínio. **Acceptance:** intervalos relevantes e irrelevantes coexistem; exemplos positivos/negativos/mistos são previstos sem propor proporções ou thresholds.
- [x] T033 Definir o protocolo de anotação humana e adjudicação. **Dependencies:** T031–T032. **Files:** `content-validity-protocol.md`, `experimental-validation-protocol.md`. **Evidence:** independência, provenance, expertise, discordância, adjudicação e incerteza especificadas. **Acceptance:** modelos não são gold; `REVIEW`/`INSUFFICIENT EVIDENCE` permitidos; coleta depende de validação com especialista.
- [x] T034 Planejar a avaliação experimental de falsos positivos e falsos negativos. **Dependencies:** T032–T033. **Files:** `content-validity-protocol.md`, `experimental-validation-protocol.md`. **Evidence:** desfechos por constructo/tipo/incerteza e referência. **Acceptance:** FP/FN planejados sem threshold; exemplos positivos, negativos e mistos incluídos no desenho.
- [x] T035 Definir o protocolo de separação de sinalizadores e vídeos não vistos. **Dependencies:** T006, T033. **Files:** `content-validity-protocol.md`, contrato e `part-5-leakage-readiness.md`. **Evidence:** estimando primário por sinalizador não visto e agrupamento de vídeos/derivados. **Acceptance:** generalização planejada; nenhum split criado.
- [x] T036 Mapear a dimensão para a matriz de evidência e gates. **Dependencies:** T031–T035. **Files:** `content-validity-protocol.md`, CSV do assessment, contrato. **Evidence:** métricas candidatas, denominadores, provenance, interpretação e limite. **Acceptance:** sem referência, `INSUFFICIENT EVIDENCE`/`REVIEW`; sem peso ou score.
- [x] T037 Atualizar o plano de validação experimental da feature. **Dependencies:** T034–T036. **Files:** `experimental-validation-protocol.md`, `plan.md`. **Evidence:** hipóteses, FP/FN, referência humana, signer unseen e limitações. **Acceptance:** plano sem execução de análise/modelo, fine-tuning, score ou split e sem declarar sistema validado.
- [x] T038 Verificar internamente o complemento de validade de conteúdo e a qualidade da referência usada. **Dependencies:** T031–T037. **Files:** `content-validity-protocol.md`, report assessment. **Evidence:** auditoria documental não encontrou anotação gold nos Stage 1/2 ou schemas inventariados; limites registrados. **Acceptance:** validade permanece `INSUFFICIENT EVIDENCE`/`REVIEW`; nenhuma anotação ou aprovação humana simulada.

## Dependencies & Execution Order

- **Phase 1**: concluída como formalização documental; não equivale à execução de avaliação científica da Etapa 3.
- **Part 1**: concluída após aprovação humana condicionada de 2026-12-06 e incorporação das correções em `research.md`, spec e contrato.
- **Part 2**: mapeamento documental aprovado pelo usuário em 2026-12-06; evidência e limites em `evidence-map.md`.
- **Part 3**: concluída documentalmente em `part-3-visual-readiness.md`; dependia da taxonomia e do mapa de evidência, ambos concluídos.
- **Part 4**: concluída documentalmente em `part-4-task-fit.md`; a semântica de unidade/target e o inventário local foram verificados.
- **Part 5**: concluída documentalmente em `part-5-leakage-readiness.md`; protocolo futuro definido, prontidão empírica `INSUFFICIENT EVIDENCE`; nenhum split criado.
- **Part 6**: concluída documentalmente em `part-6-model-profile.md`; perfil técnico opcional e versão fixada, sem inferência ou teste de desempenho.
- **Part 7**: concluída documentalmente em `part-7-decision-framework.md`; regras contextuais qualitativas registradas, sem thresholds/score e sem decisão global.
- **Part 8**: concluída documentalmente no closeout interno; report/evidence map/provenance e plano experimental consolidados; sem treino, split, inferência ou score.
- **Content Validity**: T031–T038 foram documentadas em `content-validity-protocol.md`; treino/avaliação linguística depende de referência humana especializada; trabalho determinístico independente pode avançar.

## Notes

- T001–T038 estão concluídas documentalmente; Partes 1 e 2 foram aprovadas pelo usuário e Partes 3–8 passaram checkpoints internos.
- Os 38 itens documentais da Etapa 3 estão concluídos no escopo descrito; nenhuma execução experimental de readiness foi alegada.
- A dimensão `Sign Language Content Validity` exige validação experimental com anotação humana, falsos positivos/falsos negativos, separação de sinalizadores quando aplicável e vídeos não vistos.
- `Dataset Readiness Score 0–100 = NOT IMPLEMENTED / NOT VALIDATED`.
- `data/raw/`, manifests, EDA canônica e seus outputs não são alterados por esta feature.






