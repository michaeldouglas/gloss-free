# Parte 4 — Adequação da unidade supervisora à tarefa

**Estado:** checkpoint interno concluído  
**Data:** 2026-12-06  
**Tarefas:** T013–T016  
**Escopo de inventário:** arquivos e documentação locais dos 4.886 vídeos já adquiridos, schemas de `annotations.csv` e dicionário Stage 2. Nenhum vídeo aberto, nenhum download ou alteração de dados. A auditoria não declara ausência de qualquer material remoto externo ao escopo local inventariado.

## Fontes e proveniência observadas

| Dataset | Fonte de anotação local | Campos/escopo documentado | SHA-256 de `annotations.csv` | Leitura funcional |
|---|---|---|---|---|
| V-LIBRASIL | `app/data/raw/v-librasil-raw/annotations.csv`; `README.md`; `error.csv`; manifest Stage 1 | Header: `video_id, video_name, class, user_id, width, height, fps, url_page, url_download`. O README define um vídeo como execução de um único sinal e `class` como label de classificação de sinal isolado. | `7BCE21C874C12279C0C22C1A2318B5F1845DBE0714A30AAD714382C246C3144E` | Rótulo lexical/classe e metadados; `url_page`/`url_download` são proveniência, não alvo textual de sentença. |
| MINDS-Libras | `app/data/raw/minds-libras-raw/annotations.csv`; `README.md`; `annotations.py`; manifest Stage 1 | Header: `video_id, video_name, class, user_id, width, height, fps`. README descreve reconhecimento de sinais isolados, um sinal por vídeo; script gerador define os mesmos campos. | `E96C41F71056B23101A76ADCCAE9C5EB0E9D062B4CEF8210AAFF41C2D333A549` | `class` é label de classificação isolada; não há coluna de frase-alvo nem associação vídeo–sentença neste schema. |

O dicionário analítico do app descreve `class` como categoria do sinal, `user_id` como agrupamento de sinalizador/articulador e propriedades técnicas. O fechamento Stage 1 reconcilia os manifests correspondentes com 4.086 linhas V-LIBRASIL e 800 MINDS-Libras. Os SHA-256 acima identificam os CSVs locais consultados nesta auditoria; não substituem os fingerprints canônicos dos manifests.

O inventário confirma que, **no escopo local adquirido e descrito**, os CSVs e documentos disponíveis não fornecem target textual de sentença em português. `class` não pode ser reinterpretada como tradução de sentença: as fontes descrevem vídeos de sinais isolados e classificação por sinal. Ausência de campo em todo material remoto não é inferida. Se outro artefato local ou licença válida revelar pares vídeo–sentença, será necessário reabrir este inventário com origem, escopo, hash e unidade explícitos.

## Matriz dataset × tarefa × supervisão

| Tarefa pretendida | Unidade/target necessário | V-LIBRASIL | MINDS-Libras | Limite/estado |
|---|---|---|---|---|
| Representação visual | Vídeo; tarefa de aprendizado e protocolo de generalização declarados | Estrutura de vídeos e metadados existe; qualidade perceptual permanece sem medida. | Estrutura de vídeos e metadados existe; qualidade perceptual permanece sem medida. | Compatibilidade visual potencial não equivale a qualidade demonstrada; `INSUFFICIENT EVIDENCE` para readiness perceptual. |
| Reconhecimento de sinal isolado | Clipe de um sinal + classe validada | Documentado como reconhecimento lexical isolado; `class` funciona como label de classe na fonte. | Documentado como reconhecimento lexical isolado; `class` funciona como label de classe na fonte. | Condicionado à validação semântica da classe e ao protocolo; a evidência documental não valida cada rótulo em vídeo. Target de sentença textual: `NOT APPLICABLE` para a tarefa de classificação isolada, pois não é requisito dessa tarefa. |
| Reconhecimento contínuo | Sequência contínua + supervisão temporal compatível | O corpus documentado é clipe de sinal isolado; não há schema de sequência contínua. | O corpus documentado é clipe de sinal isolado; não há schema de sequência contínua. | `TASK MISMATCH` como corpus único de reconhecimento contínuo no escopo documentado; não implica que os vídeos não possam ter outro uso. |
| Tradução gloss-free supervisionada Libras → português | Vídeo contínuo de Libras + sentença-alvo portuguesa pareada e proveniente de anotação verificável | Schema local sem target textual; documentos caracterizam sinal isolado e classe. | Schema local sem target textual; documentos caracterizam sinal isolado e classe. | Requisito de target supervisionado não atendido no escopo adquirido; `FAIL`/`TASK MISMATCH` como corpus único de tradução. Não classificar como `NOT APPLICABLE` e não aprovar por ausência de tradução. |
| Fine-tuning multimodal de vídeo | Unidade, formato de instrução/saída, modelo e protocolo versionados | Nenhum target multimodal/instrução identificado no schema auditado. | Nenhum target multimodal/instrução identificado no schema auditado. | Modelo e formato não especificados; `INSUFFICIENT EVIDENCE`. |

`NOT APPLICABLE` só é usado quando a tarefa demonstravelmente não pede texto-alvo, como classificação de sinal isolado. Quando uma tarefa supervisionada de tradução requer sentença portuguesa e o escopo adquirido não a fornece, o resultado é requisito não atendido (`FAIL`/`TASK MISMATCH`). Se a cobertura do inventário for incompleta para outra fonte candidata, usar `INSUFFICIENT EVIDENCE` até completar a proveniência.

## Evidência científica e interpretação

- Os datasets locais e seus documentos descrevem tarefas de reconhecimento de sinal isolado, não tradução de sequência. Esta é uma afirmação sobre o corpus adquirido/documentado, não sobre a língua Libras em geral.
- O artigo da MINDS-Libras e os materiais primários do V-LIBRASIL sustentam a finalidade declarada de reconhecimento; os trabalhos de WLASL e Multi-Cue também distinguem reconhecimento lexical isolado de tarefas contínuas. A evidência externa reforça a semântica da tarefa, mas não amplia o inventário local nem transforma uma classe em frase. Referências primárias e limites constam em [research.md](research.md).
- Lin et al. descrevem tradução gloss-free sem anotações de gloss, ainda com supervisão textual. Portanto, “gloss-free” não significa ausência de sentença-alvo. Nenhuma métrica ou threshold numérico é inferido destas fontes.

## Tarefas e checkpoint interno

- **T013 concluída:** unidade vídeo/clipe + classe isolada diferenciada de sequência contínua e par vídeo–sentença.
- **T014 concluída:** inventário local por dataset documentado com caminhos e hashes dos CSVs; nenhum download ou material remoto foi presumido.
- **T015 concluída:** schemas e docs não mostram target de sentença em português no escopo local; target ausente para tradução supervisionada é requisito não atendido; target não é requisito para classificação isolada.
- **T016 concluída:** conferência interna dos estados contra AC-003–AC-005 e contrato; limites do escopo e possibilidade de reabertura registrados.
- **Dependência especializada:** se futuramente houver pares textuais ou se uma tarefa exigir validar adequação semântica da tradução/conteúdo em Libras, será necessária referência humana especializada. Nenhuma anotação foi criada nesta parte.

## Resultado

**Task fit para tradução gloss-free supervisionada:** `FAIL`/`TASK MISMATCH` para usar os datasets locais como corpus único, pois os vídeos e labels documentados são de sinais isolados e o inventário de targets não contém sentença-alvo portuguesa.  
**Readiness global dos datasets:** não emitida. Uso isolado, representação visual, conteúdo linguístico e compatibilidade de modelo continuam separados e condicionados aos respectivos critérios.  
**Score:** `Dataset Readiness Score = NOT IMPLEMENTED / NOT VALIDATED`.

