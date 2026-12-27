# Feature Specification: Deterministic Readiness Preflight for Libras Videos

**Feature Branch**: `feature/006-hybrid-readiness-validator`

**Created**: 2026-12-06

**Status**: Draft

**Input**: Implement a safe first increment toward the global hybrid Libras readiness evaluator: inspect one user-selected video, report reproducible technical facts and evidence states in Portuguese, and make uncertainty about sign-language content explicit until a scientifically validated human reference and model are available.

## User Scenarios & Testing

### User Story 1 — Inspectar um vídeo novo (Priority: P1)

A pessoa pesquisadora informa o caminho de um vídeo e recebe um resumo verificável de suas propriedades técnicas e do que não pôde ser determinado. A inspeção opera somente sobre o arquivo informado, não modifica o original e não percorre nem reprocessa automaticamente os 4.886 vídeos existentes.

**Why this priority**: É o primeiro fluxo utilizável para vídeos novos e cria uma fronteira segura entre evidência técnica determinística e avaliação linguística futura.

**Independent Test**: Com um vídeo de fixture controlado e um probe falso, a chamada retorna metadados normalizados e estado de saída reproduzível; com arquivo ausente ou inválido, apresenta mensagem em português e não grava resultado parcial como válido.

**Acceptance Scenarios**:

1. **Given** um caminho para um vídeo legível, **When** a pessoa executa a inspeção, **Then** recebe dimensões, formato/codec, duração, taxa de quadros e contagem de quadros quando disponíveis, cada campo com sua proveniência e estado de disponibilidade.
2. **Given** metadados ausentes, malformados ou não suportados, **When** a inspeção ocorre, **Then** os campos afetados são marcados como indisponíveis/erro, sem substituição por valores presumidos.
3. **Given** um arquivo original, **When** a inspeção termina com sucesso ou falha, **Then** o hash e o conteúdo do original permanecem inalterados.

### User Story 2 — Entender limites de prontidão (Priority: P1)

A pessoa pesquisadora precisa saber quais dimensões foram verificadas por evidência determinística e quais continuam desconhecidas. O resultado não deve confundir metadados técnicos com qualidade perceptual, atividade de sinalização, identificação de Libras ou adequação para tradução sem glosas.

**Why this priority**: Uma saída técnica sem limites explícitos poderia ser interpretada como validação linguística ou aprovação de treinamento.

**Independent Test**: Dado qualquer resultado de preflight sem referência especializada, confirmar que dimensões de conteúdo e tarefa ficam `INSUFFICIENT EVIDENCE` ou `NOT EVALUATED`, sem rótulo `LIBRAS`, decisão `GO` ou score.

**Acceptance Scenarios**:

1. **Given** metadados de vídeo completos, **When** o relatório é emitido, **Then** conteúdo de língua de sinais continua não avaliado e a saída explica que propriedades técnicas não identificam Libras.
2. **Given** um vídeo para futuro treinamento de tradução supervisionada sem associação textual verificada, **When** o preflight é emitido, **Then** ausência de target não é convertida em aprovação e o requisito textual fica insuficiente ou não atendido conforme a evidência disponível.
3. **Given** uma saída futura de modelo ainda não validado, **When** a interface a apresentar, **Then** deve rotulá-la como predição experimental e permitir abstenção/revisão, nunca como referência gold.

### User Story 3 — Usar saída humana e estruturada em português (Priority: P2)

A pessoa pesquisadora quer entender o resultado no terminal e salvar um artefato estruturado que possa ser auditado ou usado futuramente por outros componentes.

**Why this priority**: Português reduz ambiguidade no uso e um artefato estável permite rastrear versão, método, campos ausentes e erros sem criar score agregado.

**Independent Test**: Executar o comando em modo de saída legível e estruturado sobre a mesma fixture e verificar consistência de valores, status, identificador do método e proveniência, sem timestamps ou caminhos temporários não determinísticos contaminarem o conteúdo sem necessidade.

**Acceptance Scenarios**:

1. **Given** uma inspeção concluída, **When** a pessoa solicita relatório, **Then** recebe mensagens e nomes de estado em português, além de JSON versionado com o mesmo resultado essencial.
2. **Given** um diretório de saída explícito separado, **When** o relatório é salvo, **Then** nenhum arquivo é gravado ao lado do vídeo original e a falha de escrita não altera o vídeo.
3. **Given** duas execuções com o mesmo arquivo e método, **When** seus resultados normalizados são comparados, **Then** os campos técnicos e estados são iguais, exceto proveniência variável explicitamente documentada.

### Edge Cases

- Caminho inexistente, diretório em vez de arquivo, extensão não suportada ou sem permissão de leitura.
- Probe ausente, timeout, erro de execução, JSON vazio/malformado, múltiplas trilhas ou ausência de trilha de vídeo.
- Campos nulos, `N/A`, taxa de quadros fracionária ou contagem de quadros não reportada pelo contêiner.
- Resultado de probe bem-sucedido para propriedades técnicas, mas sem evidência perceptual, anotação humana ou target textual.
- Diretório de saída igual ao diretório do original, diretório sem permissão ou arquivo de saída já existente.
- Clipe de sinal isolado ou conteúdo misto; o sistema não deve inferir continuidade ou finalidade de tradução a partir de extensão, classe, nome ou metadados.
- Usuário pede inferência/score sem modelo e protocolo validados; o sistema deve abster-se e explicar o limite.

## Requirements

### Functional Requirements

- **FR-001**: O comando MUST receber explicitamente um único caminho de vídeo por execução e MUST limitar a leitura ao arquivo informado.
- **FR-002**: O sistema MUST reportar fatos técnicos disponíveis sobre contêiner/formato, codec, dimensões, duração, taxa de quadros e contagem de quadros, distinguindo valor observado, ausente, inválido e erro de inspeção.
- **FR-003**: O sistema MUST preservar metadados brutos relevantes junto dos valores normalizados e MUST registrar versão do método, proveniência do arquivo e identificação/hash calculado sem alterar o original.
- **FR-004**: O sistema MUST armazenar saídas apenas em diretório derivado explicitamente escolhido ou no destino derivado documentado, separado do caminho original.
- **FR-005**: O terminal MUST apresentar mensagens, ajuda, rótulos e erros em português; a saída estruturada MUST usar códigos de estado canônicos estáveis e rótulos de exibição em português, além de uma versão de schema.
- **FR-006**: O sistema MUST distinguir evidência técnica determinística, evidência perceptual, anotação humana, predição automática e decisão; na ausência de referência para conteúdo, atividade, identidade Libras, domínio e adequação de tradução MUST permanecer `INSUFFICIENT EVIDENCE`/`NOT EVALUATED`.
- **FR-007**: O sistema MUST NOT inferir `LIBRAS`, continuidade, adequação gloss-free, aprovação de treinamento ou decisão global `GO` a partir apenas de metadados técnicos, nome/extensão do arquivo ou presença presumida de sinalização.
- **FR-008**: O sistema MUST NOT calcular Dataset Readiness Score, pesos ou thresholds de readiness não validados.
- **FR-009**: O fluxo MUST NOT baixar modelo/dataset, executar inferência ou treinamento, abrir o acervo existente em lote, alterar dados brutos, criar splits ou editar manifests Stage 1/2.
- **FR-010**: As falhas de entrada, inspeção e escrita MUST ser relatadas em português com código de saída não zero e sem gerar artefato que pareça válido.
- **FR-011**: Cada mudança comportamental MUST possuir testes determinísticos que usem fixtures/fakes e não dependam de downloads, dos 4.886 vídeos existentes, de GPU ou de rede.
- **FR-012**: A implementação MUST integrar a CLI Python existente, respeitando sua arquitetura flat híbrida, ambiente `uv` e testes sob `app/`.

### Key Entities

- **Video Inspection**: Uma execução sobre um vídeo selecionado, com identificação de método, proveniência do arquivo e resultado técnico normalizado.
- **Evidence Field**: Um valor observado ou ausente com status, unidade, fonte e limite interpretativo.
- **Readiness Assessment**: Saída contextual por dimensão; pode indicar dimensões verificadas e desconhecidas, sem score agregado ou decisão global nesta feature.
- **Original Video**: Arquivo de entrada imutável; toda saída derivada é gravada em destino separado.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Para fixtures válidas, todos os campos técnicos retornados pelo probe estão presentes no JSON com status/proveniência definidos; campo ausente nunca é fabricado.
- **SC-002**: Para entrada ausente/inválida, o comando retorna código não zero, mensagem em português e nenhum artefato de sucesso.
- **SC-003**: Em testes de sucesso e falha, hash de entrada permanece idêntico antes e depois da execução.
- **SC-004**: Toda saída de preflight marca conteúdo de língua, identidade de Libras e adequação para tradução como não avaliados/insuficientes sem referência científica adequada.
- **SC-005**: Repetir uma execução controlada com a mesma entrada e método reproduz valores normalizados e estados idênticos.
- **SC-006**: Suite de testes do aplicativo executa offline com `uv`, sem carregar ou analisar os datasets locais.
- **SC-007**: A documentação da feature indica que o score é `NOT IMPLEMENTED / NOT VALIDATED` e que threshold, peso, métrica de conteúdo e capacidade do modelo não foram validados.

## Assumptions

- A aplicação Python atual continua sendo o ponto de entrada e a CLI já possui comandos de vídeo e um módulo de inspeção técnica que podem ser reutilizados após revisão.
- A pessoa fornecedora do vídeo tem autorização para inspecionar o arquivo e armazenar o relatório derivado.
- O futuro componente multimodal e a anotação humana são fases separadas; esta primeira feature não assume a disponibilidade de nenhum deles.
- Os artefatos canônicos Stage 1/2 e os diretórios `data/raw/` são somente leitura para esta feature.
- Valores medidos e estados factuais podem ser implementados antes de thresholds; interpretação perceptual/linguística permanece pendente de protocolo e evidência.


