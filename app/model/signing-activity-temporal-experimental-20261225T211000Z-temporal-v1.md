# Modelo experimental para detectar atividade de sinalização em vídeo

Este modelo percorre um vídeo e marca trechos em que **pode haver atividade de sinalização**. Foi treinado com vídeos de Libras e exemplos de movimentos de outras fontes. Ele ainda **não determina se um vídeo está em Libras**: atividade de sinalização é uma evidência inicial, não identificação da língua.

> **Estado:** `EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED`.

## O que ele consegue fazer

- Examina evidências temporais de pose, mãos e movimento.
- Produz intervalos ordenados com estado, margem não calibrada e indicação de incerteza.
- Pode se abster quando as evidências não sustentam uma decisão.
- Preserva proveniência do vídeo e do artefato carregado.

## O que ele ainda não confirma

Encontrar movimento parecido com sinalização não basta para dizer que o vídeo está em Libras. O modelo ainda não reconhece a língua de forma validada, não julga se o conteúdo serve para tradução sem glosas, não confere se há uma tradução textual adequada e não aprova a prontidão de um conjunto de dados. O score de Dataset Readiness ainda não foi implementado nem validado.

## Como foi treinado

No primeiro experimento, vídeos do V-LIBRASIL e do MINDS-Libras serviram como exemplos preliminares de atividade. Vídeos do HMDB51 foram usados como candidatos a exemplos negativos, não como prova de ausência de sinalização. Cada janela herdou o rótulo do vídeo inteiro; especialistas não marcaram o início e o fim de cada sinal. As misturas sintéticas ajudam a testar o comportamento perto de cortes, mas não substituem exemplos reais revisados por pessoas.

Como os exemplos positivos e os candidatos negativos vêm de conjuntos diferentes, o modelo pode ter aprendido diferenças de câmera, resolução ou cenário. O teste realizado não elimina essa possibilidade.

## O que os testes mostraram

Num teste com vídeos que ficaram fora do treino, a balanced accuracy contra os rótulos fracos herdados foi `0.9758`. O modelo anterior, comparado nos mesmos 1.862 vídeos, obteve `0.9929`. Com a regra experimental de abstenção, o modelo tomou uma decisão em `79,29%` das janelas; entre essas, concordou com `99,67%` dos rótulos herdados. Essa comparação não mede acerto em identificar Libras: os rótulos não foram confirmados por especialistas e as probabilidades não estão calibradas.

Ainda não dá para calcular falsos positivos e falsos negativos confiáveis para identificação de Libras: falta um conjunto de teste revisado por especialistas.

## Baixar os arquivos do modelo

Os pesos e arquivos necessários para executar o detector estão publicados em [mdba/libras-temporal-sign-activity-detector](https://huggingface.co/mdba/libras-temporal-sign-activity-detector). No Colab ou em outro ambiente Python, instale o cliente do Hub e baixe apenas esses artefatos:

```python
%pip install -q huggingface_hub

from huggingface_hub import snapshot_download

pasta_modelo = snapshot_download(
    repo_id="mdba/libras-temporal-sign-activity-detector",
    repo_type="model",
    allow_patterns=[
        "model.joblib",
        "model.json",
        "model/mediapipe-pose-landmarker-full-1.task",
        "model/mediapipe-hand-landmarker-1.task",
    ],
)
print(pasta_modelo)
```

Esse passo baixa os **pesos (`model.joblib`)**, os metadados e os dois arquivos de tarefa do MediaPipe usados para extrair pose e mãos. Não instala nem importa o SDK. O repositório também publica o código do SDK na pasta `sdk/`, separado dos pesos.

Se a intenção for executar o SDK no Colab, baixe e instale essa parte separadamente. A instalação pelo pip traz as dependências declaradas pelo pacote:

```python
import subprocess
import sys
from huggingface_hub import snapshot_download

pasta_sdk = snapshot_download(
    repo_id="mdba/libras-temporal-sign-activity-detector",
    repo_type="model",
    allow_patterns=["sdk/**"],
)
subprocess.check_call([
    sys.executable, "-m", "pip", "install", "-q", f"{pasta_sdk}/sdk"
])
```

## Dependências para executar inferência

Para usar o SDK, é necessário Python 3.11 ou superior. Instalar o pacote em `sdk/` instala as dependências Python declaradas: MediaPipe, NumPy, scikit-learn e `imageio-ffmpeg`. O `imageio-ffmpeg` fornece o executável FFmpeg usado para ler os vídeos; em geral, não é preciso instalar FFmpeg pelo sistema separadamente. Em um Colab, essas dependências precisam ser instaladas no runtime antes de importar `libras_translation`. A disponibilidade pode variar conforme a versão de Python e as rodas compatíveis no ambiente.

O método `TemporalActivityHubModel.from_pretrained(...)` baixa automaticamente os pesos, os metadados e os arquivos MediaPipe listados acima. Ele **não instala o SDK**: essa instalação é uma etapa separada.

## Como interpretar o resultado

Uma marcação de atividade candidata não confirma que o vídeo está em Libras. O modelo não reconhece a língua de forma validada, não avalia se existe uma tradução textual adequada e não aprova prontidão para treinamento de tradução sem glosas. O score de Dataset Readiness ainda não foi implementado nem validado.

## Artefatos

- Pesos: `signing-activity-temporal-experimental-20261225T211000Z-temporal-v1.joblib`
- Metadados e SHA-256: `signing-activity-temporal-experimental-20261225T211000Z-temporal-v1.json`
- Versão do modelo: `temporal-window-activity-v1`
- Schema de features: `temporal-landmark-flow-v1`

