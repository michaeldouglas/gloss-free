# Quickstart: Signing Activity Detector (Experimental)

Execute comandos em `app/` com `uv`. O arquivo HMDB51 já foi adquirido e verificado em `data/raw/hmdb51-raw/`; não repita o download.

Instale as dependências opcionais do detector uma vez com `uv sync --extra activity-model`.

```powershell
uv run libras modelo inventariar-atividade
uv run libras modelo extrair-atividade --inventario "data/processed/signing-activity/source-inventory-<run_id>.csv"
uv run libras modelo treinar-atividade --features "data/processed/signing-activity/video-features-<run_id>.csv"
uv run libras modelo validar --video "C:\videos\exemplo.mp4"
uv run libras modelo validar --pasta "C:\videos\dataset" --saida "data/processed/signing-activity/predictions.jsonl"
```

O inventário preserva os 4.886 registros positivos das Etapas 1 e 2. Arquivos locais ausentes e duplicatas conflitantes são mantidos como exclusões documentadas. Para HMDB51, somente as classes selecionadas são `WEAK_NEGATIVE_CANDIDATE`; as demais classes mantêm seus rótulos de ação e não são convertidas em negativos.

Landmarks, features, predições e relatórios derivados ficam em `app/data/processed/signing-activity/`; pesos treinados e metadados experimentais ficam em `app/model/`. Os vídeos brutos são apenas lidos. O checkpoint DGS está guardado, mas não é usado; o classificador experimental é treinado sobre features de landmarks do MediaPipe.

As saídas são vídeo-a-vídeo e experimentais. Não interpretam atividade como identificação de Libras, validade linguística, qualidade do alvo textual ou aprovação de prontidão gloss-free. A localização temporal não é validada por estes rótulos.
