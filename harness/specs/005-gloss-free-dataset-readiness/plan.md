# Implementation Plan: Etapa 3 — Gloss-Free Dataset Readiness Assessment

**Branch**: `feature/005-gloss-free-dataset-readiness` | **Date**: 2026-11-17 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `/specs/005-gloss-free-dataset-readiness/spec.md`

## Summary

Definir e executar futuramente uma avaliação multidimensional da adequação de cada dataset para contextos específicos de treinamento. O método reutiliza artefatos canônicos das Etapas 1 e 2, distingue supervisão de sinais isolados de tradução contínua, inclui `Sign Language Content Validity` e registra limites, gates e decisões sem score arbitrário. Nesta formalização não há avaliação nova, implementação de score ou treinamento.

## Estado atual

`spec.md`, `plan.md`, `tasks.md`, `research.md` e `contracts/readiness-contract.md` foram formalizados nesta branch. A revisão humana de 2026-12-06 aprovou a Parte 1 condicionada às correções e aprovou a Parte 2 com base em `evidence-map.md`. T005–T009 estão concluídas. T010–T012 foram concluídas no checkpoint interno da Parte 3 em `part-3-visual-readiness.md`; T013–T016 na Parte 4 em `part-4-task-fit.md`; T017–T019 na Parte 5 em `part-5-leakage-readiness.md`. T020–T022 foram concluídas na Parte 6 em `part-6-model-profile.md`; T023–T026 foram concluídas na Parte 7 em `part-7-decision-framework.md`; T027–T029 foram concluídas documentalmente com report/provenance e `experimental-validation-protocol.md`; T031–T038 foram concluídas como protocolo/documentação interna em `content-validity-protocol.md`; T030 foi concluída no closeout documental. Evidência linguística humana continua ausente. Execução autônoma entre checkpoints; revisão humana especializada só é dependência quando referência/anotação de conteúdo for necessária. A especificação e a feature permanecem `Draft`; nenhuma métrica, threshold, modelo ou decisão de readiness foi validada.

## Technical Context

**Language/Version**: Aplicativo Python local com `uv`, versão 3.13.7; nenhuma implementação de aplicação faz parte desta formalização.

**Primary Dependencies**: Não definidas nesta fase de especificação. A escolha dependerá das métricas aprovadas e de evidência de que dependências são necessárias.

**Storage**: Evidências canônicas em `app/data/processed/metadata-validation/` e `app/data/processed/eda/`; futuros relatórios derivados propostos sob `app/data/processed/dataset-readiness/feature005-doc-review-20261206/`. Fechamentos essenciais e referências de proveniência deverão estar em documentação rastreada no harness. `app/data/raw/` permanece somente leitura.

**Testing**: Não executar testes nesta formalização. Implementação futura deverá incluir verificações determinísticas para contratos, status, provenance e gates, sem rede ou uso do corpus bruto no caminho padrão.

**Target Platform**: Windows local do projeto e CI GitHub Actions; comandos de aplicativo futuros deverão usar `uv run` a partir de `app/`.

**Project Type**: Método científico e documentação Spec Kit no harness; futura análise poderá usar os módulos Python do aplicativo dentro da Flat Architecture híbrida existente.

**Performance Goals**: Não definidos antes da escolha de métricas e da delimitação do inventário a avaliar.

**Constraints**: Reutilizar Stage 1/2 sem recálculo desnecessário; não alterar manifests/raw; datasets sempre separados; tarefas, modelo e protocolo explícitos; separar atividade de sinalização, identidade de Libras e conteúdo fora de domínio; exigir validação humana para a validade de conteúdo; sem thresholds/pesos/score não validados; sem splits ou treinamento nesta feature.

**Scale/Scope**: V-LIBRASIL e MINDS-Libras como avaliações independentes iniciais, com possibilidade de adicionar datasets e perfis de modelo sem alterar a semântica dos resultados anteriores.

## Constitution Check

- **Reproducible Data Acquisition**: PASS — nenhuma aquisição nova; versão, fingerprints, origem e runs de entrada devem ser registrados.
- **Explicit Application Boundaries**: PASS — Spec Kit e contratos no harness; qualquer código ou teste futuro no `app/`, mantendo a arquitetura Flat híbrida.
- **Testable and Safe Changes**: PASS — esta formalização não altera comportamento. Mudanças futuras de código deverão adicionar testes determinísticos e manter `data/raw/` imutável.
- **Traceability and Preservation**: PASS — valores, interpretações, gates e decisões serão separados; evidências e hashes das Etapas 1/2 serão referenciados.
- **Maintainable Simplicity**: PASS — não criar framework, engine ou dependência antes de critérios aprovados exigirem implementação.

## Entradas canônicas e proveniência

1. Etapa 1: `app/data/processed/metadata-validation/stage1_global_closeout.json`; manifests V-LIBRASIL e MINDS-Libras e os fechamentos específicos rastreados no `spec.md` e no contrato.
2. Etapa 2: `app/data/processed/eda/provenance/CURRENT.json` e run `20261107T190651Z-bacdbe5`, incluindo `archive/20261107T190651Z-bacdbe5/provenance/execution.json` e tabelas/relatórios referidos no closeout rastreado `artifacts/reports/executions/stage2-eda-documentation-closeout-2026-11-17.md`.
3. Se uma fonte não estiver disponível, tiver fingerprint divergente ou não cobrir uma alegação, registrar a lacuna; não substituir por recálculo implícito.

## Partes propostas

Cada parte tem checkpoint interno de qualidade, consistência, evidência científica e aceitação; a execução avança sem aprovação rotineira da pessoa usuária. Dependência de anotação humana especializada, autorização de novo download/custo, risco aos originais ou decisão científica sem fundamento são motivos para pausar. Evidências e decisões essenciais permanecem rastreadas no harness.

### Parte 1 — Definição das dimensões de readiness

- **Pergunta**: Quais dimensões são necessárias e suficientes para cada finalidade de treinamento definida?
- **Entrada**: Esta spec, os contratos Stage 1/2, os casos de uso e a tarefa pretendida.
- **Método**: Definir taxonomia, unidade, contexto e diferenças entre dimensões comuns, task-specific e model-specific. Delimitar representação visual, sinal isolado, reconhecimento contínuo, tradução e fine-tuning multimodal.
- **Artefatos**: Matriz dimensão × tarefa; decisões de escopo e termos no relatório metodológico rastreado; atualização de `spec.md`/contrato se aprovada.
- **Conclusão**: Cada finalidade tem dimensões aplicáveis, não aplicáveis e dependências de evidência explícitas.
- **Limitações**: A taxonomia não demonstra validade preditiva.
- **Checkpoint interno**: conferir conceitos, tarefas, unidade de análise, rastreabilidade e limites antes de fechar a parte.

**Registro do gate:** revisão humana aprovada condicionalmente em 2026-12-06; correções condicionais incorporadas em `research.md`, `spec.md` e `contracts/readiness-contract.md`. T005–T006 concluídas. A aprovação é documental e não valida cientificamente métricas, thresholds, pesos, modelos ou decisões.

### Parte 2 — Mapeamento evidência → métrica

- **Pergunta**: Qual evidência observável sustenta cada métrica e que limite interpretativo ela possui?
- **Entrada**: Manifests e closeouts canônicos das Etapas 1/2, fingerprints e proveniência.
- **Método**: Mapear cada dimensão para métrica candidata, fonte, denominador, interpretação, gate possível, estado de validação e lacuna. Reusar resultados publicados; registrar limiar ausente como `THRESHOLD NOT YET VALIDATED`.
- **Artefatos**: Evidence map por dimensão, dataset e finalidade; ledger de decisões metodológicas e referências.
- **Conclusão**: Toda métrica proposta tem fonte rastreável e limite; evidência ausente não é substituída por inferência.
- **Limitações**: A evidência histórica não necessariamente responde a requisitos de tarefa ou modelo ainda não especificados.
- **Checkpoint interno**: verificar mapeamento, semântica de métricas, provenance e limites; cálculo posterior só ocorre com método e dados autorizados.

**Checkpoint:** a Parte 2 foi aprovada pelo usuário em 2026-12-06 com base em `evidence-map.md`; T007–T009 concluídas. Nenhum cálculo novo foi feito.

### Parte 3 — Readiness para representação visual e validade do conteúdo de língua de sinais

- **Pergunta**: Que condições observáveis permitem usar vídeos para aprendizado de representação visual sob um protocolo especificado?
- **Entrada**: Evidência de integridade, metadados técnicos/temporais, cobertura, sinalizadores e protocolo futuro.
- **Método**: Avaliar requisitos de legibilidade e forma visual/temporal, dependência por vídeo/sinalizador e variação observável. Identificar onde metadados não medem conteúdo visual ou qualidade de representação.
- **Artefatos**: [Matriz de evidência visual por dataset e contexto](part-3-visual-readiness.md), riscos e recomendações de validação.
- **Conclusão**: A decisão fica condicionada ao protocolo e às evidências válidas; nenhum resultado é generalizado para outras tarefas.
- **Limitações**: Resolução/FPS e cobertura não comprovam utilidade de representação nem preservação de mãos, transições ou sinais não-manuais.
- **Checkpoint interno**: verificar origem, unidade, contexto, separação técnica/perceptual/linguística e não extrapolação. Não emitir status de suficiência sem critérios validados.

#### Sign Language Content Validity

- **Pergunta**: O vídeo contém atividade de sinalização relevante e verificável, em quais intervalos, com qual evidência de Libras e com quais trechos fora de domínio?
- **Entrada**: Vídeos e intervalos amostrados sob escopo definido, anotações humanas, identidade de sinalizador quando disponível, protocolo da tarefa e sugestões de modelos apenas como apoio não conclusivo.
- **Método**: Anotar atividade de sinalização, identidade linguística, conteúdo dentro/fora de domínio e intervalos relevantes/irrelevantes. Separar `PRESENT` de `LIBRAS`; admitir `UNKNOWN`, `REVIEW` e `INSUFFICIENT EVIDENCE`; incluir exemplos positivos, negativos e mistos. Não tratar descrições de Qwen3-VL ou sistema híbrido como evidência sem verificação humana.
- **Artefatos**: Matriz de intervalos com timestamps, rótulos, origem da anotação, revisão, incerteza e provenance; plano de validação com falsos positivos/falsos negativos.
- **Conclusão**: A dimensão sustenta apenas afirmações delimitadas sobre conteúdo e intervalos anotados; não conclui adequação para tradução gloss-free sem evidência separada de tarefa, target e protocolo.
- **Limitações**: Sem anotação humana, adjudicação e vídeos não vistos, a validade linguística, a taxa de erro e a generalização permanecem `INSUFFICIENT EVIDENCE`.
- **Dependência especializada**: referência humana competente e adjudicação são necessárias para treinar/validar cientificamente a dimensão de conteúdo. Até essa evidência existir, manter `INSUFFICIENT EVIDENCE`/abstenção; não bloquear trabalho determinístico independente.

### Parte 4 — Readiness para reconhecimento e tradução gloss-free

- **Pergunta**: Os dados e targets correspondem a sinais isolados, reconhecimento contínuo ou tradução gloss-free de vídeo para português?
- **Entrada**: Inventário de anotações, manifests, descrições dos corpora, e qualquer artefato legítimo de alinhamento vídeo/texto identificado futuramente.
- **Método**: Distinguir semanticamente clip/label de sinal isolado de sequência contínua e sentença alvo. Verificar existência, língua, normalização, duplicação, comprimento e alinhamento textual somente se houver targets.
- **Artefatos**: [Matriz task/label/target por dataset](part-4-task-fit.md); evidência textual com os estados: alvo comprovadamente ausente quando exigido = `FAIL`/`TASK MISMATCH`; existência desconhecida = `INSUFFICIENT EVIDENCE`; `NOT APPLICABLE` somente se a tarefa não exige alvo.
- **Conclusão**: Nenhuma classe de sinal isolado é contada como sentença-alvo de tradução; decisões de tradução requerem evidência vídeo contínuo ↔ português.
- **Limitações**: Ausência nos manifests não prova sozinha ausência em todos os arquivos de anotação; é necessário inventário com escopo declarado.
- **Checkpoint interno**: T013–T016 concluídas em `part-4-task-fit.md`. Os datasets adquiridos são descritos como vídeos de sinais isolados com labels de classe, sem sentence target nos schemas locais; como corpus único para tradução gloss-free supervisionada, o task-fit é `FAIL`/`TASK MISMATCH`. A lacuna não implica NO-GO para reconhecimento isolado ou outros usos. Conclusão semântica que exija anotação linguística especializada permanece suspensa até obter referência adequada.

### Parte 5 — Leakage e preparação para splits

- **Pergunta**: Que relações poderiam contaminar uma avaliação futura para o tipo de generalização desejado?
- **Entrada**: Identidades de vídeo, classe, `user_id`, origens/captura e versões disponíveis; protocolo-alvo de generalização.
- **Método**: Definir unidades de agrupamento e verificações futuras de duplicata, quase duplicata, sinalizador, origem, captura, classe e versões. Planejar separação de sinalizadores entre treino e teste quando esse for o estimando e análise em vídeos não vistos. Fazer apenas avaliação de readiness; não gerar índices de split.
- **Artefatos**: Matriz risco × requisito de generalização e especificação de auditoria de leakage futura.
- **Conclusão**: O protocolo explicita se deve generalizar a sinalizadores conhecidos ou novos, separa sinalizadores entre treino e teste quando aplicável e contém critérios testáveis antes da criação de splits; a generalização para vídeos não vistos permanece uma hipótese a validar.
- **Limitações**: IDs e metadados de captura podem ser insuficientes para reconhecer origem compartilhada ou quase duplicatas.
- **Checkpoint interno**: T017–T019 concluídas em `part-5-leakage-readiness.md`. O avaliador futuro tem estimando primário em sinalizadores não vistos e cenário intra-sinalizador secundário; avaliação de vídeo e derivados permanecem agrupados. A auditoria empírica ainda não foi executada; leakage readiness = `INSUFFICIENT EVIDENCE`. Nenhum split foi criado.

### Parte 6 — Compatibilidade com modelos multimodais

- **Pergunta**: Um perfil de modelo especificado aceita a modalidade, duração, resolução, sampling e target do contexto?
- **Entrada**: Versão e documentação autoritativa do modelo escolhido, requisitos da tarefa e propriedades do dataset publicadas.
- **Método**: Criar perfil versionado e confrontar formato de entrada, suporte a vídeo, resolução, frames, duração, sampling, contexto e saída esperada. Qwen3-VL e um sistema híbrido podem ser perfis ou hipóteses iniciais, sem presumir suficiência, capacidades validadas ou exclusividade.
- **Artefatos**: Matriz dataset × model profile × requisito, com versão/fonte e status de cada compatibilidade.
- **Conclusão**: Cada resultado aponta documentação da versão consultada e não infere desempenho a partir de compatibilidade de formato.
- **Limitações**: Especificações do modelo mudam; compatibilidade técnica não garante desempenho ou licença adequada.
- **Checkpoint interno**: T020–T022 concluídas em `part-6-model-profile.md`. Perfil opcional Qwen3-VL-8B-Instruct com revisão fixada; modalidade/formato de vídeo documentados, porém resolução operacional, runtime, memória, desempenho e adequação linguística permanecem `INSUFFICIENT EVIDENCE`. Nenhum peso foi baixado ou executado.

### Parte 7 — Framework de decisão GO / GO WITH NOTES / NO-GO

- **Pergunta**: Quais condições críticas e não críticas sustentam cada decisão contextual?
- **Entrada**: Dimensões revisadas, métricas, evidence map, protocolo e perfil de modelo.
- **Método**: Definir semântica dos estados e regras qualitativas objetivas. Avaliar candidato a threshold somente quando houver justificativa. Manter métricas sem suporte como `THRESHOLD NOT YET VALIDATED`; não atribuir pesos ou score.
- **Artefatos**: Tabela de gates, estados, justificativas, regras condicionais e lacunas de validação.
- **Conclusão**: Nenhuma decisão global existe fora de um contexto completo; cada gate tem evidência, escopo e limite.
- **Limitações**: Decisões podem permanecer `INSUFFICIENT EVIDENCE` até investigação adicional.
- **Checkpoint interno**: T023–T026 concluídas em `part-7-decision-framework.md`; estados e agregação lógica contextualizados, sem pesos/score. Thresholds não validados permanecem explicitamente pendentes; nenhum estado global de dataset foi emitido.

### Parte 8 — Relatório final e preparação para validação experimental

- **Pergunta**: Como relatar readiness e planejar futura validação empírica sem antecipar treinamento nesta feature?
- **Entrada**: Matrizes e decisões aprovadas, provenance, limitações e perguntas experimentais futuras.
- **Método**: Consolidar um report por contexto e mapear quais hipóteses poderiam ser testadas futuramente contra fine-tuning, generalização e BLEU/ROUGE ou métricas apropriadas da tarefa. Incluir validação da validade de conteúdo com anotações humanas, falsos positivos/falsos negativos, separação de sinalizadores entre treino e teste e vídeos não vistos. Definir requisitos de evidência experimental, sem executar treinamento.
- **Artefatos**: `Gloss-Free Dataset Readiness Report`, evidence map, proveniência e esboço versionado de validação futura. O campo de score permanece `NOT IMPLEMENTED / NOT VALIDATED`.
- **Conclusão**: Cada afirmação tem origem e limite; checkpoint interno registrado; nenhuma tarefa de treinamento do avaliador é iniciada antes de haver dados e referências válidas.
- **Limitações**: Relação entre readiness e desempenho não pode ser concluída antes de estudos experimentais.
- **Checkpoint interno**: T027–T029 consolidadas no assessment documental `app/data/processed/dataset-readiness/feature005-doc-review-20261206/` e no protocolo experimental. T030 foi concluída no closeout após T038 e as evidências permanecem delimitadas. O report não é experimento e score permanece `NOT IMPLEMENTED / NOT VALIDATED`.

## Estrutura futura de artefatos

```text
app/data/processed/dataset-readiness/feature005-doc-review-20261206/
├── reports/gloss_free_dataset_readiness.md
├── tables/readiness_evidence.csv
└── provenance/execution.json

harness/artifacts/reports/executions/
└── stage3-part8-documentary-closeout-2026-12-06.md
```

O conteúdo rastreado deverá referenciar IDs, hashes e artefatos locais sem copiar tabelas numéricas manualmente. A implementação não deverá forçar arquivos ignorados ao Git nem alterar `.gitignore` sem justificativa.

## Sequência de execução

1. Human review desta formalização.
2. Aprovar dimensões e o mapa de evidência/métricas.
3. Avaliar readiness por finalidade com gates aprovados e evidência rastreável.
4. Auditar leakage readiness sem criar splits.
5. Avaliar perfis de modelo versionados.
6. Gerar e revisar o report contextual por dataset/tarefa.
7. Preparar uma validação experimental futura de conteúdo e readiness; treinamento, avaliação de modelos e score permanecem fora desta feature.








