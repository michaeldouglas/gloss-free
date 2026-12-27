# Parte 3 — Readiness para representação visual

**Estado:** checkpoint documental concluído  
**Data:** 2026-12-06  
**Tarefas:** T010–T012  
**Escopo:** requisitos operacionais e interpretação da evidência técnica já publicada para V-LIBRASIL e MINDS-Libras. Nenhuma inspeção audiovisual nem cálculo de qualidade perceptual foi executado nesta entrega.

## Objetivo e unidade

Esta parte delimita o contexto de **aprendizado de representação visual de vídeo**. A unidade de evidência e decisão é o vídeo identificado por dataset, versão/fingerprint e protocolo. Frames, crops e janelas temporais são observações aninhadas no vídeo; não devem ser contados como amostras independentes. Se uma métrica depender de uma região ou intervalo, o resultado deve preservar o ID do vídeo, timestamps, método de seleção e denominador correspondente.

O uso visual é condicionado a tarefa × perfil de modelo × protocolo de entrada. Uma entrada tecnicamente decodificável não demonstra que a representação conserva conteúdo útil; uma medida perceptual não demonstra validade linguística; uma medida de validade linguística não demonstra adequação para tradução gloss-free.

## Matriz de requisitos e evidência herdada

| Eixo | Requisito operacional | Evidência herdada | Limite atual | Estado documental |
|---|---|---|---|---|
| Integridade e decodificação | Identificar versão e unidade; confirmar disponibilidade, formato e possibilidade de decodificação usando evidência reproduzível no protocolo futuro. | Stage 1 registra `GO` para integridade/reconciliação sob o contrato daquela etapa. | Não demonstra decodificação de todos os frames durante esta Parte 3, nem validade visual/linguística. Não reexecutamos `ffprobe` nem abrimos os vídeos. | Evidência Stage 1 reutilizável, sem recálculo. |
| Propriedades técnicas | Caracterizar resolução, aspecto, codec, FPS, duração e frames separadamente por corpus; comparar a requisitos de entrada que venham a ser versionados. | Stage 2 reporta distribuições dessas propriedades para os dois datasets; as entradas permanecem ligadas aos fingerprints de Stage 1 e ao run `20261107T190651Z-bacdbe5` por meio dos closeouts rastreados. | Distribuições são descritivas; tolerância FPS, quantis e flags exploratórias não são thresholds de readiness. | Evidência descritiva herdada; nenhum gate numérico validado. |
| Nitidez e desfoque | Definir futuramente medidas ou anotação perceptual apropriadas ao conteúdo e ao tamanho da região de interesse. | Nenhuma medida ou inspeção visual está nos closeouts consultados. | Escore geral de qualidade pode ocultar mãos/face desfocadas. Não escolher operador, região, janela ou corte sem validação. | Lacuna de evidência. |
| Iluminação | Avaliar variação de exposição, contraste e clipping em frames/regiões pertinentes, com método e condições de captura explicitados. | Nenhuma distribuição de iluminação ou inspeção consta da evidência Stage 2 mapeada. | Brilho médio sozinho não implica legibilidade; efeitos podem depender de conteúdo, fundo e pessoa sinalizadora. | Lacuna de evidência. |
| Enquadramento e visibilidade | Avaliar se mãos, rosto e corpo necessários à finalidade permanecem dentro do quadro e visualmente observáveis ao longo do vídeo. | Nenhum campo Stage 1/2 mede cobertura de regiões ou visibilidade. | Detecção automática de pessoa/pose é uma hipótese de medição, não validação; perda parcial pode ser específica de intervalo/canal. | Lacuna de evidência. |
| Oclusão | Registrar, quando validado, ocorrência e extensão temporal de oclusão de mãos, face ou corpo relevante ao contexto. | Sem anotação ou medida publicada nos closeouts. | Não inferir oclusão pela resolução, codec ou presença de sinalizador no manifest. | Lacuna de evidência. |
| Continuidade visual e temporal | Avaliar disponibilidade de sequência, lacunas/quadros congelados/variação abrupta e efeito do sampling sobre pistas manuais e não-manuais. | Stage 2 tem distribuições de FPS, duração e número de frames. | Metadados não mostram continuidade, legibilidade do movimento, transições ou preservação de expressões; não houve análise de sampling. | Evidência temporal apenas descritiva; preservação visual não validada. |
| Conteúdo linguístico | Avaliar separadamente atividade de sinalização, identidade Libras e adequação contextual à tarefa; registrar intervalo e incerteza quando aplicável. | Stage 1/2 não trazem anotação humana validada de atividade, idioma, domínio ou intervalo. | Os rótulos de sinal isolado e a proveniência do dataset não substituem revisão de conteúdo nem estabelecem tradução contínua. | `INSUFFICIENT EVIDENCE` para validade de conteúdo nesta etapa. |

As medidas perceptuais acima são famílias candidatas para operacionalização, não resultados calculados nem métricas validadas. Se o próximo ciclo técnico optar por detectores de pose, segmentação, medidas de nitidez ou qualidade no-reference, cada método precisará de versão, parâmetros, região de interesse, unidade, comportamento em falha, comparação com referência humana e validação específica de Libras. Nenhum threshold é definido aqui; para todos os candidatos aplica-se `THRESHOLD NOT YET VALIDATED`.

## Fundamento e escopo das referências

- Özdemir, Baytaş e Akarun estudam reconhecimento **isolado** em benchmarks turcos e modelam pistas manuais e não-manuais (mãos, parte superior do corpo e face) e sua interação temporal. Isso sustenta tratar essas pistas separadamente na especificação; não valida medidas de visibilidade nem transfere desempenho a Libras. Referência primária registrada em [research.md](research.md).
- Dinh et al. publicam um benchmark multi-view de reconhecimento lexical da língua de sinais vietnamita, com anotação e avaliação por sinalizador. É evidência de que desenho de captura e protocolo importam no corpus estudado; não é requisito universal nem evidência sobre os corpora atuais. Referência primária registrada em [research.md](research.md).
- Sun, Ding e Chen propõem avaliação no-reference de qualidade de vídeo com características espaciais e temporais e avaliação perceptual no contexto de vídeo natural. Isso mostra que qualidade perceptual requer validação empírica; o método não mede validade linguística nem fixa critérios de legibilidade de Libras. Referência primária registrada em [research.md](research.md).

## Decisão de readiness desta parte

Esta parte **não atribui** `PASS`, `FAIL` ou decisão global a V-LIBRASIL ou MINDS-Libras. Os metadados herdados permitem descrever propriedades técnicas e a estrutura temporal publicada; são insuficientes para aprovar qualidade perceptual, preservação temporal, validade de conteúdo ou prontidão de um protocolo visual específico. O modelo ainda não foi escolhido/versionado nesta parte. Score permanece `Dataset Readiness Score = NOT IMPLEMENTED / NOT VALIDATED`.

## Tarefas e verificação interna

- **T010 concluída:** contexto visual e unidade vídeo definidos; frames/sampling tratados como medidas aninhadas e dependentes do protocolo.
- **T011 concluída:** evidência técnica/temporal Stage 1/2 ligada aos closeouts e fingerprints já documentados, sem recálculo; metadados não foram tratados como prova perceptual.
- **T012 concluída:** variação técnica publicada e lacunas perceptuais/linguísticas foram separadas; nenhuma inferência demográfica, causal ou sobre conteúdo audiovisual foi feita.
- **Verificação interna:** correspondência com dez dimensões, AC-001–AC-016, contrato, dependências T005–T009, provenance Stage 1/2 e imutabilidade de `data/raw/` conferida documentalmente.
- **Próximo passo:** avançar para a Parte 4, que define compatibilidade entre unidades supervisionais e tradução contínua, sem confundir sinal isolado com target textual.

