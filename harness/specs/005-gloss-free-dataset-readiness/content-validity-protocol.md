# Protocolo de referência e avaliação — Sign Language Content Validity

**Estado:** protocolo metodológico documentado; anotação humana especializada e validação empírica ainda não disponíveis.  
**Tarefas:** T031–T038  
**Finalidade:** preparar validação científica do componente linguístico do futuro avaliador, sem examinar ou anotar vídeos nesta execução.

## 1. Constructos e unidades separados

| Constructo | Pergunta | Rótulos candidatos | O que não permite concluir |
|---|---|---|---|
| Atividade de sinalização | Há atividade visual que corresponda a sinalização em algum intervalo? | `PRESENT`, `ABSENT`, `MIXED`, `UNKNOWN` | Não identifica Libras nem a língua de sinais. |
| Identidade da língua | A atividade observada é Libras, outra língua de sinais ou gesto/mímica? | `LIBRAS`, `OTHER_SIGN_LANGUAGE`, `GESTURE_OR_MIME`, `UNKNOWN` | Não prova adequação ao domínio ou validade de target de tradução. |
| Domínio/pertinência | O vídeo/intervalo contém conteúdo relevante à finalidade definida? | `IN_DOMAIN`, `OUT_OF_DOMAIN`, `MIXED`, `UNKNOWN` | Não conclui supervisão contínua ou qualidade linguística do target. |
| Adequação à tarefa gloss-free | A unidade contém sequência contínua de Libras com target português e alinhamento/proveniência adequados, quando tradução supervisionada é a finalidade? | Requisitos separados: continuidade, identidade/conteúdo, target, pareamento/proveniência; resultado `PASS`/`FAIL`/`UNKNOWN` por requisito | A presença de Libras ou a ausência de glosas não substitui sentença-alvo portuguesa. |

A atividade de sinalização pode ser presente em intervalos e ausente em outros. A identidade pode ser desconhecida mesmo com atividade. Conteúdo misto deve preservar intervalos e fora de domínio. Predição automática é uma hipótese de saída e nunca substitui referência humana gold.

**Unidade de inferência e decisão:** vídeo.  
**Unidade de anotação:** vídeo e, quando houver transições ou conteúdo misto, intervalo temporal; intervalos são aninhados no vídeo.  
**Unidade independente de avaliação:** grupo conforme estimando, primariamente sinalizador, como descrito na Parte 5. Quadros e segmentos não são amostras independentes.

## 2. Esquema mínimo de evidência

Cada registro candidato deve conter:

- `evidence_id`, `video_id`, `dataset_id`, fingerprint/versão e fonte do vídeo;
- `start_time_s`, `end_time_s` quando aplicável, com referência ao timeline original;
- `sign_activity`, `language_identity`, `domain_status` e `task_suitability` em campos distintos;
- `target_text_status`, `target_language`, `target_source`, `pairing_method` e provenance para tarefas com sentença;
- `annotator_id` pseudonimizado, qualificação pertinente/escopo, versão do protocolo, decisão individual e confiança/incerteza;
- adjudicação, motivo do desacordo e evidência consultada, quando houver;
- output automático separado: `model_id`, revisão, método, sampling, rótulo previsto, confidence e eventual abstenção;
- `evidence_kind`, interpretação, limite e eventual `REVIEW`/`INSUFFICIENT EVIDENCE`.

Intervalos inválidos, incompletos ou sem vínculo ao vídeo bloqueiam métricas temporais. Ausência de target é `FAIL` apenas quando a tarefa requer target supervisionado e o inventário de fontes está completo no escopo; inventário incompleto é `INSUFFICIENT EVIDENCE`. `NOT APPLICABLE` só vale para tarefa que comprovadamente não usa texto-alvo.

## 3. Referência humana, independência e adjudicação

A anotação de referência deve preceder treino/calibração do avaliador e ocorrer por pessoas competentes em Libras e na tarefa/domínio. Dois julgamentos independentes por item/constructo e adjudicação de discordâncias são uma opção de desenho candidata, sujeita à definição com especialista; não há tamanho amostral ou número de anotadores validado neste documento. Se os recursos exigirem outro desenho, justificar e documentar seu efeito sobre incerteza e validade.

Preparar instruções com exemplos positivos, negativos, mistos e desconhecidos; registrar casos-limite e rationale sem forçar certeza. A equipe especializada deve validar a taxonomia, a interpretação de intervalos, o tratamento de gestos/mímica e fora de domínio, consentimento/licença/privacidade e o processo de adjudicação antes de iniciar a coleta. Não usar Qwen3-VL nem qualquer modelo como anotador gold sem revisão humana independente. Seleção de prompts/thresholds não pode consultar o holdout final.

A necessidade dessa referência para treinar e avaliar cientificamente o avaliador não implica revisão manual de cada vídeo novo em produção. Depois de demonstrar limites experimentais, o produto poderá decidir automaticamente dentro da região validada e abster-se/encaminhar apenas incerteza e casos fora do suporte.

## 4. Desenho para erros, incerteza e generalização

Congelar antes do estudo os critérios de elegibilidade, unidades, estimando, referência, grupo de avaliação, método e custos de erro. Construir conjunto de avaliação com positivos, negativos, mistos, fora de domínio e incertos em quantidade determinada por análise de precisão/poder, prevalência e capacidade de anotação; não há proporções nem tamanho de amostra fixados aqui.

Reportar separadamente por constructo e estado:

- falsos positivos e falsos negativos, com contagem, denominador e intervalo de incerteza;
- taxa de aceitação indevida de vídeos inadequados e rejeição indevida de adequados;
- calibração de confiança, taxa de abstenção e cobertura/risco conforme política versionada;
- métricas de classificação apropriadas e por classe, sem presumir uma métrica única;
- qualidade de intervalos/segmentação temporal, por exemplo overlap de intervalos e erro de fronteira como candidatos; tolerância temporal exige validação;
- desempenho em sinalizadores e vídeos não vistos e, quando suportado por amostragem adequada, entre domínios/corpora;
- erros separados para Libras, outras línguas de sinais, gesto/mímica, conteúdo misto, fora de domínio e `UNKNOWN`.

O conjunto final de teste permanece intocado durante desenvolvimento e seleção de threshold. Falsos positivos de atividade, erros de identidade da língua e aceitação indevida de tradução são desfechos distintos. Um classificador não pode converter `PRESENT` diretamente em `LIBRAS` nem `LIBRAS` em `PASS` de tradução.

## 5. Leakage e análise de vídeo não visto

Usar grupos de sinalizadores não vistos para o estimando primário do avaliador; reservar análise secundária de novos vídeos de sinalizadores vistos, claramente separada. Antes de qualquer split futuro, verificar IDs/grupos, sessões, duplicatas exatas/aproximadas, origens e derivados; se houver texto-alvo, auditar overlap de sentença. Nenhum split é criado neste protocolo.

Generalização para novos signers e vídeos é requisito empírico. Se IDs de signer não forem válidos/estáveis ou grupos não puderem ser determinados, não reportar resultado como signer-independent. Evidência da literatura de outras línguas/datasets pode motivar o desenho, mas não prediz resultados nos datasets locais.

## 6. Integração à matriz de evidência e gates

Mapear métricas ao constructo e denominador; preservar os seguintes grupos:

| Grupo de evidência | Métricas candidatas | Gate/limite |
|---|---|---|
| Atividade | FP/FN, precisão/recall, segmentação temporal, abstenção | Não conclui idioma. |
| Identidade | Matriz de confusão por língua/gesto, FP/FN por classe, incerteza | Requer referência humana competente; `UNKNOWN` permitido. |
| Domínio | Falsa aceitação/rejeição por tipo e segmento, cobertura | Task-specific; não extrapolar domínio avaliado. |
| Adequação à tradução | Integridade da associação vídeo–sentença, língua do target, continuidade, proveniência e alinhamento | Sentença ausente em tarefa supervisionada = requisito falho; sem target, tarefa incompatível. |
| Calibração/decisão | Calibração, risco-cobertura, taxa de abstenção e aceite indevido | Threshold de decisão só após validação externa/holdout; manter `THRESHOLD NOT YET VALIDATED`. |

A regra determinística deve relatar fatos verificáveis (ex.: schema/target comprovado, integridade e provenance); não identificar conteúdo linguístico. A predição do modelo deve informar versão, inputs/sampling e confidence. A decisão híbrida combina as fontes com regra versionada e resultado `REVIEW`/`INSUFFICIENT EVIDENCE` quando a referência, a confiança ou a cobertura estiver fora do escopo validado.

## 7. Revisão interna e evidência disponível

- O protocolo e schema estão documentados; são adequados como plano de coleta/avaliação, não como evidência gold.
- Os Stage 1/2 e o inventário da Parte 4 não fornecem anotações humanas temporais de atividade, identidade Libras, domínio e adequação gloss-free.
- As labels `class` dos corpora são descritas como classes de sinais isolados; não são reclassificadas como referência de tradução ou anotação do avaliador.
- A fonte primária de Artiaga et al. (2025) motiva grupos por sinalizador e auditoria de overlap em seus corpora; seus achados não são transferidos para Libras.
- A referência de Lin et al. (2023) sustenta que gloss-free translation ainda requer supervisão textual; não fornece validação de Libras para os dois corpora locais.
- Não houve leitura de vídeo, anotação, adjudicação, predição, cálculo de métrica ou split nesta tarefa.

**Conclusão de referência:** qualidade de referência humana para o avaliador = `NOT AVAILABLE IN CURRENT EVIDENCE`; validade linguística/readiness permanece `INSUFFICIENT EVIDENCE`. Referência especializada é uma dependência real antes de treinar/avaliar o componente linguístico. Isso não impede trabalho determinístico independente, mas impede afirmar o avaliador completo como cientificamente validado.

## 8. Tarefas e decisão

- **T031:** constructos, perguntas e rótulos separados por tarefa.
- **T032:** esquema vídeo/intervalo e campos temporais especificados.
- **T033:** protocolo de referência independente, incerteza e adjudicação delineado, com papéis especializados a validar antes da coleta.
- **T034:** desenho de FP/FN, aceitação indevida, abstenção e segmentação definido sem threshold.
- **T035:** avaliação de signer/video unseen vinculada à Parte 5; nenhum split criado.
- **T036:** métricas, denominadores, provenance e gates mapeados.
- **T037:** plano experimental integrado em [experimental-validation-protocol.md](experimental-validation-protocol.md).
- **T038:** checkpoint interno confirma protocolo documentado e fonte de referência existente avaliada; não há anotação de referência local suficiente. Estado permanece insuficiente; nenhuma anotação/aprovação foi simulada.

**Decisão interna:** artefatos documentais da Parte de validade de conteúdo estão completos para planejar a coleta. A validação científica do componente linguístico do avaliador está bloqueada por falta de anotação humana especializada. Não treinar nem avaliar contra classes isoladas como substituto.
