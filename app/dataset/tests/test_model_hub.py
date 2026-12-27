from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from libras_translation.model.hub import (
    TemporalActivityHubModel,
    prepare_hub_bundle,
    publish_hub_bundle,
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ModelHubTests(unittest.TestCase):
    def _make_license_review(self, path: Path) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            "status": "APPROVED_FOR_PUBLICATION", "license": "apache-2.0",
            "evidence_refs": ["https://example.org/license-review-fixture"],
        }), encoding="utf-8")
        return path

    def _make_artifacts(self, root: Path) -> tuple[Path, Path]:
        model_root = root / "model"
        model_root.mkdir(parents=True)
        artifact = model_root / "temporal.joblib"
        artifact.write_bytes(b"fixture experimental weights")
        pose = model_root / "mediapipe-pose-landmarker-full-1.task"
        hand = model_root / "mediapipe-hand-landmarker-1.task"
        pose.write_bytes(b"pose fixture")
        hand.write_bytes(b"hand fixture")
        artifact.with_suffix(".json").write_text(json.dumps({
            "status": "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED",
            "model_version": "temporal-window-activity-v1",
            "model_sha256": sha256(artifact),
            "pose_model_sha256": sha256(pose),
            "hand_model_sha256": sha256(hand),
        }), encoding="utf-8")
        artifact.with_suffix(".md").write_text(
            "Experimental activity candidate; does not identify Libras or decide gloss-free readiness.",
            encoding="utf-8",
        )
        return artifact, model_root

    def test_from_pretrained_downloads_model_bundle_and_checks_hashes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            snapshot = Path(directory)
            artifact, _ = self._make_artifacts(snapshot)
            (snapshot / "model" / artifact.name).rename(snapshot / "model.joblib")
            (snapshot / "model" / "temporal.json").rename(snapshot / "model.json")
            with patch("huggingface_hub.snapshot_download", return_value=str(snapshot)) as download:
                model = TemporalActivityHubModel.from_pretrained("research/libras-temporal-sign-activity-detector")
            self.assertEqual(model.repo_id, "research/libras-temporal-sign-activity-detector")
            self.assertEqual(model.artifact_path, snapshot / "model.joblib")
            self.assertEqual(download.call_args.kwargs["repo_type"], "model")
            self.assertFalse(any("cli" in path for path in download.call_args.kwargs["allow_patterns"]))

    def test_from_pretrained_rejects_weight_hash_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            snapshot = Path(directory)
            artifact, _ = self._make_artifacts(snapshot)
            (snapshot / "model" / artifact.name).rename(snapshot / "model.joblib")
            metadata = json.loads((snapshot / "model" / "temporal.json").read_text(encoding="utf-8"))
            metadata["model_sha256"] = "0" * 64
            (snapshot / "model" / "temporal.json").rename(snapshot / "model.json")
            (snapshot / "model.json").write_text(json.dumps(metadata), encoding="utf-8")
            with patch("huggingface_hub.snapshot_download", return_value=str(snapshot)):
                with self.assertRaisesRegex(ValueError, "SHA-256 dos pesos"):
                    TemporalActivityHubModel.from_pretrained("research/libras-temporal-sign-activity-detector")

    def test_python_prediction_api_does_not_route_through_cli(self) -> None:
        model = TemporalActivityHubModel("research/model", Path("snapshot"), Path("snapshot/model.joblib"))
        expected = {"evidence_summary": {"CANDIDATE_ACTIVITY": 1}}
        with patch("libras_translation.model.temporal_activity.assess_temporal_paths", return_value=[expected]) as assess:
            result = model.predict_video(Path("sample.mp4"))
        self.assertEqual(result, expected)
        self.assertEqual(assess.call_args.args[1], Path("snapshot"))

    def test_bundle_stages_only_model_runtime_and_sdk_files_with_reviewed_license(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            artifact, app_root = self._make_artifacts(root / "app")
            bundle = root / "publish" / "bundle"
            with self.assertRaisesRegex(ValueError, "identificador de licença"):
                prepare_hub_bundle(app_root=app_root.parent, model_path=artifact, output_dir=bundle,
                    license_id="", license_review_manifest=root / "missing-review.json")
            result = prepare_hub_bundle(
                app_root=app_root.parent, model_path=artifact, output_dir=bundle,
                license_id="apache-2.0", license_review_manifest=self._make_license_review(root / "review.json"),
            )
            self.assertEqual(result["bundle_dir"], bundle)
            self.assertTrue((bundle / "inference.py").is_file())
            self.assertTrue((bundle / "sdk/libras_translation/model/hub.py").is_file())
            self.assertTrue((bundle / "sdk/pyproject.toml").is_file())
            self.assertIn("pip install ./sdk", (bundle / "README.md").read_text(encoding="utf-8"))
            self.assertIn("predict_folder", (bundle / "README.md").read_text(encoding="utf-8"))
            self.assertTrue((bundle / "model.joblib").is_file())
            self.assertTrue((bundle / "requirements.txt").is_file())
            self.assertFalse(any(path.name.lower() in {".env", "v-librasil-raw", "minds-libras-raw"} for path in bundle.rglob("*")))
            self.assertFalse(json.loads((bundle / "release-manifest.json").read_text(encoding="utf-8"))["includes_raw_videos"])
            with self.assertRaises(FileExistsError):
                prepare_hub_bundle(app_root=app_root.parent, model_path=artifact, output_dir=bundle,
                    license_id="apache-2.0", license_review_manifest=self._make_license_review(root / "review-again.json"))

    def test_publisher_reads_token_from_environment_and_verifies_bundle_hashes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            artifact, app_root = self._make_artifacts(root / "app")
            bundle = root / "bundle"
            prepare_hub_bundle(
                app_root=app_root.parent, model_path=artifact, output_dir=bundle,
                license_id="apache-2.0", license_review_manifest=self._make_license_review(root / "review.json"),
            )

            class FakeApi:
                def __init__(self, token):
                    self.token = token
                    self.created = []
                    self.uploaded = []

                def whoami(self):
                    return {"name": "research"}

                def create_repo(self, **kwargs):
                    self.created.append(kwargs)

                def upload_folder(self, **kwargs):
                    self.uploaded.append(kwargs)
                    return type("Commit", (), {"oid": "abc123"})()

            api = FakeApi("token-fixture")
            with patch("huggingface_hub.HfApi", return_value=api):
                result = publish_hub_bundle(
                    repo_id="research/libras-temporal-sign-activity-detector",
                    bundle_dir=bundle, token="token-fixture", private=False,
                )
            self.assertEqual(result["commit"], "abc123")
            self.assertFalse(api.created[0]["private"])
            self.assertEqual(api.uploaded[0]["repo_type"], "model")
            with (bundle / "README.md").open("a", encoding="utf-8") as readme:
                readme.write("tampered\n")
            with patch("huggingface_hub.HfApi", return_value=api):
                with self.assertRaisesRegex(ValueError, "alterado"):
                    publish_hub_bundle(
                        repo_id="research/libras-temporal-sign-activity-detector",
                        bundle_dir=bundle, token="token-fixture",
                    )

    def test_publisher_requires_environment_token_when_no_token_is_passed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            artifact, app_root = self._make_artifacts(root / "app")
            bundle = root / "bundle"
            prepare_hub_bundle(
                app_root=app_root.parent, model_path=artifact, output_dir=bundle,
                license_id="apache-2.0", license_review_manifest=self._make_license_review(root / "review.json"),
            )
            with patch("libras_translation.config.Settings.hf_token", return_value=None):
                with self.assertRaisesRegex(RuntimeError, "HF_TOKEN"):
                    publish_hub_bundle(
                        repo_id="research/libras-temporal-sign-activity-detector", bundle_dir=bundle,
                    )

    def test_publisher_reads_project_dotenv_token_through_settings(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            artifact, app_root = self._make_artifacts(root / "app")
            bundle = root / "bundle"
            prepare_hub_bundle(
                app_root=app_root.parent, model_path=artifact, output_dir=bundle,
                license_id="apache-2.0", license_review_manifest=self._make_license_review(root / "review.json"),
            )

            class FakeApi:
                def __init__(self, token):
                    self.token = token

                def whoami(self):
                    return {"name": "research"}

                def create_repo(self, **kwargs):
                    return None

                def upload_folder(self, **kwargs):
                    return type("Commit", (), {"oid": "dotenv123"})()

            with patch("libras_translation.config.Settings.hf_token", return_value="dotenv-fixture"):
                with patch("huggingface_hub.HfApi", side_effect=lambda token: FakeApi(token)) as factory:
                    result = publish_hub_bundle(
                        repo_id="research/libras-temporal-sign-activity-detector", bundle_dir=bundle,
                    )
            self.assertEqual(result["commit"], "dotenv123")
            self.assertEqual(factory.call_args.kwargs["token"], "dotenv-fixture")


if __name__ == "__main__":
    unittest.main()
