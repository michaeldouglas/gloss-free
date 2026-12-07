# Parte 5 — Leakage e protocolo de generalização

**Estado:** checkpoint interno concluído para a definição documental; prontidão empírica de leakage `INSUFFICIENT EVIDENCE`  
**Tarefas:** T017–T019  
**Escopo:** definir estimandos e uma auditoria futura, avaliando apenas a evidência documental já disponível. Nenhum split, índice de treino/validação/teste, busca de duplicata ou alteração de dados foi criado.

## Estimandos separados

### Avaliador de readiness (objetivo desta feature)

O estimando primário para a validação científica do futuro avaliador é seu desempenho em **vídeos não vistos de sinalizadores não vistos**, quando IDs de sinalizador confiáveis estiverem disponíveis. A unidade independente de alocação futura é o sinalizador, não frame, janela ou clipe isolado. Essa escolha corresponde ao objetivo declarado de automatizar a avaliação de vídeos novos e reduz a possibilidade de medir apenas familiaridade com pessoas vistas durante o treinamento.

Como análise secundária, poderá ser reportado o desempenho em vídeos novos de sinalizadores conhecidos, desde que separado e claramente nomeado como cenário intra-sinalizador. Essa análise não substitui o resultado primário de sinalizadores não vistos. Em ambos os cenários, a unidade de avaliação e referência é o vídeo; frames e segmentos temporais ficam agrupados sob o vídeo e não são tratados como observações independentes.

Se o `user_id` estiver ausente, inconsistente ou não puder ser interpretado como identidade estável no escopo do dataset, a avaliação de generalização a sinalizadores novos não pode ser alegada. Não se devem inferir identidades iguais entre corpora a partir de IDs locais com o mesmo valor.

### Futura tradução gloss-free

O protocolo de avaliação de um futuro modelo de tradução precisa ser especificado para a população e a tarefa correspondentes, incluindo generalização para sinalizadores não vistos e, quando houver repetição de sentenças, controle explícito de sobreposição de sentenças entre partições. Este documento não define configuração de treino/teste para tradutor, pois os corpora locais inventariados não contêm unidade contínua pareada com sentença portuguesa. Nenhuma conclusão sobre desempenho de tradução é produzida.

## Auditoria futura de leakage

| Risco | Evidência/verificação futura | Grupo ou vínculo que deve ser mantido junto | Estado atual |
|---|---|---|---|
| Sinalizador repetido | Validar semântica e completude do ID; detectar IDs compartilhados entre partições candidatas | `user_id` dentro de cada corpus e vídeo associado | O campo consta nos dois schemas; identidade semântica e suficiência como identificador não foram validadas por anotação. |
| Duplicatas exatas | Hashes de arquivo e reconciliação de IDs/fontes | Mesmo arquivo/conteúdo e derivados conhecidos | Não executado nesta parte. |
| Quase duplicatas | Método versionado em níveis de arquivo/quadro/trecho, avaliação de precisão/recall da detecção e revisão de casos ambíguos | Clipes/trechos que representem o mesmo conteúdo ou gravação | Não executado; similaridade e parâmetros permanecem `THRESHOLD NOT YET VALIDATED`. |
| Mesma classe ou conteúdo | Frequências e presença de classes por partição para análise de cobertura; classe repetida não é, por si só, leakage | Classe/instância semântica conforme estimando | Metadados Stage 2 descrevem `class × user_id`; não identificam todas as instâncias semânticas equivalentes. |
| Origem, sessão ou gravação compartilhada | Inventariar IDs de sessão, origem, captura e relações de versões; comparar fontes | Sessão, cenário de captura, gravação e seus derivados | Os schemas locais revisados não definem identificador de sessão/captura suficiente; vínculos permanecem desconhecidos. |
| Sobreposição de sentença-alvo | Quando houver pares vídeo–texto: normalização versionada, comparação exata e aproximada, auditoria de duplicatas e revisão linguística dos matches | Sentença/target e variantes reconhecidas como equivalentes pelo protocolo | Não aplicável ao schema local atualmente inventariado; não há target de sentença nele. Fontes futuras não inventariadas continuam desconhecidas. |
| Dependência entre observações | Manter vídeo como unidade; agrupar quadros, segmentos, crops e derivados pela origem | Vídeo original e todos os seus derivados | Regra especificada; aplicação a dados/splits ainda não executada. |

Não serão atribuídos cortes de similaridade, tolerâncias ou proporções de leakage por conveniência. Qualquer threshold de deduplicação ou regra de equivalência de sentença requer validação no domínio e registro do método, parâmetros, falsos matches e misses. Ausência de um identificador no schema não prova ausência da relação subjacente.

## Evidência local já disponível e limites

- Os schemas locais de `annotations.csv` incluem `video_id`, `class` e `user_id` em ambos os corpora; as demais colunas variam. O inventário e hashes desses CSVs estão em [part-4-task-fit.md](part-4-task-fit.md).
- A documentação Stage 2 publica cruzamentos de classe e sinalizador por corpus; essa estatística descritiva não valida independência entre vídeos nem demonstra que IDs sejam identidades estáveis.
- Stage 1 documenta integridade/reconciliação conforme seu contrato. Unicidade de um identificador naquele contrato não equivale a deduplicação visual nem a ausência de gravações relacionadas.
- A documentação local examinada não fornece IDs suficientes de sessão/captura, pares de sentença para tradução, nem auditoria de duplicatas exatas/aproximadas entre corpora.
- A referência primária de [Artiaga et al. (2025)](https://aclanthology.org/2025.findings-emnlp.997/) analisa modelos e corpora específicos (CSL-Daily e PHOENIX14T) e reporta risco de dependência de sinalizador e sobreposição de sentenças. Isso sustenta a necessidade de declarar estimandos e auditar essas relações; não demonstra que os mesmos efeitos ou duplicatas existam em V-LIBRASIL ou MINDS-Libras.

## Resultado e checkpoint

- **Protocolo definido:** avaliação primária do futuro avaliador por grupos de sinalizadores não vistos, com cenário intra-sinalizador apenas como análise secundária; vídeo é a unidade e derivados ficam agrupados.
- **Auditoria empírica de leakage:** `INSUFFICIENT EVIDENCE`. Não foram procuradas duplicatas, quase duplicatas, sessões compartilhadas ou dependências por inspeção audiovisual ou algoritmo.
- **Readiness de tradução:** permanece `FAIL`/`TASK MISMATCH` para uso dos corpora locais inventariados como corpus único de tradução supervisionada, conforme Parte 4; o protocolo da futura tarefa não foi materializado.
- **Splits:** nenhum foi criado, alterado ou proposto como arquivo executável.
- **Score:** `Dataset Readiness Score = NOT IMPLEMENTED / NOT VALIDATED`.
- **T017 concluída:** estimandos primário e secundário e suas unidades/grupos foram explicitados.
- **T018 concluída:** matriz de auditoria futura e parâmetros/thresholds pendentes foram definidos, sem executar detecção.
- **T019 concluída:** evidência documental disponível foi avaliada e a prontidão empírica permaneceu `INSUFFICIENT EVIDENCE`; checkpoint interno registrado sem produzir splits.

## Próximo passo

Avançar à Parte 6 para selecionar um perfil técnico versionado e confrontar documentação oficial com os metadados existentes. Isso não autoriza inferência, teste de desempenho ou chamada de compatibilidade linguística.
