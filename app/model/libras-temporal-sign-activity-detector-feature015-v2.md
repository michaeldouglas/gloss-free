# Modelo experimental de identificação de Libras (Feature 015 v2)

Esta evolução mantém a mesma linha e o mesmo destino planejado do [modelo de atividade de sinalização](https://huggingface.co/mdba/libras-temporal-sign-activity-detector). A revisão v2 combina o detector temporal anterior com um cabeçote de conteúdo treinado para separar exemplos preliminares de sinais isolados de candidatos fracos de ações e gestos.

> **Estado atual:** experimental, não validado cientificamente e ainda não publicado. Esta página descreve o artefato local. Os pesos v2 não estão disponíveis no Hugging Face enquanto a revisão dos direitos dos dados estiver pendente.

## O que o resultado significa

`LIBRAS_EVIDENCE` indica que uma ou mais janelas se parecem com exemplos isolados rotulados como Libras nos conjuntos de treino. Não confirma identidade linguística de Libras. O detector de atividade e o cabeçote de conteúdo são evidências distintas; atividade sozinha não identifica uma língua.

Os scores são saídas brutas não calibradas, não percentuais de certeza. As janelas são candidatas temporais, não fronteiras de sinais ou glosas. O modelo não verifica alvos textuais e não decide adequação para tradução gloss-free.

## Dados e avaliação experimental

O treino v2 reutilizou a partição congelada do V-LIBRASIL e MINDS-Libras, candidatos de ação do HMDB51 e 148 vídeos de treino do IPN Hand. Os 52 vídeos oficiais de teste IPN ficaram fora do ajuste e da escolha de hiperparâmetros. Os vídeos e rótulos IPN são candidatos fracos de gesto HCI/background, não referência humana especializada.

No teste por vídeos agrupados, a matriz contra rótulos preliminares/fracos foi `[[387, 78], [0, 1449]]`, na ordem `[candidato negativo fraco, positivo preliminar]`. Entre os candidatos negativos, 50/52 do IPN e 28/413 do HMDB51 foram marcados positivos. Isso mostra que gestos comuns ainda não estão bem separados. São contagens de desacordo com rótulos de origem, não medidas científicas de falso positivo em Libras.

Uma inferência pela CLI no vídeo oficial de teste `1CM1_1_R_#217.avi` gerou `LIBRAS_EVIDENCE` em nove janelas, apesar de o componente de atividade não encontrar um intervalo candidato. O relatório preserva hash, scores e limitações em `data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/run-v2/heldout-ipn-test-video-inference.json`.

## Artefato local

- Pesos do cabeçote: `libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib`
- Metadados, hashes e proveniência: arquivo `.json` com o mesmo nome-base
- Schema: `temporal-landmark-flow-v1` (19 valores por janela)
- SHA-256 dos pesos: `d1dafd592b19774c8f61bc731fbe4a950b1e4ffc09b250f4325b493afecedf12`
- Detector de atividade usado em conjunto: checkpoint Feature 014 preservado separadamente

## Licenças e publicação

IPN Hand e HMDB51 indicam CC BY 4.0 nos registros consultados. Os termos localizados para V-LIBRASIL restringem redistribuição dos dados e não autorizam explicitamente pesos derivados; a correspondência do subset local de MINDS-Libras com o registro Zenodo ainda precisa ser demonstrada. Por isso, a revisão v2 permanece local e não foi enviada ao Hugging Face. Não inclui vídeos, quadros nem trechos dos conjuntos.

Quando a revisão de direitos for resolvida, o destino planejado é atualizar o repositório existente [mdba/libras-temporal-sign-activity-detector](https://huggingface.co/mdba/libras-temporal-sign-activity-detector), mantendo a mesma URL e a versão anterior identificada.


## Tentativa de balanceamento por fonte

Uma v3 local foi treinada com peso total igual por conjunto dentro de cada classe de supervisão. Ela teve balanced accuracy 0,762 contra rótulos fracos na validação (a v2: 0,964), e marcou 51/52 candidatos IPN e 194/413 candidatos HMDB como exemplos de sinais. Essa política não foi selecionada. Como a hipótese surgiu após observar erros IPN da v2, os resultados v3 no mesmo teste são diagnósticos pós-hoc, não uma avaliação independente. O artefato v3 e seu relatório ficam preservados ao lado da v2.


O fluxo de pasta também foi executado localmente em um diretório de um vídeo de teste IPN, usando um hard link para não alterar o original. A CLI gerou um relatório consolidado com uma linha. O estado foi `LIBRAS_EVIDENCE`; por se tratar do mesmo candidato fraco IPN, isso confirma o funcionamento da CLI, mas também mantém visível o erro de conteúdo observado.
