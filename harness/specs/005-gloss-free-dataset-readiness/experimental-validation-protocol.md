# Protocolo experimental futuro — validador híbrido de readiness

**Estado:** protocolo planejado; estudo não iniciado.  
**Feature:** `005-gloss-free-dataset-readiness`  
**Limite:** não contém amostra selecionada, anotação, split, execução, métrica observada, threshold validado ou conclusão de eficácia.

## Perguntas e hipótese falsificável

1. Em vídeos não vistos de sinalizadores não vistos, o avaliador híbrido identifica requisitos determinísticos e conteúdo linguístico inadequado com menor taxa de aceitação indevida do que um baseline apenas determinístico, sem elevar falsos negativos além de níveis a definir com base em validação científica e uso pretendido?
2. A combinação de regras determinísticas, um componente visual e abstenção calibrada melhora a discriminação entre `PRESENT/ABSENT/MIXED/UNKNOWN`, identidade `LIBRAS/OTHER_SIGN_LANGUAGE/GESTURE_OR_MIME/UNKNOWN`, domínio e adequação task-specific, comparada aos componentes individuais?
3. As predições generalizam a sinalizadores não vistos e vídeos não vistos, e em quais subgrupos/condições o sistema deve abster-se?

Hipótese a testar, não conclusão: combinar evidência determinística verificável com modelo visual pode melhorar utilidade operacional, mas qualquer ganho só conta se medido contra referência humana independente, com custos de falso aceite/falso rejeite e incerteza apresentados separadamente. O modelo pode não generalizar ou não identificar conteúdo em Libras.

## População, unidades e escopo

- Fixar previamente tarefa, população de vídeos novos, versão de dados, perfil do modelo, protocolo, condições de aquisição e critérios de inclusão.
- Unidade de amostragem e decisão: vídeo. Segmentos temporais são aninhados no vídeo; quadros/janelas derivados não são observações independentes.
- População-alvo do avaliador: vídeos submetidos para triagem de readiness de Libras. O conjunto de validação precisa incluir casos que permitam distinguir atividade de sinalização, língua de sinais, Libras, gestos/mímica, conteúdo fora de domínio, composição mista e incerteza.
- Os corpora locais V-LIBRASIL e MINDS-Libras foram documentados como clipes de sinais isolados com classes, sem sentence target português no inventário local. Eles não sustentam, por si, experimento de readiness para treinamento de tradução contínua nem avaliação de métricas de tradução.
- Não assumir que distribuição ou rótulos históricos desses corpora representam a população de novos vídeos. A proveniência e permissões devem ser confirmadas antes da amostragem para estudo.

## Referência humana e anotação

A referência científica será produzida por pessoas com competência adequada em Libras e no domínio. O protocolo de anotação deve fixar versão, treinamento, rótulos permitidos, campos de intervalo, independência inicial dos julgamentos, registro de confiança/uncertainty, adjudicação, remuneração/consentimento e preservação da privacidade conforme requisitos institucionais. A composição mínima da equipe e a adjudicação ainda precisam ser aprovadas com especialista; não são simuladas neste documento.

Cada vídeo/intervalo deve permitir rótulos distintos para: (a) atividade de sinalização; (b) identidade linguística; (c) status de domínio/relevância para a tarefa; (d) adequação da unidade/supervisão ao objetivo downstream. Classificar Libras exige evidência humana; atividade detectada não basta. Adequação gloss-free requer em separado vídeo contínuo e target português legítimo quando a tarefa for tradução supervisionada. Predições automáticas, inclusive de Qwen3-VL, nunca formam sozinhas a referência.

Antes de usar referências em treino/validação, estimar concordância entre anotadores, tipos de desacordo e cobertura de classes; não transformar concordância em prova de verdade sem adjudicação e análise de validade. Se a anotação especializada não estiver disponível, a dimensão linguística permanece `INSUFFICIENT EVIDENCE` e não se treina nem avalia o componente linguístico.

## Baselines e sistema sob teste

Comparar, em condições idênticas e com os mesmos grupos de avaliação:

1. **Regras determinísticas:** integridade, provenance, schema, target declarado e metadados que possam ser verificados sem interpretação audiovisual. Não classificam Libras.
2. **Componente visual candidato:** perfil e revisão do modelo fixados antes do estudo; prompts/configuração e sampling versionados. Predição multimodal permanece hipótese.
3. **Sistema híbrido:** regras determinísticas + componente visual + política de confiança/abstenção. A contribuição de cada componente deve ser isolada.
4. **Referência humana adjudicada:** gold de avaliação independente; não treinar, selecionar thresholds e reportar desempenho sobre o mesmo subconjunto.

Um operador humano de anotação não é baseline automático e a revisão de casos incertos não altera retroativamente a avaliação principal sem registrar protocolo de adjudicação.

## Leakage, grupos e desenho

Usar o estimando primário da Parte 5: sinalizadores de avaliação não vistos no treino/calibração. Manter todos os vídeos/intervalos e derivados de um mesmo sinalizador/vídeo agrupados. Quando targets textuais existirem em estudo futuro de tradução, auditar sobreposição de sentenças e separar equivalentes conforme método previamente documentado. Auditar duplicatas exatas/aproximadas, sessão/origem/captura e versões antes da alocação. IDs locais de corpora distintos não são cruzados sem evidência de identidade.

A divisão treino/calibração/teste será definida somente após anotação, auditoria de grupos e plano estatístico. Nenhum split é materializado nesta especificação. Seleção de tamanho amostral precisa de cálculo de precisão/poder com prevalências e custo de erros relevantes, estimados sem usar o conjunto final de teste. Nenhum número de amostras ou proporção é fixado aqui.

## Desfechos e análise

Reportar separadamente, com denominadores, intervalos de confiança e estratificação pertinente:

- Falsos positivos e falsos negativos para atividade, identificação de Libras, domínio e adequação, cada qual como alvo distinto; taxa de aceitação indevida de vídeos inadequados e taxa de rejeição indevida de vídeos adequados.
- Sensibilidade/recall, especificidade, precisão e curvas apropriadas por rótulo, quando as definições e prevalência permitirem; sem eleger uma única métrica para todos os custos.
- Calibração de confiança e risco-cobertura para a política de abstenção; taxa de abstenção e taxa de encaminhamento a `REVIEW`.
- Segmentação: qualidade de detecção de intervalos e erro de fronteira/overlap como candidatos; tolerâncias temporais dependem de validação e continuam sem threshold.
- Generalização para sinalizadores/vídeos não vistos e diferenças entre corpora/condições de captura, sem inferir causas a partir de associação.
- Análise de incerteza, casos `MIXED/UNKNOWN`, falhas de decodificação e cobertura do sistema. Resultados em subgrupos com pouca referência permanecem inconclusivos.

Definir antes do teste final critérios de seleção de modelo e thresholds para decisões/abstenção com base em evidência, custos e domínio. Calibração e escolha de threshold não podem usar o conjunto de teste final. Thresholds, métricas-alvo e margens de aceitação permanecem `THRESHOLD NOT YET VALIDATED` até esse protocolo ser executado e revisado.

## Validação downstream e critérios de interrupção

A relação entre readiness do avaliador/dataset e desempenho de um tradutor exige dataset de tradução contínua com targets portugueses alinhados e validáveis, protocolo de tradução independente, controles e baseline de tarefa. Os corpora locais atualmente inventariados não satisfazem esse requisito como corpus único. Apenas após um corpus apto ser identificado e o estudo ser aprovado, poderá ser comparada a previsão de readiness com desfechos downstream de tradução (por exemplo, métricas adequadas à tarefa, sempre com análise humana/linguística quando necessária). BLEU/ROUGE não serão inferidos nem usados como prova isolada de qualidade da tradução ou validade de Libras.

Pausar o componente linguístico se faltar anotação humana especializada; pausar downloads ou custos novos até autorização; bloquear acesso/transformação que arrisque originais; reportar qualquer decisão crítica que permaneça sem fundamento. Testes unitários/sintéticos podem testar contratos e abstenção antes, sem alegar validade científica sobre vídeo real.

## Critérios de sucesso e decisão

Critérios operacionais de sucesso (taxas máximas de falso aceite/falso rejeite, cobertura mínima, generalização aceitável, condição de calibração/abstenção e desempenho de segmentação) serão definidos após caracterizar a população, o custo de erro e a precisão amostral, com especialista e validação metodológica. Não inventar cortes. O sistema só pode afirmar automação dentro da região de suporte empiricamente demonstrada; fora dela deve indicar `REVIEW`/`INSUFFICIENT EVIDENCE`.

A liberação de produto exige evidência em teste independente, análise dos erros, rastreabilidade de versão/provenance, critérios internos atendidos e limites visíveis. Não há aprovação ou desempenho implícito neste plano.
