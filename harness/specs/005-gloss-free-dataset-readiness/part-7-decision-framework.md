# Parte 7 — Framework contextual de decisão

**Estado:** checkpoint interno concluído para as regras qualitativas; thresholds, pesos, score e decisões globais sobre corpora continuam pendentes.  
**Tarefas:** T023–T026  
**Escopo:** definir estados e precedência de gates antes de produzir um report por contexto. Nenhum score ou decisão global dos datasets foi emitido.

## Estados de evidência por dimensão

| Estado | Regra operacional | Evidência mínima | Efeito na decisão contextual |
|---|---|---|---|
| `PASS` | Requisito explícito foi satisfeito para a tarefa/perfil/protocolo registrados. | Fonte rastreável e método aplicável; threshold, quando necessário, validado no domínio. | Conta como gate satisfeito, não como aprovação global isolada. |
| `FAIL` | Requisito explícito e necessário não foi satisfeito. | Evidência suficiente de incompatibilidade/ausência no escopo inventariado. | Um requisito crítico pode levar a `NO-GO` somente para o contexto ao qual se aplica. |
| `NOT APPLICABLE` | A dimensão/requisito não integra a finalidade declarada. | Definição da tarefa que justifica sua não aplicabilidade. | Exclui somente aquele gate; não conta como sucesso. |
| `INSUFFICIENT EVIDENCE` | Fonte, cobertura do inventário, protocolo, referência ou threshold necessário não está disponível ou validado. | Lacuna explicitamente identificada e vinculada à afirmação bloqueada. | Impede `GO` quando incide em requisito crítico; mantém a decisão indeterminada. |
| `REVIEW` | Evidência ou predição requer análise humana especializada conforme o protocolo de conteúdo/incerteza. | Caso, intervalo e motivo registrados; revisão pendente ou concluída com provenance. | Enquanto pendente em gate crítico, não autoriza decisão automatizada afirmativa. |
| `THRESHOLD NOT YET VALIDATED` | Métrica pode ser calculada, mas seu corte decisório não foi validado para domínio/tarefa. | Método e denominador documentados; referência de validação ausente. | Métrica não pode gerar `PASS`/`FAIL` binário por corte arbitrário. |

## Decisão por contexto

Toda decisão deve nomear `dataset + versão/fingerprint + tarefa + perfil + protocolo` e cada gate crítico. Não há rótulo universal por dataset.

| Decisão | Condições candidatas | Exclusões |
|---|---|---|
| `GO` | Todos os requisitos críticos estão satisfeitos por evidência suficiente; critérios numéricos eventualmente usados estão validados; não há conflito crítico ou revisão pendente. | Não é inferido de score, métrica média ou presença de Libras. |
| `GO WITH NOTES` | Requisitos críticos estão satisfeitos; limitações não críticas e mitigação/uso restrito estão explicitados e rastreados. | Não pode ocultar um requisito essencial desconhecido, falho ou não validado. |
| `NO-GO` | Evidência suficiente confirma falha de requisito obrigatório ou incompatibilidade explícita para aquela tarefa/protocolo. Ex.: ausência comprovada de target de sentença quando tradução supervisionada o exige. | Não se estende a tarefa distinta nem significa dataset inutilizável em geral. |
| `NOT APPLICABLE` | Pedido de decisão não corresponde a tarefa/perfil que requeira aquele tipo de avaliação. | Não significa que os demais requisitos passaram. |
| `INSUFFICIENT EVIDENCE` | Evidência não permite decidir requisito crítico, fontes estão incompletas, limiares não validados são necessários ou há conflito sem resolução. | Não equivale a `NO-GO` do dataset nem pode ser convertido em `GO` por ausência de problema observado. |

### Precedência de agregação lógica (sem score)

1. Fixar escopo e distinguir requisitos mandatórios, condicionais e não aplicáveis com justificativa.
2. Se houver `FAIL` confirmado em requisito obrigatório, registrar `NO-GO` para o contexto e o requisito específico, mesmo que outras dimensões passem.
3. Sem `FAIL` confirmado, qualquer lacuna/revisão/threshold não validado em requisito crítico conduz a `INSUFFICIENT EVIDENCE` e bloqueia `GO`.
4. Se requisitos críticos passarem e limitações residuais forem somente não críticas, decisão candidata é `GO WITH NOTES`; `GO` requer todos os gates aplicáveis satisfeitos sem nota material que restrinja o uso.
5. Registrar conflitos e evidências divergentes; não resolver por média, soma ou maioria de dimensões.
6. A decisão automática do futuro avaliador requer validação experimental dentro do domínio demonstrado; abstenção/revisão é válida e não pode ser suprimida para forçar uma classe.

Esta ordem é um contrato lógico candidato para revisão interna, não regra implementada nem validação empírica do avaliador.

## Thresholds, métricas e score

Na evidência atualmente disponível, **nenhum threshold de readiness está validado cientificamente**. FPS, tolerâncias Stage 1, cercas IQR/MAD, percentis, cobertura observada, confiança de modelo e similaridade de duplicata não viram cortes de decisão por reaproveitamento. Devem permanecer `THRESHOLD NOT YET VALIDATED` até estudo com população, tarefa, método, denominador e critérios de erro apropriados.

Métricas candidatas de qualidade técnica/perceptual, conteúdo linguístico, adequação temporal, cobertura, diversidade, qualidade de alvo, generalização e compatibilidade permanecem candidatos. Não foram medidos ou testados nesta parte. O futuro avaliador deve preservar falsos positivos/falsos negativos, calibração, abstenção, aceitação indevida, segmentação temporal e generalização como desfechos empíricos distintos, sem determinar corte aqui.

`Dataset Readiness Score 0–100 = NOT IMPLEMENTED / NOT VALIDATED`. Pesos e agregação numérica não são definidos nem calculados.

## Checkpoint interno e resultado atual

- **T023 concluída:** estados e decisões são contextuais, com definições, evidência mínima e limites.
- **T024 concluída:** thresholds não sustentados foram explicitamente mantidos como `THRESHOLD NOT YET VALIDATED`; nenhum corte proposto como validado.
- **T025 concluída:** precedência lógica qualitativa documentada; sem pesos, média, ranking ou score.
- **T026 concluída:** revisão interna confirmou ausência de saída global de readiness; evidência crítica insuficiente permanece explícita.
- A Parte 4 mantém `FAIL`/`TASK MISMATCH` somente para uso dos corpora locais inventariados como corpus único de tradução supervisionada.
- A Parte 5 mantém leakage readiness empírica como `INSUFFICIENT EVIDENCE`.
- A Parte 6 mantém capacidade de Libras/adequação gloss-free e compatibilidade de runtime como `INSUFFICIENT EVIDENCE`.
- Nenhuma decisão de uso de treino foi emitida para reconhecimento isolado ou representação visual; nenhuma decisão global de dataset foi produzida.

## Próximo passo

Consolidar na Parte 8 um report de evidências por contexto, sem score e sem promover estados documentais a resultados experimentais.
