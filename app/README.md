# Aquisição de datasets

A aplicação mantém aquisição, caracterização e validação experimental de datasets. O código Python fica em `dataset/`, os dados e manifestos em `data/`, e os artefatos treinados em `model/`. A feature 015 adicionou um modelo experimental de evidências de Libras; ele não é um modelo de tradução nem uma validação científica final.

## Ambiente no Windows (PowerShell)

A raiz continua sendo `app/`. O arquivo `.python-version` fixa Python 3.13.7 para `pyenv-win` e `uv`.

```powershell
Set-Location C:\Users\mdbaa\development\Dissertacao\app
pyenv install 3.13.7 # somente se ainda não estiver instalado
pyenv local 3.13.7
uv sync
```

Se a instalação falhar por certificado da rede, tente `uv sync --native-tls`.

Configure o token na raiz do projeto. Se `.env` já existir, preserve-o e edite-o; se não existir, crie-o a partir do exemplo:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Defina `HF_TOKEN` no `.env` com um token Hugging Face de leitura. O arquivo `.env` é ignorado pelo Git. Uma variável `$env:HF_TOKEN` já definida no PowerShell tem precedência. O programa não registra nem exibe o token.

## Aquisição de vídeos

O código e os testes de aquisição ficam em `dataset/`; os dados e manifestos ficam em `data/` na raiz do projeto. A CLI é composta por Typer e Rich e não abre menus nem solicita respostas: cada operação recebe suas opções pela linha de comando, permitindo execução em scripts e terminais não interativos. O destino mantém a raiz de cada repositório em `data/raw/<dataset>/`: vídeos em `videos/` e arquivos auxiliares, como anotações, na raiz. A integração usa a biblioteca oficial `huggingface_hub` (a mesma infraestrutura do comando `hf download`), fixa um commit e mantém manifesto rastreável. Os comandos podem ser executados de qualquer diretório após `uv sync`.

```powershell
# Ver comandos e opções
uv run libras --help
uv run libras data --help

# Listar metadados/tamanhos, sem baixar (pode selecionar um ou todos)
uv run libras data list --dataset all
uv run libras data list --dataset minds-libras-raw --show-files

# Testar download limitado; exige seleção explícita do dataset
uv run libras data download --dataset minds-libras-raw --limit 2 --workers 2

# Download completo de um dataset (use --dataset all para ambos)
uv run libras data download --dataset v-librasil-raw
uv run libras data download --dataset all

# Retomar uma aquisição interrompida: repetir o mesmo comando
uv run libras data download --dataset all

# Selecionar dataset, destino e concorrência
uv run libras data download --dataset v-librasil-raw --destination E:\dados\libras --workers 4
```

## Validar metadados técnicos dos vídeos

A validação compara `width`, `height` e `fps` do CSV com os valores observados
nos vídeos reais. Ela também registra duração, codec, taxa média e nominal,
quantidade de frames e as hipóteses independentes para interpretar `fps` como
taxa de quadros ou quantidade de frames:

```powershell
docker compose -f docker/video-processing/compose.yaml build
docker compose -f docker/video-processing/compose.yaml run --rm -T video-processing `
  python -m libras_translation.cli video validate-metadata `
  --dataset v-librasil-raw
```

Os resultados são derivados e ficam em
`data/processed/metadata-validation/v-librasil-raw/`. O JSON
`metadata_validation.json` é a fonte de verdade; os CSVs são projeções para
inspeção no notebook. A coluna original `fps` não é renomeada nem alterada.
Vídeos e CSVs em `data/raw/` são montados como somente leitura e não são
corrigidos, renomeados ou removidos.

Os comandos retornam `0` quando a operação termina sem falhas, `1` quando ocorre falha de rede/acesso ou de arquivos e `2` quando há opções inválidas ou obrigatórias ausentes. Para apenas ver a ajuda, use `uv run libras --help` ou `uv run libras data download --help`; invocar sem argumentos mostra a ajuda e não inicia downloads.

## Proveniência, decisão e manifest validado

Depois da validação da convenção de nomes, execute a etapa de qualidade para
reconciliar `annotations.csv`, `error.csv` e `videos/`:

```powershell
uv run libras video validate-quality --dataset v-librasil-raw
uv run libras video validate-quality --dataset minds-libras-raw
```

No V-LIBRASIL, `error.csv` é obrigatório para a proveniência. A etapa verifica
se cada exceção também está em `annotations.csv`, se o arquivo físico existe,
se o motivo é compatível com o estado observado e se há arquivos ausentes que
não foram registrados como exceção. Ausências silenciosas não são promovidas a
exceções conhecidas.

Os artefatos derivados ficam em `data/processed/metadata-validation/`:

```text
reports/
├── metadata_validation_report.md
├── metadata_issues.csv
└── metadata_summary.json
manifests/
├── v_librasil_validated.parquet
└── minds_libras_validated.parquet
```

O relatório usa `CRITICAL`, `ERROR`, `WARNING` e `INFO`. A decisão é `NO-GO`
quando existe pelo menos um problema `CRITICAL` ou `ERROR`; o comando retorna
código 2 nessa situação, mas ainda grava todos os artefatos. O manifest Parquet
é derivado, pode conter metadados observados como `actual_width`,
`actual_height`, `actual_fps`, `actual_frame_count`, `actual_duration`,
`file_exists`, `file_readable`, `filename_valid`, `metadata_valid`,
`validation_status` e `validation_notes`, e nunca altera `data/raw/`.

Cada manifesto em `data/manifests/` registra o repositório, o commit fixado, a data da aquisição, os caminhos remotos e locais, os tamanhos disponíveis e o estado dos vídeos e arquivos auxiliares. A opção `--limit` limita apenas os vídeos para testes; os arquivos auxiliares de metadados do dataset ainda são baixados. Arquivos completos são reutilizados ao retomar.

No MINDS-Libras, isso preserva, quando presentes no commit escolhido, `annotations.csv` e `annotations.py` ao lado de `videos/`. No V-Librasil, preserva `annotations.csv`, `error.csv` e `videos/`. Os nomes e caminhos remotos são mantidos; os scripts de anotação são apenas baixados, nunca executados. O Dataset Viewer indisponível não impede o download dos arquivos originais do repositório.

Os datasets só poderão ser considerados adequados à tradução Gloss-Free depois de examinar suas anotações, pares vídeo-texto e condições de uso. Nenhuma tradução ou rótulo é inferido pelo nome de um arquivo.

## Estrutura atual

```text
app/
├── dataset/                 único componente de aquisição nesta etapa
│   ├── src/libras_translation/
│   │   ├── cli.py           interface de linha de comando
│   │   ├── config.py        raiz, caminhos e token
│   │   ├── acquisition.py   coordenação e manifesto
│   │   ├── video_metadata.py inspeção shell-free via ffprobe
│   │   ├── metadata_validation.py comparação e relatórios derivados
│   │   ├── dataset_quality_validation.py proveniência, decisão e manifest Parquet
│   │   └── infrastructure/ cliente do Hugging Face Hub
│   └── tests/               testes do componente sem downloads reais
├── data/                    dados fora do código
│   ├── raw/                 vídeos originais; ignorados pelo Git
│   ├── processed/            resultados derivados de validação
│   └── manifests/           registros versionáveis da aquisição
├── .env.example            modelo do token, sem credenciais
├── pyproject.toml          dependências, build e comando `libras`
└── uv.lock                 versões resolvidas das dependências
```

O grafo de conhecimento do projeto é centralizado em `../harness/graphify-out/`; não mantenha um `graphify-out/` separado nesta pasta.

Quando uma etapa de preparação for implementada, seus resultados intermediários e preparados serão adicionados sob `data/`, com uma decisão explícita sobre formatos, rastreabilidade e licenças.

## Fechamento canônico do V-LIBRASIL na Etapa 1

O V-LIBRASIL usa uma geração completa em
data/processed/metadata-validation/v-librasil-raw/. Esse diretório contém o
JSON técnico, os CSVs, reports/ e manifests/v_librasil_validated.parquet.
Os antigos relatórios V-LIBRASIL na raiz de metadata-validation/ ficam apenas
em superseded/ depois da publicação; não são fontes atuais.

O comando video validate-quality --dataset v-librasil-raw faz uma nova
inspeção completa, sem reutilizar a execução legada. Para esse dataset,
validate-metadata com destino canônico também publica a geração completa.
Um --output diferente do canônico continua permitindo produzir somente
metadados técnicos em staging. Em Windows sem FFmpeg local, use a imagem
Docker de processamento com o código atualizado, entrada raw somente leitura
e destino derivado separado. O arquivo validation.log e o toolchain.json
registram a execução e as ferramentas.

metadata_match é um estado de comparação (match, mismatch, inconclusive,
missing ou duplicate). technical_valid verifica o vídeo observado e independe
de igualdade com o CSV. dataset_valid exige schema, identidade única, nome
consistente, validade técnica, metadados compatíveis e ausência de bloqueios.
Essas flags não comprovam qualidade linguística nem aptidão para treinamento.

A chave de comparação preserva a barra invertida como caractere literal:
NFC, mapeamento U+F022/U+F03F/U+F05C, strip e casefold. Os nomes originais
continuam nos artefatos. Colisões nas anotações e no filesystem são explícitas,
sem escolher um candidato como correspondência válida.

As três exceções de error.csv ficam em reports/documented_exceptions.csv,
fora das linhas do manifest de annotations.csv. O resumo distingue quantidade
de issues, arquivos físicos afetados, anotações afetadas e arquivos ilegíveis.

publication.json identifica a geração e contém os hashes dos artefatos.
A publicação valida o staging inteiro e usa renomeação de diretórios com
rollback para falhas síncronas; o registro de execução é substituído por último.
No Windows pode existir uma breve ausência do caminho canônico entre duas
renomeações, mas não uma mistura de gerações. Uma interrupção abrupta pode
exigir recuperar a geração anterior em superseded/ e inspecionar o lock antes
de repetir; não se promete transação ACID entre diretório e registro.

O resultado permanece pending_human_review para o V-LIBRASIL. A execução não
emite decisão global da Etapa 1, não processa o MINDS-Libras e não inicia EDA,
Etapa 2 ou treinamento. Os sete eixos do relatório são um agrupamento operacional
dos requisitos existentes; cada status inclui justificativa e evidências.


## Identificação experimental em vídeo

O modelo tem dois sinais separados: um detector temporal procura atividade compatível com sinalização e um cabeçote de conteúdo compara janelas com exemplos preliminares de sinais isolados e candidatos fracos de gestos/ações. O cabeçote v2 ainda confunde gestos humanos comuns com sinais: no teste oficial por sujeitos não vistos do IPN Hand, marcou como sinais 50 dos 52 vídeos candidatos fracos de gesto/background. Isso não é uma taxa científica de falso positivo, mas mostra que esta versão ainda não separa Libras de gestos comuns de modo confiável.

A versão v2 é **experimental e não validada cientificamente**. `LIBRAS_EVIDENCE` significa somente que o classificador encontrou janelas parecidas com exemplos preliminares. Não comprova que o vídeo está em Libras. Os scores não são percentuais de certeza, e o modelo não avalia tradução gloss-free nem anotações textuais.

Avaliar um vídeo local:

```powershell
uv run libras modelo identificar-video `
  --video "C:\videos\exemplo.mp4" `
  --modelo-conteudo model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib
```

Avaliar uma pasta e gerar um relatório JSON único:

```powershell
uv run libras modelo identificar-pasta `
  --pasta "C:\videos\dataset" `
  --modelo-conteudo model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.joblib
```

Esses comandos usam a CLI existente e os artefatos locais do `app/model/`. A versão evoluída também está publicada no mesmo [repositório do Hugging Face](https://huggingface.co/mdba/libras-temporal-sign-activity-detector), com SDK independente da CLI, cache padrão do Hub e instruções para vídeo e pasta no README do modelo. Para o SDK remoto, use Python 3.12 ou superior e as versões fixadas no pacote. A v2 continua experimental e não validada cientificamente; a revisão de direitos dos dados de treino segue registrada como pendente.

Artefatos e resultados estão em `model/libras-temporal-content-head-experimental-feature015-20261227T224500Z-v2-ipn.json` e `data/processed/libras-identification/feature015-ipn-temporal-20261227T220000Z/`.


## Tentativa de balanceamento por fonte

Uma v3 local foi treinada com peso total igual por conjunto dentro de cada classe de supervisão. Ela teve balanced accuracy 0,762 contra rótulos fracos na validação (a v2: 0,964), e marcou 51/52 candidatos IPN e 194/413 candidatos HMDB como exemplos de sinais. Essa política não foi selecionada. Como a hipótese surgiu após observar erros IPN da v2, os resultados v3 no mesmo teste são diagnósticos pós-hoc, não uma avaliação independente. O artefato v3 e seu relatório ficam preservados ao lado da v2.


O fluxo de pasta também foi executado localmente em um diretório de um vídeo de teste IPN, usando um hard link para não alterar o original. A CLI gerou um relatório consolidado com uma linha. O estado foi `LIBRAS_EVIDENCE`; por se tratar do mesmo candidato fraco IPN, isso confirma o funcionamento da CLI, mas também mantém visível o erro de conteúdo observado.
