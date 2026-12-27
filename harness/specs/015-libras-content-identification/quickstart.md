# Quickstart: Identificação experimental de conteúdo Libras

Este guia descreve o estado executável local da Feature 015. O checkpoint v2 ainda não foi publicado no Hugging Face: a revisão dos direitos do V-LIBRASIL e a correspondência do subset local MINDS-Libras permanecem pendentes.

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

A linha de publicação planejada permanece `mdba/libras-temporal-sign-activity-detector`, na mesma URL da versão anterior. A revisão v2 está somente em `app/model/`; portanto, ela ainda não pode ser baixada dessa URL. A classe Hub usa o cache padrão do `huggingface_hub` quando um bundle evoluído estiver publicado, mas esse caminho remoto/offline ainda não foi verificado para a v2. Não use o exemplo remoto até a publicação legalmente liberada.

## Evidências do run

Os metadados e hashes ficam no JSON junto aos pesos. A preparação, os resultados de teste e a inferência individual estão em `app/data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/`. O relatório de pesquisa em `research.md` registra fontes, divisões, contagens e limites de interpretação.
