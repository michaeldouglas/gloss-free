# Feature Specification: Visual Video Evidence for Readiness

**Feature Branch**: `feature/007-perceptual-video-readiness`

**Created**: 2026-12-06

**Status**: Draft

**Input**: Extend the deterministic one-video preflight with reproducible, frame-level candidate observations for visual sharpness/blur and luminance, while keeping perceptual, linguistic and task readiness unvalidated until suitable human references and experiments exist.

## User Scenarios & Testing

### User Story 1 — Inspectar observações visuais candidatas de um vídeo (Priority: P1)

A pessoa pesquisadora seleciona um vídeo novo e recebe observações por frame amostrado sobre desfoque e luminância, com timestamp, método e proveniência. A operação lê somente o arquivo indicado, não salva frames derivados e não percorre os 4.886 vídeos existentes.

**Why this priority**: A Parte 3 identificou lacunas visuais que não podem ser preenchidas por metadados do contêiner. O relatório precisa apresentar fatos candidatos úteis para investigação sem convertê-los em aprovação.

**Independent Test**: Executar a inspeção com saída controlada de filtros FFmpeg sobre arquivo temporário sintético; confirmar observações/timestamps reproduzíveis, JSON versionado, entrada inalterada e ausência de score ou decisão de readiness.

**Acceptance Scenarios**:

1. **Given** um vídeo selecionado e filtros compatíveis, **When** a pessoa executa a inspeção visual, **Then** recebe observações frame a frame de blur e luminância com timestamps e parâmetros do método.
2. **Given** filtro indisponível, falha de decode ou metadados ausentes, **When** a inspeção ocorre, **Then** o campo afetado fica sem valor medido e com estado de evidência insuficiente, sem substituição por valor presumido.
3. **Given** inspeção concluída ou interrompida, **When** o arquivo de origem é comparado antes e depois, **Then** seu conteúdo e fingerprint permanecem inalterados.

### User Story 2 — Interpretar os limites do relatório visual (Priority: P1)

A pessoa pesquisadora precisa distinguir valores técnicos observados de qualidade perceptual e validade linguística. O relatório deve deixar claro que brilho e blur globais não demonstram que mãos, rosto ou corpo estão visíveis, que não houve oclusão, que o vídeo contém Libras ou que ele serve à tradução gloss-free.

**Why this priority**: Um candidato no-reference pode ser confundido com uma medida validada de legibilidade de Libras. Os limites são parte do próprio resultado.

**Independent Test**: Para toda saída de teste, verificar que enquadramento, oclusão, visibilidade por região, continuidade visual/linguística, atividade de sinalização, identidade Libras e adequação gloss-free continuam `NOT EVALUATED` ou `INSUFFICIENT EVIDENCE`; nenhum score, `GO` ou threshold aparece.

**Acceptance Scenarios**:

1. **Given** valores de luminância e blur calculados, **When** o resumo é emitido, **Then** eles são rotulados como observações candidatas sem validação científica para Libras.
2. **Given** falta de detector ou anotação por região, **When** o relatório é emitido, **Then** enquadramento, oclusão, visibilidade de mãos/face/corpo e continuidade ficam não avaliados.
3. **Given** qualquer resultado visual, **When** ele é apresentado, **Then** não classifica atividade de sinalização, identidade de Libras, domínio, existência de target nem adequação para tradução sem glosas.

### User Story 3 — Usar relatório versionado em português (Priority: P2)

A pessoa pesquisadora consulta um resumo em português e um JSON estável que associa cada valor ao método, parâmetros, arquivo de origem, timestamp e estado da evidência.

**Why this priority**: A rastreabilidade permite comparar futuras versões do método sem transformar a saída em score.

**Independent Test**: Executar CLI sobre fixtures com probe/filtros controlados, validar nomes de estado e ajuda em português, formato JSON versionado, caminho derivado separado e comportamento de erro não zero.

**Acceptance Scenarios**:

1. **Given** uma inspeção concluída, **When** a pessoa solicita relatório, **Then** recebe resumo em português e JSON versionado com as mesmas observações.
2. **Given** destino de saída inválido ou sob `data/raw`, **When** a escrita é solicitada, **Then** a operação falha sem alterar origem ou deixar artefato parcial com aparência de sucesso.

## Edge Cases

- FFmpeg ausente, sem os filtros requeridos ou com versão que emite metadados diferentes.
- Vídeo sem stream de vídeo, timestamps ausentes/duplicados, duração desconhecida, decode parcial ou stream variável.
- Frame escuro, saturado, uniforme, com conteúdo estático ou com elementos que confundem o blur detector.
- Erro de timeout, stderr volumoso, JSON/metadata incompleto ou input modificado durante a inspeção.
- Saída coincide com a origem, tenta gravar em `app/data/raw/`, destino já existe ou falha durante escrita.
- Vídeo com sinais isolados, conteúdo misto, conteúdo fora de Libras, gesto ou mímica; observações visuais não podem resolver essas classes.

## Requirements

### Functional Requirements

- **FR-001**: O comando MUST receber um caminho explícito de um único vídeo por execução e MUST limitar a leitura àquele arquivo.
- **FR-002**: O sistema MUST aplicar uma política de amostragem determinística, registrada com cada avaliação, e MUST preservar timestamp e índice do frame para cada observação.
- **FR-003**: O sistema MUST expor medidas candidatas de blur por frame e estatísticas de luminância por frame, junto com nomes/versões de filtros, parâmetros, unidades, status e método.
- **FR-004**: Cada valor MUST ser identificado como observação técnica candidata não validada para Libras; agregações, quando presentes, MUST ser descritivas e separadas por métrica, sem score composto.
- **FR-005**: Falta de filtro, falha de decode e campo ausente MUST resultar em valor nulo e status de evidência insuficiente, com diagnóstico em português e sem inventar valores.
- **FR-006**: Enquadramento, visibilidade de mãos/rosto/corpo, oclusão e continuidade MUST permanecer não avaliados enquanto não houver método apropriado e evidência de referência.
- **FR-007**: A saída MUST manter atividade de sinalização, identificação de Libras, domínio, qualidade do target e adequação gloss-free como `NOT EVALUATED`/`INSUFFICIENT EVIDENCE`.
- **FR-008**: O sistema MUST NOT emitir decisão `GO`, score, peso, threshold de readiness ou critério de aprovação perceptual nesta feature.
- **FR-009**: O sistema MUST NOT baixar pesos/datasets, executar inferência ou treinamento, percorrer o corpus, alterar arquivos brutos, manifests, fingerprints ou resultados canônicos Stage 1/2.
- **FR-010**: Relatório e qualquer temporário MUST ser derivados, separados do original e removidos ao final; arquivo original deve permanecer idêntico.
- **FR-011**: Saída estruturada MUST possuir versão de schema e provenance; ajuda, resumo e erros da CLI MUST estar em português.
- **FR-012**: Falha de ferramenta ou escrita MUST retornar código não zero; relatório parcial não pode parecer avaliação concluída.
- **FR-013**: Mudanças comportamentais MUST ter testes determinísticos via `uv` com arquivos temporários e processos/filtros controlados, sem corpus, rede ou vídeo real.
- **FR-014**: A implementação MUST permanecer em `app/`, integrando a CLI Python existente e a arquitetura flat híbrida.

### Key Entities

- **Visual Inspection**: Uma avaliação de um vídeo explícito com provenance, versão do método e política de amostragem.
- **Frame Observation**: Timestamp/índice de frame e valores candidatos independentes de blur/luminância com unidade, parâmetros e status.
- **Evidence State**: Indica se o valor foi observado, está ausente, falhou ou não foi avaliado; não representa prontidão.
- **Original Video**: Arquivo de entrada imutável; não deve receber frames, relatórios ou temporários.

## Success Criteria

### Measurable Outcomes

- **SC-001**: Em fixtures sintéticas com resposta controlada de FFmpeg, cada frame emitido possui timestamp, índice, campos métricos, provenance e estado.
- **SC-002**: Filtro indisponível, erro de decode ou metadado ausente nunca gera medida fabricada; o relatório preserva status insuficiente e diagnóstico.
- **SC-003**: Hash do vídeo de fixture é idêntico antes e depois de sucesso e falha; nenhum frame ou artefato é escrito junto à origem ou em `data/raw`.
- **SC-004**: Toda saída mantém dimensões de conteúdo/linguagem e visibilidade por região como não avaliadas, sem `GO`, score ou threshold.
- **SC-005**: Execuções com entrada, método e amostragem iguais reproduzem as mesmas observações e estados.
- **SC-006**: Suite do app roda offline via `uv` e não acessa dados existentes.

## Assumptions

- A inspeção opera sobre um vídeo novo escolhido explicitamente; não há processamento de V-LIBRASIL/MINDS-Libras.
- FFmpeg com os filtros usados é dependência externa já compatível com o toolchain de vídeo do aplicativo; sua versão e disponibilidade serão verificadas em runtime.
- Política de amostragem e parâmetros são decisões de processamento para produzir observações reproduzíveis, não thresholds científicos.
- Blur e luminância são variáveis observáveis candidatas. Relação com legibilidade de sinais, desempenho downstream ou readiness permanece hipótese até validação com referência adequada.
- Sem anotação especializada, este incremento não avalia validade linguística; revisão manual de cada vídeo novo não é assumida como requisito do futuro produto.
