from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import tempfile
from dataclasses import dataclass
from pathlib import Path

MODEL_REPO_NAME = "libras-temporal-sign-activity-detector"
SUPPORTED_VIDEO_SUFFIXES = {".mp4", ".avi", ".mov", ".mkv", ".webm"}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _validate_repo_id(repo_id: str) -> None:
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,95}/[A-Za-z0-9][A-Za-z0-9._-]{0,95}", repo_id):
        raise ValueError("repo_id precisa ter o formato namespace/nome-modelo")


@dataclass(frozen=True)
class TemporalActivityHubModel:
    """Python inference API for the Hub bundle; it does not depend on the Typer CLI."""

    repo_id: str
    snapshot_dir: Path
    artifact_path: Path

    @classmethod
    def from_pretrained(
        cls, repo_id: str, *, revision: str = "main", token: str | None = None,
        cache_dir: Path | None = None,
    ) -> "TemporalActivityHubModel":
        from huggingface_hub import snapshot_download

        _validate_repo_id(repo_id)
        selected_token = token or os.environ.get("HF_TOKEN")
        snapshot = Path(snapshot_download(
            repo_id=repo_id,
            repo_type="model",
            revision=revision,
            token=selected_token,
            cache_dir=str(cache_dir) if cache_dir else None,
            allow_patterns=[
                "model.joblib", "model.json", "README.md",
                "model/mediapipe-pose-landmarker-full-1.task",
                "model/mediapipe-hand-landmarker-1.task",
            ],
        ))
        artifact = snapshot / "model.joblib"
        metadata_path = snapshot / "model.json"
        pose_path = snapshot / "model" / "mediapipe-pose-landmarker-full-1.task"
        hand_path = snapshot / "model" / "mediapipe-hand-landmarker-1.task"
        if not all(path.is_file() for path in (artifact, metadata_path, pose_path, hand_path)):
            raise FileNotFoundError("O repositório Hub não contém o pacote completo de inferência temporal")
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if _sha256(artifact) != metadata.get("model_sha256"):
            raise ValueError("SHA-256 dos pesos diverge dos metadados do modelo")
        expected_pose = metadata.get("pose_model_sha256")
        expected_hand = metadata.get("hand_model_sha256")
        if expected_pose and _sha256(pose_path) != expected_pose:
            raise ValueError("SHA-256 do modelo MediaPipe de pose diverge dos metadados")
        if expected_hand and _sha256(hand_path) != expected_hand:
            raise ValueError("SHA-256 do modelo MediaPipe de mãos diverge dos metadados")
        return cls(repo_id=repo_id, snapshot_dir=snapshot, artifact_path=artifact)

    def predict_video(self, video_path: Path) -> dict:
        from .temporal_activity import assess_temporal_paths

        results = assess_temporal_paths([Path(video_path)], self.snapshot_dir, self.artifact_path)
        return results[0]

    def predict_folder(self, folder: Path) -> list[dict]:
        root = Path(folder)
        if not root.is_dir():
            raise NotADirectoryError(root)
        videos = sorted(
            (path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in SUPPORTED_VIDEO_SUFFIXES),
            key=lambda path: path.as_posix().casefold(),
        )
        if not videos:
            raise ValueError("A pasta não contém vídeos suportados")
        from .temporal_activity import assess_temporal_paths

        return assess_temporal_paths(videos, self.snapshot_dir, self.artifact_path)



@dataclass(frozen=True)
class EvolvedTemporalLibrasHubModel:
    """Combined activity/content inference using the normal Hugging Face cache."""

    repo_id: str
    revision: str
    snapshot_dir: Path
    model: object

    @classmethod
    def from_pretrained(
        cls, repo_id: str = "mdba/libras-temporal-sign-activity-detector", *,
        revision: str = "main", token: str | None = None,
        cache_dir: Path | None = None,
    ) -> "EvolvedTemporalLibrasHubModel":
        from huggingface_hub import snapshot_download
        from .libras_identification import EvolvedTemporalLibrasModel

        _validate_repo_id(repo_id)
        snapshot = Path(snapshot_download(
            repo_id=repo_id, repo_type="model", revision=revision, token=token,
            cache_dir=str(cache_dir) if cache_dir else None,
            allow_patterns=[
                "model/activity-model.joblib", "model/activity-model.json",
                "model/content-head.joblib", "model/content-head.json", "README.md", "model-card.md",
                "model/mediapipe-pose-landmarker-full-1.task",
                "model/mediapipe-hand-landmarker-1.task",
            ],
        ))
        activity = snapshot / "model" / "activity-model.joblib"
        content = snapshot / "model" / "content-head.joblib"
        activity_metadata_path = activity.with_suffix(".json")
        content_metadata_path = content.with_suffix(".json")
        pose = snapshot / "model" / "mediapipe-pose-landmarker-full-1.task"
        hand = snapshot / "model" / "mediapipe-hand-landmarker-1.task"
        required = (activity, content, activity_metadata_path, content_metadata_path, pose, hand)
        if not all(path.is_file() for path in required):
            raise FileNotFoundError("O repositório não contém o pacote completo da evolução temporal")
        activity_metadata = json.loads(activity_metadata_path.read_text(encoding="utf-8"))
        content_metadata = json.loads(content_metadata_path.read_text(encoding="utf-8"))
        expected_activity = activity_metadata.get("model_sha256")
        expected_content = content_metadata.get("weights_sha256")
        if expected_activity and _sha256(activity) != expected_activity:
            raise ValueError("SHA-256 do checkpoint de atividade diverge dos metadados")
        if expected_content and _sha256(content) != expected_content:
            raise ValueError("SHA-256 do cabeçote de conteúdo diverge dos metadados")
        for path, key in ((pose, "pose_model_sha256"), (hand, "hand_model_sha256")):
            expected = activity_metadata.get(key)
            if expected and _sha256(path) != expected:
                raise ValueError(f"SHA-256 divergente para {path.name}")
        evolved = EvolvedTemporalLibrasModel.from_pretrained(
            app_root=snapshot, activity_artifact=activity, content_artifact=content,
        )
        return cls(repo_id=repo_id, revision=revision, snapshot_dir=snapshot, model=evolved)

    def predict_video(self, video_path: Path) -> dict:
        from .libras_identification import EvolvedTemporalLibrasModel

        if not isinstance(self.model, EvolvedTemporalLibrasModel):
            raise TypeError("O snapshot não carregou o modelo temporal evoluído")
        return self.model.predict_video(Path(video_path), app_root=self.snapshot_dir)

    def predict_folder(self, folder: Path) -> list[dict]:
        root = Path(folder)
        if not root.is_dir():
            raise NotADirectoryError(root)
        videos = sorted(
            (path for path in root.rglob("*") if path.is_file() and path.suffix.lower() in SUPPORTED_VIDEO_SUFFIXES),
            key=lambda path: path.as_posix().casefold(),
        )
        if not videos:
            raise ValueError("A pasta não contém vídeos suportados")
        return [self.predict_video(path) for path in videos]

def prepare_hub_bundle(
    *, app_root: Path, model_path: Path, output_dir: Path,
    license_id: str, license_review_manifest: Path,
) -> dict:
    """Stage only reviewed model/runtime files; never copies raw videos or credentials."""
    from .activity_detector import HAND_TASK, POSE_TASK

    if not license_id.strip():
        raise ValueError("A publicação exige identificador de licença")
    review_path = Path(license_review_manifest).expanduser().resolve()
    if not review_path.is_file():
        raise FileNotFoundError("Manifesto de revisão de licenças não encontrado")
    review = json.loads(review_path.read_text(encoding="utf-8"))
    evidence_refs = review.get("evidence_refs")
    if (
        review.get("status") != "APPROVED_FOR_PUBLICATION"
        or review.get("license") != license_id.strip()
        or not isinstance(evidence_refs, list)
        or not evidence_refs
        or not all(isinstance(item, str) and item.strip() for item in evidence_refs)
    ):
        raise ValueError("Manifesto de licenças precisa registrar APPROVED_FOR_PUBLICATION, licença coincidente e evidências")
    app_root = Path(app_root).resolve()
    artifact = Path(model_path).expanduser().resolve()
    metadata_path = artifact.with_suffix(".json")
    model_card_path = artifact.with_suffix(".md")
    pose_path, hand_path = app_root / "model" / POSE_TASK, app_root / "model" / HAND_TASK
    if not all(path.is_file() for path in (artifact, metadata_path, model_card_path, pose_path, hand_path)):
        raise FileNotFoundError("Pesos, metadados, model card ou dependências MediaPipe estão ausentes")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata.get("status") != "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED":
        raise ValueError("O pacote requer o estado experimental explícito nos metadados")
    if _sha256(artifact) != metadata.get("model_sha256"):
        raise ValueError("SHA-256 dos pesos não corresponde aos metadados")
    for path, key in ((pose_path, "pose_model_sha256"), (hand_path, "hand_model_sha256")):
        expected = metadata.get(key)
        if expected and _sha256(path) != expected:
            raise ValueError(f"SHA-256 divergente para {path.name}")

    output_dir = Path(output_dir).expanduser().resolve()
    if output_dir.exists():
        raise FileExistsError(output_dir)
    output_dir.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="libras-hub-stage-", dir=output_dir.parent) as temporary:
        staged = Path(temporary) / "bundle"
        staged.mkdir()
        shutil.copy2(artifact, staged / "model.joblib")
        shutil.copy2(metadata_path, staged / "model.json")
        shutil.copy2(model_card_path, staged / "model-card.md")
        assets = staged / "model"
        assets.mkdir()
        shutil.copy2(pose_path, assets / POSE_TASK)
        shutil.copy2(hand_path, assets / HAND_TASK)

        source_root = Path(__file__).resolve().parents[1]
        sdk_root = staged / "sdk" / "libras_translation"
        sdk_model = sdk_root / "model"
        sdk_model.mkdir(parents=True)
        shutil.copy2(source_root / "__init__.py", sdk_root / "__init__.py")
        shutil.copy2(source_root / "model" / "__init__.py", sdk_model / "__init__.py")
        for filename in ("activity_detector.py", "temporal_activity.py", "hub.py"):
            shutil.copy2(source_root / "model" / filename, sdk_model / filename)

        requirements = "\n".join((
            "huggingface_hub>=0.27", "imageio-ffmpeg==0.6.0", "mediapipe==0.10.31",
            "numpy>=2.2.6", "scikit-learn>=1.7.2", "",
        ))
        (staged / "requirements.txt").write_text(requirements, encoding="utf-8")
        sdk_project = (
            "[build-system]\n"
            "requires = [\"setuptools>=68\"]\n"
            "build-backend = \"setuptools.build_meta\"\n\n"
            "[project]\n"
            "name = \"libras-temporal-activity\"\n"
            "version = \"0.1.0\"\n"
            "description = \"Standalone experimental temporal sign-activity inference API\"\n"
            "requires-python = \">=3.11\"\n"
            "dependencies = [\n"
            "  \"huggingface_hub>=0.27\",\n"
            "  \"imageio-ffmpeg==0.6.0\",\n"
            "  \"mediapipe==0.10.31\",\n"
            "  \"numpy>=2.2.6\",\n"
            "  \"scikit-learn>=1.7.2\",\n"
            "]\n\n"
            "[tool.setuptools.packages.find]\n"
            "where = [\".\"]\n"
        )
        (staged / "sdk" / "pyproject.toml").write_text(sdk_project, encoding="utf-8")
        (staged / "inference.py").write_text(
            "from pathlib import Path\nimport argparse\nimport json\nimport sys\n\n"
            "ROOT = Path(__file__).resolve().parent\n"
            "sys.path.insert(0, str(ROOT / 'sdk'))\n"
            "from libras_translation.model.hub import TemporalActivityHubModel\n\n"
            "parser = argparse.ArgumentParser(description='Inferência temporal de atividade de sinalização')\n"
            "parser.add_argument('--repo-id', required=True)\n"
            "parser.add_argument('--video', type=Path, required=True)\n"
            "args = parser.parse_args()\n"
            "model = TemporalActivityHubModel.from_pretrained(args.repo_id)\n"
            "print(json.dumps(model.predict_video(args.video), ensure_ascii=False, indent=2))\n",
            encoding="utf-8",
        )
        model_card = model_card_path.read_text(encoding="utf-8")
        readme = (
            "---\n"
            f"license: {license_id.strip()}\n"
            "library_name: libras-translation\n"
            "pipeline_tag: video-classification\n"
            "tags:\n- sign-language\n- libras\n- temporal-activity\n---\n\n"
            "## Como usar\n\n"
            "Depois de baixar ou clonar os arquivos do modelo, instale o SDK a partir da pasta principal do pacote:\n\n"
            "```bash\npython -m pip install ./sdk\n```\n\n"
            "A API Python pode analisar um vídeo ou uma pasta inteira:\n\n"
            "```python\n"
            "from pathlib import Path\n"
            "from libras_translation.model.hub import TemporalActivityHubModel\n\n"
            "model = TemporalActivityHubModel.from_pretrained(\n"
            "    \"mdba/libras-temporal-sign-activity-detector\"\n"
            ")\n"
            "resultado_video = model.predict_video(Path(\"videos/exemplo.mp4\"))\n"
            "resultados_pasta = model.predict_folder(Path(\"videos/\"))\n"
            "```\n\n"
            "O resultado indica atividade parecida com sinalização; não confirma que o vídeo é Libras.\n\n"
            f"{model_card.rstrip()}\n"
        )
        (staged / "README.md").write_text(readme, encoding="utf-8")
        included = sorted(str(path.relative_to(staged)).replace("\\", "/") for path in staged.rglob("*") if path.is_file())
        release_manifest = {
            "release_status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            "license": license_id.strip(),
            "license_review_status": review["status"],
            "license_review_manifest_sha256": _sha256(review_path),
            "license_evidence_refs": evidence_refs,
            "files": {relative: _sha256(staged / Path(relative)) for relative in included},
            "source_model_sha256": metadata["model_sha256"],
            "includes_raw_videos": False,
            "inference_requires_cli": False,
        }
        (staged / "release-manifest.json").write_text(
            json.dumps(release_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
        )
        staged.rename(output_dir)
    return {"bundle_dir": output_dir, "file_count": len(included) + 1, "release_manifest": output_dir / "release-manifest.json"}


def publish_hub_bundle(
    *, repo_id: str, bundle_dir: Path, token: str | None = None, private: bool = False,
) -> dict:
    """Publish an already staged, license-reviewed bundle using HF_TOKEN from env if needed."""
    from huggingface_hub import HfApi
    from ..config import Settings

    _validate_repo_id(repo_id)
    bundle = Path(bundle_dir).expanduser().resolve()
    manifest_path, readme_path = bundle / "release-manifest.json", bundle / "README.md"
    if not manifest_path.is_file() or not readme_path.is_file():
        raise FileNotFoundError("Diretório não contém um pacote Hub preparado")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not manifest.get("license") or manifest.get("license_review_status") != "APPROVED_FOR_PUBLICATION" or not manifest.get("license_evidence_refs"):
        raise ValueError("Publicação requer licença revisada e evidência registrada")
    expected_files = manifest.get("files", {})
    for relative, expected_hash in expected_files.items():
        path = (bundle / relative).resolve()
        try:
            path.relative_to(bundle)
        except ValueError as exc:
            raise ValueError("Manifesto de publicação tenta acessar caminho fora do pacote") from exc
        if not path.is_file() or _sha256(path) != expected_hash:
            raise ValueError(f"Arquivo do pacote ausente ou alterado: {relative}")
    selected_token = token or Settings.hf_token()
    if not selected_token:
        raise RuntimeError("Defina HF_TOKEN no ambiente para publicar no Hugging Face")
    api = HfApi(token=selected_token)
    api.whoami()
    api.create_repo(repo_id=repo_id, repo_type="model", private=private, exist_ok=True)
    commit = api.upload_folder(
        repo_id=repo_id, repo_type="model", folder_path=str(bundle),
        commit_message="Publica pacote experimental do avaliador temporal de Libras",
    )
    return {"repo_id": repo_id, "url": f"https://huggingface.co/{repo_id}", "commit": getattr(commit, "oid", None), "private": private}
