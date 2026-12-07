# Feature Specification: Etapa 3 — Gloss-Free Dataset Readiness Assessment

**Feature Branch**: `feature/005-gloss-free-dataset-readiness`

**Created**: 2026-11-17

**Status**: Draft

**Formalization review**: Approved by the user on 2026-12-06 for the documentary specification only. The approval of Part 1 was conditional on corrections, which are recorded in `research.md` and the readiness contract. It does not validate scientific metrics, thresholds, model profiles, weights, readiness gates, or dataset decisions. The feature remains `Draft`; Part 2 was approved by the user on 2026-12-06, and execution continues under internal checkpoints.

**Input**: Formalização de um método científico, contextual e reproduzível para avaliar a adequação de datasets de vídeo de Libras a tarefas e protocolos específicos de treinamento.

## Estado e limites desta formalização

Esta especificação planeja a Etapa 3. Ela não executa uma avaliação dos datasets, não emite novas decisões GO/NO-GO, não cria splits, não treina ou faz fine-tuning, e não calcula Dataset Readiness Score. O score 0–100 permanece `NOT IMPLEMENTED / NOT VALIDATED`.

A Etapa 1 está concluída com decisão global `GO`. A Etapa 2 está concluída com decisão `COMPLETE WITH NOTES`, revisão humana aprovada e run analítico canônico `20261107T190651Z-bacdbe5`. Essas etapas fornecem evidências de integridade, proveniência, composição e propriedades técnicas; elas não aprovam adequação para uma tarefa de treinamento.

## Problema

Uma validação de metadados `GO` e uma caracterização descritiva concluída não demonstram, por si, que um corpus atende a qualquer objetivo de treinamento. A prontidão depende do conteúdo supervisionado, da unidade e do protocolo da tarefa, dos requisitos de entrada do modelo e do tipo de generalização desejado. Uma classificação genérica de dataset como “bom” ou “ruim” mistura finalidades diferentes e pode esconder incompatibilidades fundamentais.

## Conceito: Dataset Readiness

**Dataset Readiness** é a adequação observável e mensurável de uma versão identificada de um dataset para um contexto de treinamento especificado. Toda avaliação é condicionada ao conjunto:

```text
dataset + task + model/architecture profile + training protocol
```

O resultado deve conter estados separados por dimensão, evidências rastreáveis, limites de interpretação e uma decisão contextual. O mesmo dataset pode ser adequado para aprendizado de representação visual ou reconhecimento de sinais isolados e inadequado como corpus único para tradução gloss-free de Libras contínua para português escrito.

## Perguntas científicas

- Quais dimensões observáveis são relevantes para cada finalidade de treinamento?
- Que evidência existente pode ser reutilizada sem repetir a Etapa 1 ou recalcular a EDA?
- Quais métricas descrevem integridade, qualidade técnica e temporal, cobertura, diversidade, validade do conteúdo de língua de sinais e risco de leakage?
- Como separar atividade de sinalização, identificação de Libras e conteúdo fora de domínio sem transformar uma inferência na outra?
- Os rótulos representam sinais isolados, Libras contínua ou pares alinhados a texto em português?
- Quais dimensões são não aplicáveis, quais carecem de evidência e quais podem suportar gates objetivos?
- Como registrar compatibilidade com perfis multimodais de vídeo sem acoplar o framework a um único modelo?
- Que validação futura seria necessária antes de propor thresholds, pesos ou score, e para relacionar readiness a resultados de treinamento?

## Escopo

- Definir dimensões, métricas candidatas, fontes de evidência, limites de interpretação e gates possíveis.
- Reutilizar proveniência e evidências canônicas das Etapas 1 e 2, registrando run IDs, fingerprints e caminhos.
- Distinguir aprendizado de representação visual, reconhecimento de sinais isolados, reconhecimento contínuo, tradução gloss-free Libras → português e fine-tuning multimodal de vídeo.
- Definir critérios futuros de avaliação de cobertura, diversidade observável, leakage readiness, qualidade de alvos textuais e compatibilidade com modelos.
- Definir a dimensão `Sign Language Content Validity`, incluindo atividade de sinalização, identificação de Libras, conteúdo fora de domínio e segmentação temporal; distinguir anotações humanas de referência de predições automáticas futuras e de evidência determinística.
- Preparar validação científica futura do avaliador automático usando anotações humanas de referência para treinamento e avaliação, exemplos positivos/negativos/mistos, falsos positivos/falsos negativos, calibração, abstenção, aceitação indevida, segmentação temporal e generalização para vídeos não vistos. A anotação de referência valida o sistema, mas não exige revisão manual de cada vídeo novo. Decisões automatizadas ficam limitadas aos limites demonstrados experimentalmente, com revisão humana para incerteza não resolvida.
- Especificar um `Gloss-Free Dataset Readiness Report` com decisões separadas por dataset e finalidade.
- Preparar uma hipótese e um plano futuro para validar dimensões e possíveis gates contra desempenho e generalização, sem executar treinamento nesta feature.

## Fora do escopo

- Executar agora a avaliação de readiness ou emitir um novo `GO`, `GO WITH NOTES` ou `NO-GO` para V-LIBRASIL ou MINDS-Libras.
- Criar pesos arbitrários, thresholds universais ou score 0–100.
- Treinar, fazer fine-tuning, inferência ou avaliação de modelos.
- Criar ou modificar splits `train`, `validation` e `test`.
- Reexecutar a EDA, recalcular estatísticas já publicadas ou gerar gráficos analíticos novos sem tarefa e autorização futuras.
- Executar `ffprobe` ou modificar manifests e `data/raw/`.
- Implementar um modelo avaliador multimodal ou pressupor que um score prediz métricas de treinamento.
- Tratar detecção de atividade de sinalização como identificação de Libras, ou presença de Libras como prova de adequação para tradução gloss-free.
- Tratar Qwen3-VL, qualquer outro modelo multimodal ou um sistema híbrido como validados antes de anotação humana e teste em vídeos não vistos.
- Inferir diversidade demográfica, equipamento, ambiente ou causas de aquisição sem evidência.

## Contexto de evidência herdada

### Etapa 1 — Metadata Validation

O fechamento global canônico `app/data/processed/metadata-validation/stage1_global_closeout.json` registra `stage_status = completed` e `global_stage1_decision = GO`. Ele consolida 4.086 registros/arquivos válidos no V-LIBRASIL e 800 no MINDS-Libras, sem ausências, extras, duplicatas ou arquivos ilegíveis na reconciliação reportada. A conclusão está limitada à integridade/proveniência definida naquela etapa; não estabelece qualidade linguística nem prontidão para treinamento.

Fontes de revisão rastreadas incluem `artifacts/reports/executions/v-librasil-stage1_20261028T234556Z.md` (run `20261028T234556Z-12866758`) e `artifacts/reports/executions/minds-libras-raw_20261025_193252.md`. O texto de revisão pendente do relatório individual histórico do V-LIBRASIL descreve o estado daquele relatório; o fechamento global posterior é a fonte de estado da Etapa 1. Preservar essa distinção temporal.

### Etapa 2 — EDA

O run analítico canônico é `20261107T190651Z-bacdbe5`, registrado em `app/data/processed/eda/provenance/CURRENT.json` e `app/data/processed/eda/archive/20261107T190651Z-bacdbe5/provenance/execution.json`. Os manifests de entrada registrados nesse run são:

| Dataset | Artefato de entrada | SHA-256 | Linhas |
|---|---|---|---:|
| V-LIBRASIL | `app/data/processed/metadata-validation/v-librasil-raw/manifests/v_librasil_validated.parquet` | `f0a2259e6094409a59f0f02a77eee478a91967fcc928a6055a5e1e1a33bc9177` | 4.086 |
| MINDS-Libras | `app/data/processed/metadata-validation/minds-libras-raw/manifests/minds_libras_validated.parquet` | `913c4c185ef4fae21bfded0a78c4c8360a31f2cba51284df45f97aec13596e0a` | 800 |

O closeout rastreado `artifacts/reports/executions/stage2-eda-documentation-closeout-2026-11-17.md` registra `Stage 2 = completed`, decisão `COMPLETE WITH NOTES` e `human_review_status = approved`. Ele preserva, entre outras limitações, 1.364 classes observadas versus 1.366 declaradas no card do V-LIBRASIL; cobertura `class × user_id` incompleta nessa população; seis lacunas, três referenciadas em `error.csv` e três documentadas como características de cobertura sem causa de origem conhecida; cobertura completa MINDS-Libras `20 × 8 × 5 = 800`; flags de outliers sem remoção; e os datasets como populações separadas.

A Etapa 2 publicou descrições de frames, duração, FPS, resolução, proporção de aspecto, codec, classes, sinalizadores, cobertura e candidatos extremos. Esses resultados são evidência descritiva, não thresholds de prontidão. A tolerância FPS `0.01`, as regras de confiança 95%/100% da Etapa 1 e os critérios IQR/MAD/percentil da Etapa 2 não são thresholds de Dataset Readiness.

Os manifests canônicos listam classes, sinalizadores e propriedades técnicas, mas não apresentam campo de sentença-alvo em português. A avaliação futura deve confirmar a presença ou ausência de pares de vídeo contínuo e sentença por uma auditoria de inventário apropriada antes de classificar a dimensão textual. Esta especificação não emite decisão atual para nenhum dataset.

## Dimensões de avaliação

Cada dimensão deverá seguir `dimensão → métrica → evidência → interpretação → possível gate`. Métricas e thresholds ainda não sustentados devem ser rotulados `THRESHOLD NOT YET VALIDATED`.

| Dimensão | Métricas/evidência candidatas | Limite principal |
|---|---|---|
| Integridade e proveniência | Validade de arquivos e metadados, reconciliação, duplicações, missingness, hashes, versão e rastreabilidade | Reutilizar Etapa 1; `GO` técnico não implica suitability de treinamento. |
| Qualidade técnica e perceptual | Técnica: resolução, aspect ratio, codec, FPS, duração e frames. Perceptual: nitidez/desfoque, iluminação, enquadramento, oclusão, visibilidade de mãos/rosto/corpo e continuidade visual. Qualidade linguística é avaliada separadamente. | Reutilizar metadados da Etapa 2; não medem qualidade perceptual ou linguística. Heterogeneidade não é defeito por si só. |
| Adequação temporal | FPS, número de frames, duração, estratégia de sampling futura e preservação de movimentos rápidos, transições e sinais não-manuais | Metadados agregados não demonstram preservação perceptual dos movimentos. |
| Cobertura | Classes, sinalizadores, `class × user_id`, combinações ausentes e repetições | Cobertura completa não garante representação de todas as variações relevantes. |
| Diversidade observável | Variação de execução por sinalizador, propriedades visuais e técnicas e domínios de captura documentados | Não inferir características demográficas ou causas de captura sem dados próprios. |
| Sign Language Content Validity | Anotações humanas de atividade de sinalização, identidade linguística (`LIBRAS`, outra língua de sinais, gesto/mímica ou `UNKNOWN`), intervalos relevantes/irrelevantes, conteúdo fora de domínio e exemplos positivos, negativos e mistos | Atividade de sinalização não equivale a identificação de Libras; Libras presente não demonstra adequação para tradução gloss-free; descrições de modelos não verificadas não são evidência suficiente. |
| Leakage readiness | Duplicatas exatas/aproximadas, identidade de vídeo, sinalizador, classe, origem/captura e versões entre futuros conjuntos | Nenhum split ou auditoria de leakage foi executado; protocolo de generalização deve ser definido primeiro. |
| Adequação à tarefa | Tipo de sequência, unidade de supervisão, semântica do label e alinhamento tarefa-alvo | Sinal isolado não equivale a uma sentença de tradução contínua. |
| Qualidade do alvo textual | Presença, língua, normalização, duplicação, comprimento, alinhamento vídeo/texto e qualidade linguística | Alvo comprovadamente ausente quando exigido para tradução supervisionada é requisito não atendido (`FAIL`/`TASK MISMATCH`); existência desconhecida é `INSUFFICIENT EVIDENCE`; `NOT APPLICABLE` somente quando a tarefa comprovadamente não exige alvo. Ausência nunca aprova dataset para tradução supervisionada. |
| Compatibilidade com modelo | Perfil e versão, formato de entrada, suporte a vídeo, resolução, duração, sampling, contexto e saída vídeo → texto | Qwen3-VL é perfil inicial; não implica compatibilidade já avaliada nem restringe outros modelos. |

### Sign Language Content Validity

Esta dimensão é uma avaliação de conteúdo, não uma implementação de detector. A unidade deve permitir o vídeo inteiro e intervalos temporais, porque um mesmo vídeo pode conter trechos relevantes e irrelevantes. A matriz futura deve registrar, quando aplicável:

- atividade de sinalização: `PRESENT`, `ABSENT`, `MIXED` ou `UNKNOWN`;
- identidade linguística: `LIBRAS`, `OTHER_SIGN_LANGUAGE`, `GESTURE_OR_MIME` ou `UNKNOWN`;
- domínio do conteúdo: `IN_DOMAIN`, `OUT_OF_DOMAIN`, `MIXED` ou `UNKNOWN`, incluindo animais, paisagens e pessoas sem sinalizar como exemplos possíveis de conteúdo irrelevante;
- `start_time_s` e `end_time_s` para cada intervalo anotado;
- exemplos positivos, negativos e mistos para treinamento e avaliação futura, sem definir proporções ou thresholds nesta formalização;
- fonte da anotação, revisão, incerteza e possibilidade de `REVIEW` ou `INSUFFICIENT EVIDENCE`.

Detecção de atividade de sinalização não identifica, sozinha, Libras. Identificação de Libras não prova, sozinha, que o vídeo possui supervisão contínua, targets em português ou adequação para tradução gloss-free. O protocolo detalhado de referência, intervalos, adjudicação e métricas está em [content-validity-protocol.md](content-validity-protocol.md). Anotações humanas independentes/adjudicadas são referência científica para o treinamento e a avaliação do futuro avaliador. Predições do avaliador são saídas automatizadas, não referência gold; evidências determinísticas (por exemplo, integridade, metadados e associação textual comprovada) devem permanecer identificadas como tal. A automação poderá avaliar vídeos novos dentro dos limites demonstrados experimentalmente; casos incertos podem ser abstidos e encaminhados à revisão humana, sem exigir avaliação manual de cada vídeo. Descrições de Qwen3-VL, outro modelo multimodal ou sistema híbrido não são evidência suficiente sem verificação rastreada.

A validação experimental futura deve usar anotações humanas independentes ou adjudicadas, avaliar segmentação temporal, falsos positivos/falsos negativos, calibração, abstenção e aceitação indevida de vídeos inadequados por tipo de conteúdo/incerteza, separar sinalizadores entre treino e teste quando esse for o estimando e analisar a generalização para vídeos não vistos. Nenhuma dessas validações é executada nesta feature; indicadores e limiares continuam candidatos sem validação.

## Distinção entre tarefas

O relatório futuro deve apresentar avaliações independentes para:

- **Aprendizado de representação visual**: uso de vídeos como observações visuais, com requisitos de integridade, variação visual/temporal e protocolo de generalização definidos.
- **Reconhecimento de sinais isolados**: clipe e classe de sinal isolado como unidade supervisora, sujeito à validação da semântica dos rótulos e do protocolo.
- **Reconhecimento contínuo**: sequência contínua com supervisão compatível com reconhecimento temporal; não presumir que labels de clipes isolados atendem a essa tarefa.
- **Tradução gloss-free Libras → português**: vídeo contínuo em Libras alinhado a sentença-alvo em português. Labels de sinais isolados não substituem sentenças de tradução.
- **Fine-tuning multimodal de vídeo**: finalidade, perfil do modelo, formato de dados, limitações de entrada e protocolo de treinamento explicitados.

Exemplo apenas conceitual, não uma decisão emitida nesta feature: um corpus poderia ser `GO` para representação visual e reconhecimento isolado, mas `NO-GO como corpus único de tradução gloss-free` se não contiver vídeo contínuo e sentença portuguesa alinhados.

## Estados e decisões possíveis

Estados por dimensão: `PASS`, `PASS WITH NOTES`, `FAIL`, `NOT APPLICABLE`, `INSUFFICIENT EVIDENCE`. Decisões contextuais: `GO`, `GO WITH NOTES`, `NO-GO`, `NOT APPLICABLE`, `INSUFFICIENT EVIDENCE`.

- `GO`: evidência suficiente sustenta os requisitos críticos definidos para o contexto especificado.
- `GO WITH NOTES`: o uso é plausível sob limitações registradas e mitigáveis no protocolo.
- `NO-GO`: existe incompatibilidade crítica entre evidência e requisito da tarefa ou do protocolo.
- `NOT APPLICABLE`: a dimensão não faz parte da tarefa, com justificativa explícita.
- `INSUFFICIENT EVIDENCE`: falta evidência ou protocolo definido para uma decisão defensável.

As regras que transformam dimensões em decisão exigem justificativa, checkpoint interno de evidência e thresholds validados quando numéricos. Revisão especializada é necessária apenas para obter/analisar referência linguística humana; não se exige aprovação rotineira entre partes. Falha crítica de integridade, mismatch entre tarefa e alvo textual ou leakage que invalide o protocolo são exemplos de gates possíveis; nenhum deles será codificado como regra universal sem validação e escopo explícitos.

## Saída futura

O produto analítico futuro será um **Gloss-Free Dataset Readiness Report**, com uma seção por combinação dataset × tarefa × perfil de modelo/arquitetura × protocolo. Deverá conter evidência, status por dimensão, interpretação, limites, gates, decisão contextual e proveniência. É esperado um registro de score que diga explicitamente `Dataset Readiness Score = NOT IMPLEMENTED / NOT VALIDATED` até que o método e sua relação com resultados reais tenham sido validados.

Uma automação futura poderá seguir:

```text
pasta de vídeos → validação determinística → análise multimodal →
Dataset Readiness Engine → diagnóstico → decisão contextual
```

Esta sequência é direção futura, não implementação nesta feature. Regras determinísticas, métricas estatísticas, análise visual e eventual modelo multimodal fine-tuned deverão ter evidências e proveniência separadas.

## Critérios de aceitação

- **AC-001**: O relatório e as decisões são indexados pelo contexto completo dataset, tarefa, perfil de modelo/arquitetura e protocolo.
- **AC-002**: O método cobre as dez dimensões acima e separa evidência observada, interpretação, gate e decisão.
- **AC-003**: O método distingue tarefa isolada, contínua, tradução vídeo → português e fine-tuning multimodal.
- **AC-004**: A dimensão textual diferencia: alvo comprovadamente ausente quando exigido por tradução supervisionada (`FAIL`/`TASK MISMATCH`); existência desconhecida ou inventário incompleto (`INSUFFICIENT EVIDENCE`); tarefa comprovadamente sem requisito de alvo (`NOT APPLICABLE`). Ausência de tradução nunca aprova corpus para treinamento supervisionado de tradução.
- **AC-005**: Classes de sinal isolado não são interpretadas como sentenças-alvo de tradução.
- **AC-006**: A proveniência reutiliza os IDs e hashes das Etapas 1/2 e conserva os limites dos relatórios históricos.
- **AC-007**: Nenhum threshold, peso ou score é aceito sem validação documentada; thresholds herdados da EDA/metadata não são reutilizados como readiness thresholds.
- **AC-008**: Leakage readiness pode ser avaliado sem criar splits; nenhuma tarefa desta feature cria splits.
- **AC-009**: Compatibilidade com Qwen3-VL é um perfil inicial versionado, sem acoplamento do framework a esse modelo.
- **AC-010**: Qualquer score futuro permanece `NOT IMPLEMENTED / NOT VALIDATED` nesta feature; a relação com desempenho real permanece trabalho experimental futuro.
- **AC-011**: Dados brutos e manifests permanecem inalterados; nenhuma EDA, inferência, treino ou fine-tuning ocorre nesta formalização.
- **AC-012**: A conclusão de cada parte passa por checkpoint interno rastreável de qualidade, consistência, evidência e aceitação. Não há aprovação humana rotineira entre partes; dependências de anotação humana especializada e de autorização externa são registradas e respeitadas.
- **AC-013**: `Sign Language Content Validity` separa atividade de sinalização, identidade de Libras, conteúdo fora de domínio e adequação para tradução; distingue referência humana, predição automática, evidência determinística, decisão automatizada e revisão humana de incerteza. Anotação de referência não implica avaliação manual de cada vídeo novo.
- **AC-014**: A dimensão registra intervalos temporais, exemplos positivos/negativos/mistos e estados `UNKNOWN`, `REVIEW` ou `INSUFFICIENT EVIDENCE` quando a anotação não sustenta uma conclusão.
- **AC-015**: Descrições de modelos multimodais não são evidência suficiente sem verificação humana; Qwen3-VL e qualquer sistema híbrido permanecem hipóteses de perfil, não métodos validados.
- **AC-016**: O plano de validação experimental inclui anotações humanas de referência, falsos positivos/falsos negativos, calibração, abstenção, aceitação indevida, segmentação temporal, separação de sinalizadores entre treino e teste quando aplicável e generalização para vídeos não vistos, sem executar essas avaliações nesta feature. Automação futura fica limitada ao suporte demonstrado experimentalmente.

## Limitações e riscos

- Os artefatos de Stage 1 e 2 são evidência de integridade e descrição, não ground truth de aptidão para treinamento.
- Medidas temporais publicadas não respondem, por si, se o sampling futuro preservará movimentos rápidos ou sinais não-manuais.
- Número de sinalizadores, balanceamento de classes ou cobertura cartesiana não são medidas completas de diversidade ou generalização.
- A ausência de target textual nos manifests conhecidos não substitui inventário de todos os possíveis arquivos de anotação.
- A compatibilidade de modelo depende da versão e das especificações vigentes do perfil escolhido.
- Um score agregado sem pesos justificados, thresholds validados e teste contra desempenho real criaria falsa precisão.
- Atividade de sinalização pode ocorrer sem Libras, e Libras pode estar presente sem que o vídeo seja adequado para tradução gloss-free.
- Sem anotações humanas e avaliação em vídeos não vistos, a taxa de falsos positivos/falsos negativos e a generalização da dimensão permanecem desconhecidas.

## Assumptions

- Os manifests validados das Etapas 1 e 2 continuam sendo as fontes canônicas de evidência técnica e descritiva até que uma nova versão seja formalmente selecionada.
- A unidade observacional continua sendo o vídeo; frames permanecem medidas internas ao vídeo.
- As identidades de sinalizadores são locais a cada dataset e não representam pessoas correspondentes entre corpora.
- A execução autônoma usa checkpoints internos. Anotação humana especializada permanece requisito para treinar/avaliar cientificamente a validade de conteúdo quando não existir referência adequada; a necessidade não invalida progresso determinístico independente.
- A anotação humana futura será tratada como fonte de validação, não como consequência automática de uma descrição gerada por modelo.

