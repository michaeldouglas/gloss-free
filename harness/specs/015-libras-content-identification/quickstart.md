# Quickstart: Identificação experimental de conteúdo Libras

Este guia descreve o estado executável local da Feature 015 e a v2 publicada em `mdba/libras-temporal-sign-activity-detector`. A publicação usa o mesmo repositório e URL da versão anterior; a revisão de direitos dos dados de treino permanece pendente, e a v2 continua experimental, sem validação científica independente.

## Preparar o ambiente

Na pasta `app/`, sincronize pelo `uv` e execute os testes determinísticos:

```powershell
uv sync
uv run python -m unittest discover -s dataset/tests -v
```

A inferência da aplicação usa o extrator MediaPipe e FFmpeg/imageio-ffmpeg conforme as dependências declaradas em `pyproject.toml`. Os arquivos de tarefa do MediaPipe e o checkpoint temporal de atividade precisam estar disponíveis na árvore local de modelos. A aplicação preserva `data/raw/` como somente leitura.

## Validar um vídeo

```powershell
uv run libras modelo identificar-video `
  --video "C:\videos\exemplo.mp4" `
  --modelo-conteudo model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib
```

A saída mostra a evidência de conteúdo e a atividade temporal em campos separados. `LIBRAS_EVIDENCE` significa apenas compatibilidade com exemplos preliminares de sinais isolados. Não confirma Libras. Scores são brutos e não calibrados; não são percentuais de certeza.

## Validar uma pasta

```powershell
uv run libras modelo identificar-pasta `
  --pasta "C:\videos\dataset" `
  --modelo-conteudo model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib
```

O comando grava um relatório JSON consolidado sob `data/processed/libras-identification/reports/` (ou no caminho passado a `--saida`). O relatório contém resultados por vídeo, estados, janelas candidatas e limitações.

## Limites atuais

A v2 foi treinada com exemplos preliminares isolados de V-LIBRASIL/MINDS e candidatos fracos de ação/gesto de HMDB51/IPN Hand. No teste IPN por sujeitos não vistos, 50/52 candidatos fracos de gesto/background foram marcados como exemplos de sinais. Isso mostra que a versão ainda confunde gestos comuns com sinais; não é uma taxa científica de falso positivo. A inferência de um vídeo individual reproduziu a confusão.

O modelo não diferencia Libras de todas as demais línguas de sinais, não verifica pares de texto supervisionado e não avalia adequação para tradução gloss-free. Não há scores calibrados nem referência especializada independente.

## Hugging Face e cache

A v2 está disponível em [mdba/libras-temporal-sign-activity-detector](https://huggingface.co/mdba/libras-temporal-sign-activity-detector), no mesmo repositório e URL da linha anterior. O pacote contém pesos em `model/`, SDK em `sdk/`, arquivos MediaPipe, metadados e um exemplo de inferência. O SDK é independente da CLI e requer Python 3.12 ou superior; use as versões fixadas no `sdk/pyproject.toml` para carregar os pesos serializados sem incompatibilidade do scikit-learn.

`EvolvedTemporalLibrasHubModel.from_pretrained()` baixa os arquivos pelo `huggingface_hub` e reutiliza o cache padrão. Em 2026-12-28, o carregamento do modelo foi verificado em ambiente uv limpo e novamente com `HF_HUB_OFFLINE=1`, usando o snapshot em cache. O relatório está em `app/data/processed/libras-identification/feature015-hf-clean-env-20261228/`. A inferência limpa marcou o vídeo oficial IPN de teste como `LIBRAS_EVIDENCE`; ele tem apenas rótulo fraco de gesto HCI/background e não constitui referência especializada.

A disponibilidade no Hub não transforma esse resultado experimental em identificação validada de Libras e não resolve a revisão de direitos das fontes positivas. O README do Hub contém um exemplo para vídeo individual e pasta.

## Evidências do run

Os metadados e hashes ficam no JSON junto aos pesos. A preparação, os resultados de teste e a inferência individual estão em `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/`. O relatório de pesquisa em `research.md` registra fontes, divisões, contagens e limites de interpretação.
