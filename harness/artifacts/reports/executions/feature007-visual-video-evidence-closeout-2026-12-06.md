# Feature 007 — Visual Video Evidence: Parte 2

**Data:** 2026-12-06  
**Branch:** `feature/007-perceptual-video-readiness`  
**Estado da feature:** `Draft` — gate de revisão humana; a Parte 3 não foi iniciada.

## Resultado

A Parte 2 entrega uma extensão opt-in da inspeção de um único vídeo. `libras video inspect` pode recolher observações candidatas por frame de blur (`lavfi.blur`) e luminância (`YMIN`, `YLOW`, `YAVG`, `YHIGH`, `YMAX`) com índice, timestamp, amostragem configurada e proveniência do FFmpeg. O relatório foi versionado para schema `1.1` e preserva o contrato técnico da feature 006.

`--visual-candidates` é opt-in. A taxa `--sample-fps` e as observações são parâmetros/resultados exploratórios, não thresholds científicos. Ausência, valor malformado, timeout e falha de ferramenta não são convertidos em zeros nem em aprovação. Nenhum frame é salvo. A verificação de SHA-256 e metadados do arquivo de entrada ocorre ao redor das duas inspeções.

A saída não fornece score, peso, limiar, decisão `GO`, qualidade perceptual validada, avaliação de enquadramento/visibilidade/oclusão/continuidade, atividade de sinalização, identificação de Libras ou adequação à tradução gloss-free. A dimensão `perceptual_quality` fica `NOT EVALUATED`; as dimensões regionais e linguísticas/tarefa permanecem `NOT EVALUATED` ou `INSUFFICIENT EVIDENCE` conforme o contrato.

## Tarefas concluídas e evidências

| Tarefas | Evidência |
|---|---|
| T001–T004 | Confirmação de interfaces e contrato; casos de schema, status, proveniência, ausência de score/decisão; exemplos JSON revisados contra modelo e contrato. |
| T005–T009 | Parser e adaptador FFmpeg shell-free; testes de blocos múltiplos, valores, ausências, linhas malformadas, timestamps repetidos, timeout, executável/filtro ausente, saída não zero e diagnóstico sanitizado. |
| T010–T011 | Relatório versionado e testes que mantêm conteúdo, regiões e tarefa não avaliados; hash de entrada idêntico antes/depois. |
| T012–T014 | CLI existente estendida em português, opções opt-in, estados de erro, schema `1.1` e contratos/quickstart atualizados. |
| T015 | Foco: `uv run python -m unittest discover -s dataset/tests -p 'test_video_*.py' -v` (26 testes, passou); `uv run python -m unittest discover -s dataset/tests -p test_cli.py -v` (14 testes, passou). Suíte integral: `uv run python -m unittest discover -s dataset/tests -v` (95 testes, passou). |
| T016 | `bun run core/scripts/verify-harness.ts prepare` passou; `bun run check` passou. |
| T017 | `graphify update .` concluiu no grafo canônico, sem encerrar processo ou remover lock. Query subsequente localizou as relações da inspeção visual/CLI. |
| T018 | Revisão interna FR-001–FR-014 e SC-001–SC-006 registrada abaixo. |

### Revisão de aceitação

- **FR-001–FR-003:** caminho único explícito; cadeia com amostragem registrada; blur/luminância por frame e proveniência expostos.
- **FR-004, FR-006–FR-008:** valores rotulados como candidatos; dimensões perceptuais, regionais, linguísticas e de tarefa seguem não avaliadas; sem score, threshold ou `GO`.
- **FR-005, FR-012:** indisponibilidade, timeout, erro e dados malformados têm status explícito e diagnóstico sanitizado; falhas relevantes retornam erro/não zero.
- **FR-009–FR-010:** nenhum download, inferência, treino, varredura de corpus ou mudança de dataset foi executado; testes usaram arquivos temporários; conteúdo original não foi alterado.
- **FR-011, FR-013–FR-014:** JSON versionado, CLI em português, testes determinísticos via `uv`, aplicação Python existente e arquitetura flat híbrida.
- **SC-001–SC-006:** parser/relatório e metadados são testados com fakes; casos ausentes/erro não inventam medidas; hash é comparado antes/depois; dimensões não avaliadas e ausência de score/decisão são verificadas; suíte offline passou.

## Verificações científicas e limites

- FFmpeg/ffprobe não estão disponíveis no `PATH` deste host. Os testes usam respostas controladas; a execução real contra uma instalação FFmpeg compatível permanece por verificar.
- Portanto, compatibilidade do formato real emitido pela versão local, relação entre os valores candidatos e legibilidade de Libras, thresholds e qualquer capacidade de predição não foram demonstrados.
- Nenhum vídeo do V-LIBRASIL ou MINDS-Libras foi aberto ou analisado; nenhum dos 4.886 vídeos, dataset, manifesto, fingerprint ou resultado canônico das Etapas 1–2 foi alterado nesta etapa.
- Não houve inferência, treinamento, anotação, split, download, cálculo de score ou implementação do modelo de tradução.
- As observações candidatas não são evidência científica de readiness e não podem aprovar, por si, um vídeo para tradução gloss-free.

## Graphify

A atualização concluiu com **16.628 nós, 59.251 arestas e 517 comunidades** no `harness/graphify-out/`. Graphify criou backup dos cinco arquivos curados em `graphify-out/2026-12-06/`, preservando o histórico. A atualização reportou **52 avisos de extração**, incluindo 26 nós de código do app sem `source_file` e 26 sem `label`; a atualização do grafo foi concluída, mas esses avisos ficam registrados para investigação separada. O refresh foi feito após as alterações de código. As últimas alterações documentais de fechamento e checkboxes não foram submetidas à extração semântica: o fluxo incremental as classifica como documentos e pode enviar conteúdo para extração por LLM, com possível consumo financeiro. Esse refresh permanece pendente até haver autorização de eventual custo. Não havia processo/lock Graphify ativo antes da atualização. Nenhum processo foi encerrado e nenhum lock foi removido.

## Decisão

**Parte 2: `READY FOR HUMAN REVIEW`.** A feature permanece em `Draft`, aguardando o gate humano definido para este ponto. O goal global permanece ativo. A Parte 3 e qualquer etapa de anotação ou validação científica não foram iniciadas.
