from __future__ import annotations

import json
import logging
import sys
from pathlib import Path

import typer
from huggingface_hub.errors import HfHubHTTPError, RepositoryNotFoundError
from rich.console import Console
from rich.progress import BarColumn, MofNCompleteColumn, Progress, SpinnerColumn, TextColumn, TimeElapsedColumn
from rich.table import Table

from .acquisition import DatasetAcquisition, format_size
from .annotation_reference import validate_annotation_file
from .config import DATASETS, PROJECT_ROOT, Settings
from .dataset_quality_validation import generate_validation_artifacts_from_file
from .infrastructure.huggingface_client import HuggingFaceClient
from .metadata_validation import DEFAULT_FPS_TOLERANCE, validate_dataset
from .model.experiment import predict_directory, predict_video, run_experiment
from .activity_data import build_source_inventory, save_inventory
from .model.activity_detector import extract_inventory_features, predict_activity_paths, train_activity_adapter
from .model.temporal_activity import (
    extract_temporal_inventory,
    derive_synthetic_mixtures,
    prepare_temporal_window_table,
    train_temporal_classifier,
)
from .model.hub import prepare_hub_bundle, publish_hub_bundle
from .model.activity_generalization import run_activity_generalization
from .model.robustness import run_robustness_experiment
from .video_readiness import inspect_video
from .vlibrasil_publication import finalize_vlibrasil

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass

DATASET_CHOICES = (*DATASETS, "all")
console = Console()
error_console = Console(stderr=True)

app = typer.Typer(
    name="libras",
    help="Aquisição reproduzível de datasets de Libras.",
    no_args_is_help=True,
    add_completion=False,
    rich_markup_mode=None,
)
data_app = typer.Typer(
    help="Listagem e aquisição de dados.",
    no_args_is_help=True,
    rich_markup_mode=None,
)
app.add_typer(data_app, name="data")
video_app = typer.Typer(
    help="Inspeção e validação de metadados de vídeos.",
    no_args_is_help=True,
    rich_markup_mode=None,
)
app.add_typer(video_app, name="video")
reference_app = typer.Typer(
    help="Validação estrutural de referências humanas.",
    no_args_is_help=True,
    rich_markup_mode=None,
)
app.add_typer(reference_app, name="reference")
model_app = typer.Typer(help="Experimentos experimentais de atividade de sinalização e sinais isolados; não decide prontidão de dataset.", no_args_is_help=True)
app.add_typer(model_app, name="modelo")


@model_app.command("treinar-isolados", help="Treina e avalia experimentalmente os 20 sinais isolados MINDS por sinalizador.")
def train_isolated_signs() -> None:
    """Executa avaliação OOF agrupada por sinalizador e cria artefato exploratório."""
    try:
        result = run_experiment(PROJECT_ROOT)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha no experimento: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    metrics = result["metrics"]
    typer.echo("Experimento concluído: classificação experimental de sinais isolados; não avalia atividade, identidade Libras, adequação gloss-free ou prontidão.")
    typer.echo(f"Acurácia OOF: {metrics['accuracy']:.4f}; balanced accuracy: {metrics['balanced_accuracy']:.4f}; macro-F1: {metrics['macro_f1']:.4f}")
    typer.echo(f"Pesos: {result['model']}")
    typer.echo(f"Relatório: {result['report']}")


def _load_evolved_libras_model(content_model: Path | None, activity_model: Path | None):
    from .model.libras_identification import EvolvedTemporalLibrasModel

    if content_model is None:
        candidates = sorted(
            (path for path in PROJECT_ROOT.glob("model/libras-temporal-content-head-experimental-feature015-*.joblib")
             if path.with_suffix(".json").is_file()),
            key=lambda path: path.stat().st_mtime,
        )
        if not candidates:
            raise FileNotFoundError("Nenhum cabeçote experimental da feature 015 foi encontrado em app/model/")
        content_model = candidates[-1]
    return EvolvedTemporalLibrasModel.from_pretrained(
        app_root=PROJECT_ROOT,
        content_artifact=content_model,
        activity_artifact=activity_model,
    )


@model_app.command("identificar-video", help="Procura evidências experimentais de Libras em um vídeo e informa a atividade temporal separadamente.")
def identify_libras_video(
    video: Path = typer.Option(..., "--video", help="Caminho do vídeo para avaliar."),
    content_model: Path | None = typer.Option(None, "--modelo-conteudo", help="Pesos experimentais de conteúdo; por padrão usa o mais recente em app/model/."),
    activity_model: Path | None = typer.Option(None, "--modelo-atividade", help="Checkpoint temporal de atividade; por padrão usa o modelo local configurado."),
    output: Path | None = typer.Option(None, "--saida", help="Arquivo JSON opcional para guardar o resultado."),
) -> None:
    try:
        model = _load_evolved_libras_model(content_model, activity_model)
        result = model.predict_video(video, app_root=PROJECT_ROOT)
        if output is not None:
            destination = output.expanduser().resolve()
            if destination.exists():
                raise FileExistsError(f"O relatório já existe: {destination}")
            destination.parent.mkdir(parents=True, exist_ok=True)
            with destination.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha ao identificar conteúdo no vídeo: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    labels = {
        "LIBRAS_EVIDENCE": "Há evidência compatível com exemplos preliminares de sinais.",
        "NO_LIBRAS_EVIDENCE": "O modelo não encontrou evidência compatível nesta análise.",
        "INSUFFICIENT_EVIDENCE": "Evidência insuficiente para uma decisão.",
        "ERROR": "Não foi possível processar o vídeo.",
    }
    typer.echo(labels.get(result.get("status"), result.get("status", "Estado desconhecido")))
    activity = result.get("activity_detection", {})
    typer.echo(f"Atividade temporal: {activity.get('status', 'indisponível')}")
    typer.echo("Estado científico: experimental, não validado cientificamente; scores não são percentuais de certeza.")
    if output is not None:
        typer.echo(f"Relatório JSON: {output.expanduser().resolve()}")
    typer.echo(json.dumps(result, ensure_ascii=False, indent=2))


@model_app.command("identificar-pasta", help="Avalia vídeos de uma pasta e grava um único relatório JSON em português.")
def identify_libras_folder(
    folder: Path = typer.Option(..., "--pasta", help="Pasta com vídeos para avaliar."),
    content_model: Path | None = typer.Option(None, "--modelo-conteudo", help="Pesos experimentais de conteúdo; por padrão usa o mais recente em app/model/."),
    activity_model: Path | None = typer.Option(None, "--modelo-atividade", help="Checkpoint temporal de atividade; por padrão usa o modelo local configurado."),
    output: Path | None = typer.Option(None, "--saida", help="Caminho do relatório JSON único."),
) -> None:
    from datetime import datetime, timezone

    if output is None:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        output = PROJECT_ROOT / "data" / "processed" / "libras-identification" / "reports" / f"identificacao-{stamp}.json"
    try:
        model = _load_evolved_libras_model(content_model, activity_model)
        report = model.predict_folder(folder, app_root=PROJECT_ROOT, output_path=output)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha ao avaliar a pasta: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo(f"Vídeos avaliados: {report['video_count']}")
    typer.echo("Resultados: " + "; ".join(f"{name}={count}" for name, count in report["status_counts"].items()))
    typer.echo(f"Relatório único: {output.expanduser().resolve()}")
    typer.echo("Estado científico: experimental, não validado cientificamente; o resultado não comprova adequação para tradução gloss-free.")


@model_app.command("avaliar-robustez", help="Avalia classes isoladas em variantes visuais sintéticas de sinalizadores retidos.")
def evaluate_synthetic_robustness() -> None:
    """Executa um diagnóstico experimental; não aprova qualidade nem prontidão."""
    try:
        result = run_robustness_experiment(PROJECT_ROOT)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na avaliação experimental de robustez: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo("Avaliação concluída: robustez de classificação isolada sob perturbações sintéticas.")
    for condition, metrics in result["metrics"].items():
        accuracy = metrics["accuracy"]
        value = "indisponível" if accuracy is None else f"{accuracy:.4f}"
        typer.echo(
            f"{condition}: acurácia={value}; "
            f"n={metrics['n_success']}; falhas={metrics['n_failed']}"
        )
    typer.echo(f"Dados originais e manifests inalterados: {'sim' if result['raw_inputs_unchanged'] else 'não'}")
    typer.echo(f"Relatório: {result['report']}")
    typer.echo("Limite: não estima falsos positivos/negativos, atividade de sinalização, identidade Libras ou readiness.")


@model_app.command("prever-video", help="Prediz classe isolada experimental para um MP4; não aprova o vídeo.")
def predict_isolated_video(
    input_path: Path = typer.Option(..., "--entrada", help="Caminho do vídeo MP4."),
    model_path: Path | None = typer.Option(None, "--modelo", help="Artefato; padrão usa o mais recente em app/model/."),
) -> None:
    try:
        result = predict_video(input_path, PROJECT_ROOT, model_path)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na inferência experimental: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo(f"Classe isolada prevista: {result['predicted_isolated_sign_class']}")
    typer.echo(f"Margem de decisão não calibrada: {result['uncalibrated_decision_margin']:.6f}")
    typer.echo("Limite: não detecta atividade, não identifica Libras e não determina adequação gloss-free ou prontidão.")


@model_app.command("prever-pasta", help="Prediz classes isoladas experimentalmente para MP4s diretos da pasta.")
def predict_isolated_directory(
    input_path: Path = typer.Option(..., "--entrada", help="Pasta contendo MP4s."),
    model_path: Path | None = typer.Option(None, "--modelo", help="Artefato; padrão usa o mais recente em app/model/."),
    output: Path | None = typer.Option(None, "--saida", help="JSONL derivado; padrão data/processed."),
) -> None:
    try:
        results = predict_directory(input_path, PROJECT_ROOT, model_path)
        if output is None:
            import datetime
            output_root = PROJECT_ROOT / "data" / "processed" / "isolated-sign-experiment"
            output_root.mkdir(parents=True, exist_ok=True)
            stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            output = output_root / f"directory-inference-{stamp}.jsonl"
        if output.exists():
            raise FileExistsError(f"O relatório já existe: {output}")
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("x", encoding="utf-8") as stream:
            for item in results:
                stream.write(json.dumps(item, ensure_ascii=False) + "\n")
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na inferência da pasta: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo(f"Vídeos processados: {len(results)}; relatório: {output}")
    typer.echo("Predições experimentais de classe isolada; não avaliam atividade de sinalização, identidade Libras, adequação gloss-free ou prontidão.")


@model_app.command("inventariar-atividade", help="Registra proveniência, fingerprints e grupos para o detector experimental de atividade.")
def inventory_signing_activity() -> None:
    from datetime import datetime, timezone
    try:
        frame, metadata = build_source_inventory(PROJECT_ROOT, hash_files=True)
        run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        artifacts = save_inventory(frame, metadata, PROJECT_ROOT / "data" / "processed" / "signing-activity", run_id)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha ao inventariar para atividade: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo(f"Registros: {len(frame)}; incluídos: {metadata['included_rows']}; ausentes: {metadata['missing_video_count']}; duplicatas: {metadata['exact_duplicate_groups']}")
    typer.echo(f"Candidatos negativos fracos HMDB: {metadata['role_counts'].get('WEAK_NEGATIVE_CANDIDATE', 0)}; não são negativos verificados.")
    typer.echo(f"Inventário: {artifacts['inventory']}\nPartições: {artifacts['splits']}\nMetadados: {artifacts['metadata']}")


@model_app.command("extrair-atividade", help="Extrai landmarks e fluxo temporal apenas dos grupos incluídos no inventário.")
def extract_signing_activity(
    inventory: Path = typer.Option(..., "--inventario", help="CSV imutável do inventário de origem e partições."),
) -> None:
    from datetime import datetime, timezone
    try:
        run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        result = extract_inventory_features(inventory, PROJECT_ROOT, run_id=run_id)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na extração experimental: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    summary = result["summary"]
    typer.echo(f"Extrações: {summary['selected_rows']}; sucesso: {summary['success_count']}; evidência insuficiente: {summary['insufficient_evidence_count']}; falhas: {summary['error_count']}")
    typer.echo(f"Features: {result['features']}\nManifesto: {result['manifest']}")


@model_app.command("extrair-atividade-temporal", help="Extrai sequências temporais no container de vídeo fixado; não processa o corpus bruto no host.")
def extract_temporal_activity(
    inventory: Path = typer.Option(..., "--inventario", help="CSV congelado do inventário feature 011."),
    run_id: str | None = typer.Option(None, "--run-id", help="Identificador novo para as sequências e o cache temporal."),
) -> None:
    from datetime import datetime, timezone
    if Path.cwd().as_posix() != "/workspace/app":
        typer.echo("Execute este comando somente dentro do container video-processing fixado.", err=True)
        raise typer.Exit(code=2)
    selected_run = run_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    try:
        result = extract_temporal_inventory(inventory, PROJECT_ROOT, run_id=selected_run)
        windows_csv = Path(result["run_root"]) / "windows.csv"
        window_summary = prepare_temporal_window_table(result["sequences"], windows_csv)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na extração temporal: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo("Extração temporal concluída no container; labels temporais continuam herdados e fracos.")
    typer.echo(f"Sequências: {result['sequences']}\nJanelas: {windows_csv}\nManifesto: {result['manifest']}")
    typer.echo(f"Linhas de janela: {window_summary['window_rows']}; incluídas: {window_summary['included_windows']}; excluídas: {window_summary['excluded_windows']}.")


@model_app.command("treinar-atividade-temporal", help="Treina o candidato temporal experimental com janelas e rótulos de vídeo fracos.")
def train_temporal_activity(
    windows: Path = typer.Option(..., "--janelas", help="Tabela temporal derivada de sequências congeladas."),
    baseline_features: Path | None = typer.Option(None, "--features-baseline", help="Features canônicas feature 011 para comparação pareada no teste."),
    baseline_model: Path | None = typer.Option(None, "--modelo-base", help="Pesos congelados feature 011 usados como referência."),
    run_id: str | None = typer.Option(None, "--run-id", help="Identificador do artefato temporal novo."),
) -> None:
    from datetime import datetime, timezone
    selected_run = run_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    baseline_features = baseline_features or (PROJECT_ROOT / "data" / "processed" / "signing-activity" / "video-features-20261208T131300Z-full-v2.csv")
    baseline_model = baseline_model or (PROJECT_ROOT / "model" / "signing-activity-experimental-20261208T131500Z-full-v2-r2.joblib")
    try:
        result = train_temporal_classifier(
            windows, PROJECT_ROOT, run_id=selected_run,
            baseline_feature_csv=baseline_features, baseline_artifact=baseline_model,
        )
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha no treinamento temporal experimental: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    summary = result["summary"]
    typer.echo("Modelo temporal treinado: EXPERIMENTAL / NÃO VALIDADO CIENTIFICAMENTE.")
    typer.echo(f"Balanced accuracy por vídeo, condicional a rótulos fracos: {summary['test_parent_balanced_accuracy_against_weak_video_labels']:.4f}")
    typer.echo(f"Falsos positivos candidatos de rótulos HMDB fracos: {summary['weak_label_false_positive_candidates']}; falsos negativos candidatos preliminares: {summary['preliminary_positive_false_negative_candidates']}.")
    typer.echo(f"Pesos: {result['model']}\nMetadados: {result['metadata']}\nPrevisões: {result['predictions']}")
    comparison = summary.get("feature011_baseline_comparison")
    if isinstance(comparison, dict):
        typer.echo(f"Comparação pareada feature 011: temporal {comparison['temporal_balanced_accuracy_on_same_weak_labeled_parents']:.4f}; baseline {comparison['baseline_balanced_accuracy_on_same_weak_labeled_parents']:.4f}; n={comparison['matched_test_parents']}.")
        typer.echo(f"Comparação: {result['baseline_comparison']}")
    typer.echo("Sem taxa de erro contra referência humana, calibração, identidade de Libras ou aprovação gloss-free.")


@model_app.command("derivar-misturas-temporais", help="Gera vídeos mistos sintéticos no container fixado com pais da mesma partição.")
def derive_temporal_mixtures(
    inventory: Path = typer.Option(..., "--inventario", help="CSV congelado do inventário feature 011."),
    run_id: str = typer.Option(..., "--run-id", help="Run temporal já existente sob signing-activity-temporal/."),
    retry_invalid_from: Path | None = typer.Option(None, "--repetir-falhas-de", help="Manifesto anterior; repete somente IDs registrados INVALID sem sobrescrever o run de origem."),
) -> None:
    if Path.cwd().as_posix() != "/workspace/app":
        typer.echo("Execute esta derivação somente dentro do container video-processing fixado.", err=True)
        raise typer.Exit(code=2)
    try:
        result = derive_synthetic_mixtures(
            inventory, PROJECT_ROOT, run_id=run_id, retry_invalid_from=retry_invalid_from,
        )
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na derivação de misturas: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo("Derivação experimental concluída; pais mantidos intactos e limites de splice são apenas referências sintéticas.")
    typer.echo(f"Misturas verificadas: {result['verified_count']}/{result['requested_pairs']}; inválidas: {result['invalid_count']}.")
    typer.echo(f"Manifesto: {result['manifest']}\nSaída: {result['output_root']}")


@model_app.command("publicar-huggingface", help="Empacota e publica um candidato temporal revisado no Hugging Face; inferência Python não depende da CLI.")
def publish_temporal_hub_model(
    repo_id: str = typer.Option(..., "--repositorio", help="Repositório no formato namespace/nome-modelo."),
    model_path: Path = typer.Option(..., "--modelo", help="Pesos temporais já treinados em app/model/."),
    bundle_dir: Path = typer.Option(..., "--pacote", help="Diretório novo para o pacote completo a publicar."),
    license_id: str = typer.Option(..., "--licenca", help="Identificador SPDX revisado para o pacote do modelo."),
    license_review: Path = typer.Option(..., "--revisao-licenca", help="Manifesto JSON com licença e evidências revisadas para publicação."),
    private: bool = typer.Option(False, "--privado", help="Cria/publica como repositório privado; por padrão fica público."),
) -> None:
    try:
        staged = prepare_hub_bundle(
            app_root=PROJECT_ROOT, model_path=model_path, output_dir=bundle_dir,
            license_id=license_id, license_review_manifest=license_review,
        )
        published = publish_hub_bundle(repo_id=repo_id, bundle_dir=bundle_dir, private=private)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha ao preparar/publicar o pacote Hugging Face: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    typer.echo("Pacote experimental publicado; o status científico permanece o registrado nos metadados.")
    typer.echo(f"Pacote local: {staged['bundle_dir']} ({staged['file_count']} arquivos)")
    typer.echo(f"Repositório: {published['url']}\nCommit Hub: {published['commit'] or 'registrado pelo Hub'}")


@model_app.command("treinar-atividade", help="Treina um classificador experimental sobre landmarks pose/mãos MediaPipe e seus rótulos declarados.")
def train_signing_activity(
    features: Path = typer.Option(..., "--features", help="CSV de features temporais com rótulos de confiabilidade."),
) -> None:
    from datetime import datetime, timezone
    try:
        run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        result = train_activity_adapter(features, PROJECT_ROOT, run_id=run_id)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha no treinamento experimental: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    summary = result["summary"]
    typer.echo("Modelo treinado: EXPERIMENTAL / NÃO VALIDADO CIENTIFICAMENTE.")
    typer.echo(f"Balanced accuracy condicional aos rótulos declarados: {summary['held_out_test_metrics_against_declared_labels']['balanced_accuracy']:.4f}")
    typer.echo(f"Falsos positivos candidatos de rótulos HMDB fracos: {summary['weak_label_false_positive_candidates']}")
    typer.echo(f"Falsos negativos candidatos de positivos preliminares: {summary['preliminary_positive_false_negative_candidates']}")
    typer.echo(f"Pesos: {result['model']}\nMetadados: {result['metadata']}\nPredições teste: {result['predictions']}")
    if result.get("model_card"):
        typer.echo(f"Model card: {result['model_card']}")
    typer.echo("Sem FPR/FNR de referência humana; esta etapa não identifica Libras ou prontidão gloss-free.")


@model_app.command("avaliar-generalizacao", help="Compara o detector por grupos de sinalizadores sem promover pesos nem decidir prontidão.")
def evaluate_activity_generalization(
    features: Path = typer.Option(..., "--features", help="CSV de features v2 já processadas."),
    inventory: Path = typer.Option(..., "--inventario", help="CSV do inventário congelado que originou as features."),
    baseline: Path = typer.Option(..., "--modelo-base", help="Pesos do detector full-v2 de referência."),
    run_id: str | None = typer.Option(None, "--run-id", help="Identificador novo para os artefatos desta execução."),
    output: Path | None = typer.Option(None, "--saida", help="Diretório novo em processed; não sobrescreve saídas."),
) -> None:
    from datetime import datetime, timezone
    selected_run = run_id or datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    try:
        result = run_activity_generalization(features, inventory, baseline, PROJECT_ROOT, run_id=selected_run, output_dir=output)
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na auditoria de generalização: {exc}", err=True)
        raise typer.Exit(code=1) from exc
    report = result["summary"]
    typer.echo("Comparação experimental concluída; nenhum modelo foi promovido.")
    typer.echo(f"Grupos de sinalizadores avaliados: {len(report['folds'])}; nenhum dado bruto foi lido ou alterado.")
    typer.echo(f"Pesos candidatos: {result['candidate']}")
    typer.echo(f"Relatório: {result['report']}\nPredições: {result['predictions']}\nManifesto: {result['manifest']}")
    typer.echo("Erros são condicionais a rótulos positivos preliminares e candidatos negativos fracos; probabilidades não calibradas.")
    typer.echo("Não identifica Libras, não valida alvos textuais e não decide prontidão gloss-free.")

@model_app.command("validar", help="Avalia evidências híbridas de um vídeo ou pasta; resultados seguem experimentais quando faltam referências validadas.")
def validate_signing_activity(
    video: Path | None = typer.Option(None, "--video", help="Caminho de um vídeo."),
    folder: Path | None = typer.Option(None, "--pasta", help="Pasta processada recursivamente."),
    model_path: Path | None = typer.Option(None, "--modelo", help="Pesos experimentais em app/model/."),
    temporal_model_path: Path | None = typer.Option(None, "--atividade-temporal", help="Modelo temporal experimental opcional; acrescenta intervalos sem alterar a decisão de readiness."),
    output: Path | None = typer.Option(None, "--saida", help="JSONL derivado; não sobrescreve saída existente."),
    task_profile: Path | None = typer.Option(None, "--perfil-tarefa", help="Perfil JSON que declara finalidade e requisitos da tarefa."),
    references: Path | None = typer.Option(None, "--referencias", help="Troca JSONL de referências humanas; exige revisão especializada."),
    visual_candidates: bool = typer.Option(False, "--visuais", help="Inclui medições candidatas de blur e luminância; não são thresholds de prontidão."),
) -> None:
    if (video is None) == (folder is None):
        typer.echo("Informe exatamente uma opção: --video ou --pasta.", err=True)
        raise typer.Exit(code=2)
    if video is not None:
        paths = [video]
    else:
        if not folder.is_dir():
            typer.echo(f"Pasta não encontrada: {folder}", err=True)
            raise typer.Exit(code=2)
        paths = sorted(
            (path for path in folder.rglob("*") if path.is_file() and path.suffix.lower() in {".mp4", ".avi", ".mov", ".mkv", ".webm"}),
            key=lambda path: path.as_posix().casefold(),
        )
        if not paths:
            typer.echo("A pasta não contém vídeos suportados.", err=True)
            raise typer.Exit(code=2)
    try:
        from .readiness_assessment import run_hybrid_assessment
        result = run_hybrid_assessment(
            paths,
            PROJECT_ROOT,
            task_profile_path=task_profile,
            reference_path=references,
            model_path=model_path,
            temporal_model_path=temporal_model_path,
            output_path=output,
            visual_candidates=visual_candidates,
        )
    except (FileNotFoundError, FileExistsError, PermissionError, OSError, ValueError, RuntimeError) as exc:
        typer.echo(f"Falha na avaliação híbrida: {exc}", err=True)
        raise typer.Exit(code=1) from exc

    for item in result["results"]:
        typer.echo(f"{item['decision_pt']} — {item.get('source', {}).get('path', 'vídeo sem caminho')}")
        activity = item.get("activity_prediction", {})
        if activity.get("activity_status"):
            typer.echo(f"Atividade: {activity['activity_status']} (evidência experimental)")
        temporal = item.get("temporal_activity_evidence")
        if temporal is not None:
            counts = temporal.get("evidence_summary", {})
            typer.echo(
                "Atividade temporal experimental: "
                f"{counts.get('CANDIDATE_ACTIVITY', 0)} intervalos candidatos; "
                f"{counts.get('ABSTAINED', 0)} abstidos; "
                f"{counts.get('INSUFFICIENT_EVIDENCE', 0)} insuficientes."
            )
        for recommendation in item.get("recommendations", []):
            typer.echo(f"Recomendação: {recommendation}")
    counts = result["decision_counts"]
    typer.echo(
        "Resumo: "
        f"ACEITO {counts['ACCEPTED']}; REVISÃO NECESSÁRIA {counts['REVIEW_REQUIRED']}; "
        f"REJEITADO {counts['REJECTED']}; EVIDÊNCIAS INSUFICIENTES {counts['INSUFFICIENT_EVIDENCE']}."
    )
    typer.echo(f"Relatório JSONL: {result['output']}")
    typer.echo("A atividade não identifica Libras; ausências de evidência não são convertidas em aprovação. Sem score, pesos ou thresholds.")

@reference_app.command("validate", help="Valida estruturalmente um arquivo de referências humanas sem acessar vídeos.")
def validate_annotation_references(
    input_path: Path = typer.Option(..., "--input", help="Arquivo JSONL de referência recebido de anotação especializada."),
    output: Path | None = typer.Option(None, "--output", help="Diretório derivado; padrão: data/processed/readiness-references/."),
) -> None:
    """Valida estrutura e proveniência declarada; não valida a ciência dos rótulos."""
    settings = Settings()
    output_root = output or settings.processed_data_dir / "readiness-references"
    try:
        result = validate_annotation_file(input_path, output_root)
    except FileNotFoundError as exc:
        typer.echo("Falha na validação estrutural: arquivo de referências não encontrado ou ilegível.", err=True)
        raise typer.Exit(code=1) from exc
    except FileExistsError as exc:
        typer.echo("Falha na validação estrutural: o relatório já existe e não será sobrescrito.", err=True)
        raise typer.Exit(code=1) from exc
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo("Falha na validação estrutural; verifique a entrada, o destino derivado e as permissões.", err=True)
        raise typer.Exit(code=1) from exc

    if result["structural_status"] == "STRUCTURALLY_VALID":
        typer.echo("Arquivo estruturalmente válido; revisão especializada obrigatória. Validade científica não avaliada.")
    else:
        typer.echo("Foram encontradas inconsistências estruturais; revisão especializada permanece obrigatória.")
    typer.echo(
        f"Registros: {result['records_seen']} lidos, {result['human_reference_records']} referências humanas, "
        f"{result['non_reference_records']} predições/outros excluídos, {result['invalid_records']} inválidos."
    )
    unresolved = sum(item["status"] == "UNRESOLVED_HUMAN_REVIEW" for item in result["disagreements"])
    alignment = len(result["segment_alignment_reviews"])
    typer.echo(f"Discordâncias pendentes: {unresolved}; revisões de alinhamento temporal: {alignment}.")
    typer.echo(f"Relatório JSON: {result['report_path']}")
    if result["structural_status"] != "STRUCTURALLY_VALID":
        raise typer.Exit(code=2)


@video_app.command("inspect", help="Inspeciona um único vídeo e grava evidências técnicas sem avaliar sua prontidão linguística.")
def inspect_single_video(
    input_path: Path = typer.Option(..., "--input", "-i", help="Caminho de um único vídeo local autorizado."),
    output: Path | None = typer.Option(None, "--output", "-o", help="Diretório derivado; padrão: data/processed/video-readiness/."),
    ffprobe_executable: str = typer.Option("ffprobe", "--ffprobe-executable", help="Executável ffprobe."),
    visual_candidates: bool = typer.Option(False, "--visual-candidates", help="Registra observações candidatas de blur e luminância por frame; não avalia readiness."),
    sample_fps: float = typer.Option(1.0, "--sample-fps", min=0, help="Taxa de amostragem para observações candidatas; não é um limiar de readiness."),
    ffmpeg_executable: str = typer.Option("ffmpeg", "--ffmpeg-executable", help="Executável ffmpeg para observações visuais candidatas."),
) -> None:
    """Inspeciona um único vídeo; observações visuais candidatas não emitem score."""
    settings = Settings()
    output_root = output or settings.processed_data_dir / "video-readiness"
    try:
        result = inspect_video(
            input_path,
            output_root,
            ffprobe_executable=ffprobe_executable,
            visual_candidates=visual_candidates,
            sample_fps=sample_fps,
            ffmpeg_executable=ffmpeg_executable,
        )
    except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
        typer.echo(f"Falha na inspeção: {exc}", err=True)
        raise typer.Exit(code=1) from exc

    labels = {"SUCCESS": "inspeção técnica concluída", "PARTIAL": "inspeção técnica parcial", "ERROR": "falha na inspeção técnica"}
    typer.echo(f"{labels[result['inspection']['status']]} — conteúdo de Libras e adequação gloss-free: não avaliados.")
    if visual_candidates:
        visual = result.get("visual_observations") or {}
        visual_labels = {"COMPLETE": "observações candidatas registradas", "PARTIAL": "observações candidatas parciais", "ERROR": "falha ao registrar observações candidatas", "INSUFFICIENT_EVIDENCE": "evidências visuais insuficientes"}
        typer.echo(f"Qualidade perceptual, visibilidade regional e adequação linguística: não avaliadas; {visual_labels.get(visual.get('status'), 'estado visual indisponível')}.")
    typer.echo(f"Relatório JSON: {result['report_path']}")
    if result["inspection"]["status"] == "ERROR" or (visual_candidates and (result.get("visual_observations") or {}).get("status") == "ERROR"):
        raise typer.Exit(code=2)


def _selected_datasets(dataset: str, *, allow_all: bool = True) -> list[str]:
    if dataset == "all" and allow_all:
        return list(DATASETS)
    if dataset not in DATASETS:
        valid = ", ".join(DATASET_CHOICES if allow_all else DATASETS)
        raise typer.BadParameter(f"dataset inválido; escolha entre: {valid}")
    return [dataset]


def _acquisition() -> DatasetAcquisition:
    return DatasetAcquisition(
        HuggingFaceClient(Settings.hf_token()),
        PROJECT_ROOT / "data" / "manifests",
    )


def _report_error(dataset: str, exc: Exception) -> None:
    if isinstance(exc, RepositoryNotFoundError):
        message = "repositório inexistente/privado ou HF_TOKEN sem permissão de leitura"
    elif isinstance(exc, HfHubHTTPError):
        code = getattr(exc.response, "status_code", None)
        if code in (401, 403):
            message = "acesso negado; verifique HF_TOKEN e as permissões"
        else:
            message = f"erro HTTP {code or 'desconhecido'}: {exc}"
    elif isinstance(exc, (ConnectionError, TimeoutError, OSError)):
        message = f"erro de rede ou armazenamento: {exc}"
    else:
        message = f"{type(exc).__name__}: {exc}"
    error_console.print(f"[red]Falha em {dataset}:[/red] {message}")


@data_app.command(
    "list",
    help="Lista vídeos e tamanhos sem baixar. Exemplo: libras data list --dataset minds-libras-raw.",
)
def list_data(
    dataset: str = typer.Option(
        "all", "--dataset", "-d", help="Dataset para listar: " + ", ".join(DATASET_CHOICES)
    ),
    limit: int | None = typer.Option(None, "--limit", min=1, help="Limita a quantidade de vídeos listados."),
    show_files: bool = typer.Option(False, "--show-files", help="Mostra uma tabela com cada caminho remoto."),
) -> None:
    """Resolve um commit, lista vídeos e registra o manifesto da listagem."""
    selected = _selected_datasets(dataset)
    service = _acquisition()
    summary = Table(title="Datasets disponíveis", show_lines=False)
    summary.add_column("Dataset", style="cyan")
    summary.add_column("Commit", overflow="ellipsis", max_width=12)
    summary.add_column("Vídeos", justify="right")
    summary.add_column("Tamanho conhecido", justify="right")
    summary.add_column("Tamanho desconhecido", justify="right")
    failed = False

    for name in selected:
        try:
            result = service.run(name, Settings().raw_data_dir, list_only=True, limit=limit)
        except Exception as exc:
            _report_error(name, exc)
            failed = True
            continue
        summary.add_row(
            name,
            result["commit"],
            str(result["listed"]),
            format_size(result["total_bytes"]),
            str(result["unknown_sizes"]),
        )
        if show_files:
            files = Table(title=f"Arquivos de vídeo — {name}")
            files.add_column("Caminho remoto", style="cyan")
            files.add_column("Tamanho", justify="right")
            for entry in result["manifest"]["files"].values():
                files.add_row(entry["remote_path"], format_size(entry["expected_size_bytes"]))
            console.print(files)

    console.print(summary)
    if failed:
        raise typer.Exit(code=1)


@data_app.command(
    "download",
    help="Baixa vídeos e arquivos auxiliares, retomando arquivos completos. Exemplo: libras data download --dataset minds-libras-raw --limit 2.",
)
def download_data(
    dataset: str = typer.Option(
        ..., "--dataset", "-d", help="Dataset para baixar: " + ", ".join(DATASET_CHOICES)
    ),
    destination: Path | None = typer.Option(
        None, "--destination", "--dest", help="Diretório pai (padrão: <raiz do projeto>/data/raw)."
    ),
    workers: int = typer.Option(4, "--workers", "-j", min=1, help="Downloads simultâneos (padrão: 4)."),
    limit: int | None = typer.Option(None, "--limit", min=1, help="Limita vídeos para um teste pequeno."),
    verbose: bool = typer.Option(False, "--verbose", help="Exibe detalhes de tentativas e falhas."),
) -> None:
    """Baixa um dataset escolhido explicitamente; não abre menus interativos."""
    selected = _selected_datasets(dataset)
    logging.basicConfig(
        level=logging.INFO if verbose else logging.ERROR,
        format="%(levelname)s: %(message)s",
    )
    target_parent = (destination or Settings().raw_data_dir).expanduser().resolve()
    service = _acquisition()
    summary = Table(title="Resumo da aquisição", show_lines=False)
    summary.add_column("Dataset", style="cyan")
    summary.add_column("Novos vídeos", justify="right")
    summary.add_column("Já existentes", justify="right")
    summary.add_column("Arquivos auxiliares", justify="right")
    summary.add_column("Falhas", justify="right")
    summary.add_column("Commit", overflow="ellipsis", max_width=12)
    failed = False

    for name in selected:
        with Progress(
            SpinnerColumn(),
            TextColumn("{task.description}"),
            BarColumn(),
            MofNCompleteColumn(),
            TimeElapsedColumn(),
            console=console,
            transient=True,
        ) as progress:
            task_id = progress.add_task(name, total=None)

            def on_progress(done: int, total: int) -> None:
                progress.update(task_id, completed=done, total=total)

            try:
                result = service.run(
                    name,
                    target_parent,
                    limit=limit,
                    workers=workers,
                    progress=on_progress,
                )
            except Exception as exc:
                _report_error(name, exc)
                failed = True
                continue

        summary.add_row(
            name,
            str(result["downloaded"]),
            str(result["skipped"]),
            str(result["auxiliary_downloaded"]),
            str(result["failed"]),
            result["commit"],
        )
        console.print(f"Manifesto: {result['manifest_path']}")
        failed = failed or result["failed"] > 0

    console.print(summary)
    if failed:
        raise typer.Exit(code=1)


@video_app.command(
    "validate-metadata",
    help="Compara os metadados do CSV com os valores observados nos vídeos.",
)
def validate_video_metadata(
    dataset: str = typer.Option(
        ..., "--dataset", "-d", help="Dataset configurado para validar: " + ", ".join(DATASETS)
    ),
    annotations: Path = typer.Option(
        Path("annotations.csv"),
        "--annotations",
        help="CSV relativo ao diretório do dataset ou caminho absoluto.",
    ),
    exceptions: Path = typer.Option(
        Path("error.csv"),
        "--exceptions",
        help="CSV opcional de exceções relativo ao dataset ou caminho absoluto.",
    ),
    output: Path | None = typer.Option(
        None,
        "--output",
        help="Diretório dos resultados derivados; por padrão, data/processed/metadata-validation/<dataset>.",
    ),
    ffprobe_executable: str = typer.Option(
        "ffprobe",
        "--ffprobe-executable",
        help="Executável ffprobe disponível no ambiente de execução.",
    ),
    fps_tolerance: float = typer.Option(
        DEFAULT_FPS_TOLERANCE,
        "--fps-tolerance",
        min=0,
        help="Tolerância absoluta para comparar taxas de quadros.",
    ),
) -> None:
    """Gera a fonte JSON e projeções tabulares da validação de um dataset."""
    selected = _selected_datasets(dataset, allow_all=False)
    name = selected[0]
    settings = Settings()
    dataset_root = settings.raw_data_dir / name
    annotations_path = annotations if annotations.is_absolute() else dataset_root / annotations
    exceptions_path = exceptions if exceptions.is_absolute() else dataset_root / exceptions
    output_dir = output or settings.processed_data_dir / "metadata-validation" / name

    if name == "v-librasil-raw" and output_dir.resolve() == (settings.processed_data_dir / "metadata-validation" / name).resolve():
        try:
            closed = finalize_vlibrasil(dataset_root, settings.processed_data_dir / "metadata-validation",
                                        ffprobe_executable=ffprobe_executable, fps_tolerance=fps_tolerance)
        except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
            _report_error(name, exc)
            raise typer.Exit(code=1) from exc
        console.print(f"V-LIBRASIL: geração coerente publicada em {closed['canonical']}; revisão humana pendente.")
        if closed["summary"]["decision"] != "GO":
            raise typer.Exit(code=2)
        return

    try:
        payload = validate_dataset(
            annotations_path,
            dataset_root / "videos",
            output_dir,
            dataset=name,
            exceptions_csv=None if name == "v-librasil-raw" else exceptions_path if exceptions_path.is_file() else None,
            ffprobe_executable=ffprobe_executable,
            fps_tolerance=fps_tolerance,
        )
    except (OSError, ValueError) as exc:
        _report_error(name, exc)
        raise typer.Exit(code=1) from exc

    summary = payload["summary"]
    table = Table(title=f"Validação de metadados — {name}", show_lines=False)
    table.add_column("Métrica", style="cyan")
    table.add_column("Quantidade", justify="right")
    table.add_row("Vídeos vistos", str(summary["videos_seen"]))
    table.add_row("Inspeções OK", str(summary["videos_ok"]))
    table.add_row("Erros de inspeção", str(summary["videos_with_probe_error"]))
    table.add_row("FPS como taxa", str(summary["fps_rate_matches"]))
    table.add_row("FPS como frames", str(summary["fps_frame_count_matches"]))
    table.add_row("FPS inconclusivo", str(summary["fps_inconclusive"]))
    console.print(table)
    console.print(f"Resultados: {output_dir}")


@video_app.command(
    "validate-quality",
    help="Valida a proveniência, classifica problemas e gera o manifest Parquet derivado.",
)
def validate_dataset_quality(
    dataset: str = typer.Option(
        ..., "--dataset", "-d", help="Dataset configurado para validar: " + ", ".join(DATASETS)
    ),
    metadata_output: Path | None = typer.Option(
        None,
        "--metadata-output",
        help="Diretório existente da validação técnica; por padrão, o diretório derivado do dataset.",
    ),
    output_root: Path | None = typer.Option(
        None,
        "--output-root",
        help="Raiz para reports/ e manifests/; por padrão, data/processed/metadata-validation/.",
    ),
    fps_tolerance: float = typer.Option(
        DEFAULT_FPS_TOLERANCE,
        "--fps-tolerance",
        min=0,
        help="Tolerância usada caso a validação técnica ainda precise ser executada.",
    ),
) -> None:
    """Gera evidências de proveniência e uma decisão GO/NO-GO."""

    selected = _selected_datasets(dataset, allow_all=False)
    name = selected[0]
    settings = Settings()
    dataset_root = settings.raw_data_dir / name
    technical_output = (metadata_output or settings.processed_data_dir / "metadata-validation" / name).resolve()
    metadata_json = technical_output / "metadata_validation.json"
    derived_root = (output_root or settings.processed_data_dir / "metadata-validation").resolve()

    if name == "v-librasil-raw":
        console.print("V-LIBRASIL: nova inspeção completa em staging; resultados legados não são reutilizados.")
        try:
            closed = finalize_vlibrasil(dataset_root, derived_root, fps_tolerance=fps_tolerance)
        except (OSError, ValueError, RuntimeError, HfHubHTTPError) as exc:
            _report_error(name, exc)
            raise typer.Exit(code=1) from exc
        console.print(f"V-LIBRASIL: {closed['summary']['decision']} — {closed['canonical']}; revisão humana pendente, sem decisão global Etapa 1.")
        if closed["summary"]["decision"] != "GO":
            raise typer.Exit(code=2)
        return

    try:
        if not metadata_json.is_file():
            annotations_path = dataset_root / "annotations.csv"
            exceptions_path = dataset_root / "error.csv"
            validate_dataset(
                annotations_path,
                dataset_root / "videos",
                technical_output,
                dataset=name,
                exceptions_csv=None if name == "v-librasil-raw" else exceptions_path if exceptions_path.is_file() else None,
                fps_tolerance=fps_tolerance,
            )
        result = generate_validation_artifacts_from_file(
            dataset=name,
            dataset_root=dataset_root,
            metadata_json=metadata_json,
            output_root=derived_root,
        )
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        _report_error(name, exc)
        raise typer.Exit(code=1) from exc

    summary = result["summary"]
    console.print(f"Decisão de qualidade — {name}: {summary['decision']}")
    console.print(f"Relatório: {derived_root / 'reports' / 'metadata_validation_report.md'}")
    console.print(f"Issues: {derived_root / 'reports' / 'metadata_issues.csv'}")
    console.print(f"Manifest: {derived_root / 'manifests' / Path(summary['artifacts']['manifest']).name}")
    if summary["decision"] != "GO":
        raise typer.Exit(code=2)


def main() -> None:
    app()


if __name__ == "__main__":
    main()





