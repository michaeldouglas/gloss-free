# Parte 6 — Perfil de compatibilidade multimodal

**Estado:** checkpoint interno documental concluído; compatibilidade empírica e capacidade linguística `INSUFFICIENT EVIDENCE`  
**Tarefas:** T020–T022  
**Perfil de referência:** `qwen3-vl-8b-instruct@0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`  
**Escopo:** confronto de documentação oficial com requisitos e metadados publicados. Nenhum peso foi baixado; não houve inferência, instalação, benchmark ou teste com vídeos.

## Escolha e versionamento do perfil

Qwen3-VL-8B-Instruct foi selecionado como perfil multimodal de referência inicial, opcional e substituível, por oferecer modalidade visual/vídeo documentada e um checkpoint identificável. O perfil está fixado à revisão `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b` do repositório oficial `Qwen/Qwen3-VL-8B-Instruct`; a página consultada informa licença Apache-2.0. A licença do modelo não substitui a verificação das licenças e permissões dos corpora.

A documentação do repositório upstream Qwen3-VL informa suporte a vídeo local ou URL, seleção de amostragem por FPS/frames, limites de pixels e processamento por `transformers` com utilitários de vídeo. A mesma documentação indica `transformers >= 4.57.0` e descreve backends de decodificação, recomendando TorchCodec; dependências e versões efetivamente suportadas no ambiente da aplicação não foram instaladas nem verificadas. A documentação menciona fallback do `torchvision` e restrições de instalação do `decord` fora de Linux. O artefato final deve testar a combinação concreta de sistema operacional, FFmpeg e backend antes de declarar compatibilidade operacional.

Fontes primárias:

- [QwenLM/Qwen3-VL README](https://github.com/QwenLM/Qwen3-VL/blob/main/README.md) — modalidade vídeo, amostragem, orçamento de pixels, processador e backends.
- [Qwen/Qwen3-VL-8B-Instruct, revisão fixada](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b) — identidade do checkpoint e metadados/licença.
- [Qwen3-VL Technical Report](https://arxiv.org/abs/2511.21631) — descrição técnica da família; resultados do relatório não são evidência de desempenho em Libras.

## Matriz requisito × evidência × estado

| Requisito | Evidência publicada do corpus/uso | Documentação versionada do perfil | Estado e limite |
|---|---|---|---|
| Entrada de vídeo | Stage 1/2 documentam vídeos locais e metadados técnicos; Partes 3–4 registram vídeo como unidade e limitações perceptuais/linguísticas. | README oficial descreve vídeo como entrada e processamento pelo processor/utilitários Qwen-VL. | **Compatibilidade de formato plausível, ainda não testada** no runtime local. Não demonstra qualidade de percepção. |
| Codec/decodificação | Stage 2 reporta H.264 nos dois corpora; relatórios técnicos descrevem metadados de arquivo. | O reader depende de backend e, no caso TorchCodec, FFmpeg; comportamento depende das versões instaladas. | **`INSUFFICIENT EVIDENCE` operacional**: codec informado não comprova decodificação em todos os arquivos nem a combinação de dependências local. |
| Resolução | Distribuições de resolução e aspecto constam na evidência Stage 2 por dataset. | Processor documenta limites configuráveis de pixels por quadro/vídeo. | **Não comparado a limite universal**, pois o orçamento deve ser configurado por execução e depende de memória/contexto; nenhum corte de resolução é aprovado. |
| Duração e contexto temporal | Stage 2 documenta distribuições de duração e número de quadros. | O README permite amostragem por FPS ou lista de frames e orçamento total de pixels/tokens. O relatório técnico descreve contexto longo. | **`INSUFFICIENT EVIDENCE` de suficiência temporal**: não foi medido quantos frames seriam retidos nem se gestos, transições e pistas não manuais sobreviveriam. |
| Saída e estrutura | Tradução supervisionada requer pares vídeo contínuo–sentença portuguesa; o inventário local não os identificou. | Instruct gera texto; exemplos de vídeo recebem uma solicitação textual. | **Não compatível como tradutor demonstrado**; não há schema validado de anotação de Libras, calibração, segmentos temporais ou decisão de readiness. Texto gerado não é referência científica. |
| Libras e conteúdo no domínio | Não há anotação linguística de referência Stage 1/2 nos documentos consultados. | A documentação apresenta capacidades visuais gerais e benchmarks de outras tarefas/idiomas, sem validação de sinalização em Libras nestes corpora. | **`INSUFFICIENT EVIDENCE`** para detecção de sinalização, identificação de Libras, domínio e adequação gloss-free. Não substitui referência humana especializada. |
| Recursos/execução local | Nenhuma inferência/benchmark foi executado nesta parte. | Checkpoint 8B e arquivos/metadados do repositório são identificáveis; README lista dependências e opções de backend. | **`INSUFFICIENT EVIDENCE`** para memória, latência, throughput, dispositivo e custo operacional no hardware da aplicação. Tais propriedades exigem validação autorizada e documentada. |
| Licença | Licenças dos dados precisam ser rastreadas por corpus e finalidade. | Metadados do repositório do checkpoint indicam Apache-2.0. | Licença do modelo não concede direitos sobre dados nem valida conteúdo/saídas; revisão jurídica do uso específico não foi feita. |

## Interpretação e limites

Este é somente um perfil de compatibilidade técnica candidato para planejar o avaliador híbrido. Ele não estabelece que Qwen3-VL entende Libras, detecta sinalização, identifica língua ou decide adequação para tradução gloss-free. Compatibilidade com modalidade, extensão/capacidade de vídeo ou tamanho de contexto não é evidência de desempenho linguístico. Predições futuras de um modelo multimodal serão saídas do avaliador, não rótulos gold; integração híbrida exige validação independente contra referências humanas e regras determinísticas rastreáveis.

A revisão é temporal: documentação, disponibilidade do checkpoint, APIs e versões podem mudar. Antes de uma implementação, registrar a revisão exata consultada e validar dependências no ambiente `uv` existente. Não baixar checkpoint nem novo dataset sem a autorização aplicável ao gasto/transferência; esta tarefa não requer nenhum download.

## Tarefas e checkpoint

- **T020 concluída:** perfil opcional fixado a uma revisão de checkpoint e fontes oficiais; arquitetura permanece aberta a outros perfis.
- **T021 concluída:** modalidade, codec/decodificação, resolução, duração/sampling, saída, Libras e requisitos operacionais mapeados com estados e limites.
- **T022 concluída:** revisão interna confirmou que compatibilidade de formato não é desempenho e propriedades não testadas permanecem `INSUFFICIENT EVIDENCE`.
- **Compatibilidade linguística e de runtime:** não validada.
- **Fine-tuning, inferência, downloads, benchmark e score:** não executados.
- **Dataset Readiness Score:** `NOT IMPLEMENTED / NOT VALIDATED`.

## Próximo passo

Avançar à Parte 7 para formalizar decisões contextuais sem score e sem thresholds não validados. Essa etapa não deve emitir decisão global de readiness quando faltarem evidências críticas.
