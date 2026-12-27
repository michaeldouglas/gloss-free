from __future__ import annotations

import hashlib
import json
import platform
import subprocess
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, precision_recall_fscore_support
from libras_translation.model.temporal_activity import TemporalFeatureSequence, flow_timestamps

ACTIVITY_MODEL_VERSION = "mediapipe-local-activity-features-v2-square-letterbox"
SAMPLE_FPS = 10.0
FRAME_WIDTH = 640
FRAME_HEIGHT = 640
DGS_REPOSITORY = "https://github.com/sign-language-processing/detection-train"
DGS_COMMIT = "2bd0964d709b80e2d488292b43702553b9cb41a2"
DGS_CHECKPOINT = f"pretrained-dgs-sign-activity-{DGS_COMMIT}.h5"
DGS_SHA256 = "a3bc140532b85edf9b58b4e12c1eae800f8ead06f4dc53e705a84c2d51209216"
POSE_TASK = "mediapipe-pose-landmarker-full-1.task"
HAND_TASK = "mediapipe-hand-landmarker-1.task"
EXPERIMENTAL_STATUS = "EXPERIMENTAL_NOT_SCIENTIFICALLY_VALIDATED"


def _sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _optional_package_version(distribution: str) -> str:
    """Record absent optional runtime packages without blocking metadata-only work."""
    try:
        return version(distribution)
    except PackageNotFoundError:
        return "NOT_INSTALLED (optional dependency)"


def _decode_video(video_path: Path, *, ffmpeg: str | None = None) -> tuple[np.ndarray, float]:
    if not video_path.is_file():
        raise FileNotFoundError(video_path)
    if ffmpeg is None:
        try:
            import imageio_ffmpeg
        except ImportError as exc:
            raise RuntimeError("Instale o extra opcional do modelo: uv sync --extra activity-model") from exc
        ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    vf = (
            f"fps={SAMPLE_FPS:g},scale={FRAME_WIDTH}:{FRAME_HEIGHT}:force_original_aspect_ratio=decrease:flags=area,"
        f"pad={FRAME_WIDTH}:{FRAME_HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=black,format=rgb24"
    )
    decoded = subprocess.run(
        [ffmpeg, "-nostdin", "-v", "error", "-i", str(video_path), "-an", "-sn", "-dn", "-vf", vf,
         "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1"],
        check=True, capture_output=True, timeout=600,
    )
    frame_bytes = FRAME_WIDTH * FRAME_HEIGHT * 3
    if not decoded.stdout or len(decoded.stdout) % frame_bytes:
        raise ValueError("FFmpeg não produziu sequência RGB integral")
    frames = np.frombuffer(decoded.stdout, dtype=np.uint8).reshape(-1, FRAME_HEIGHT, FRAME_WIDTH, 3)
    return frames, float(len(frames) / SAMPLE_FPS)
def _landmarks_from_frames(frames: np.ndarray, pose_landmarker, hand_landmarker, mp) -> tuple[np.ndarray, np.ndarray, dict]:
    points = np.zeros((len(frames), 75, 2), dtype=np.float32)
    visible = np.zeros((len(frames), 75), dtype=np.float32)
    shoulder_centers = np.zeros((len(frames), 2), dtype=np.float32)
    shoulder_widths = np.zeros(len(frames), dtype=np.float32)
    shoulder_valid = np.zeros(len(frames), dtype=bool)
    pose_detected = hand_detected = left_counts = right_counts = 0
    hidden_pose_indices = (25, 26, 27, 28, 29, 30, 31, 32)
    for frame_index, frame in enumerate(frames):
        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        # IMAGE mode is stateless, so landmark tracking cannot leak from one source video to the next.
        pose_result = pose_landmarker.detect(image)
        hand_result = hand_landmarker.detect(image)
        pose = pose_result.pose_landmarks[0] if pose_result.pose_landmarks else None
        if pose is not None:
            xy = np.asarray([(point.x, point.y) for point in pose], dtype=np.float32)
            if xy.shape != (33, 2):
                raise ValueError(f"PoseLandmarker retornou {xy.shape}, esperado (33,2)")
            confidences = np.asarray([getattr(point, "visibility", 1.0) or 0.0 for point in pose], dtype=np.float32)
            left_shoulder, right_shoulder = xy[11], xy[12]
            shoulder_width = float(np.linalg.norm(left_shoulder - right_shoulder))
            if np.isfinite(shoulder_width) and shoulder_width > 1e-6:
                shoulder_centers[frame_index] = (left_shoulder + right_shoulder) / 2.0
                shoulder_widths[frame_index] = shoulder_width
                shoulder_valid[frame_index] = True
                points[frame_index, :33] = xy
                visible[frame_index, :33] = np.clip(confidences, 0, 1)
                visible[frame_index, list(hidden_pose_indices)] = 0.0
                pose_detected += 1
        if hand_result.hand_landmarks and pose is not None and shoulder_valid[frame_index]:
            handedness = hand_result.handedness
            for hand_index, landmarks in enumerate(hand_result.hand_landmarks):
                label = handedness[hand_index][0].category_name.lower() if hand_index < len(handedness) and handedness[hand_index] else ""
                if label not in {"left", "right"}:
                    continue
                start = 33 if label == "left" else 54
                hand_xy = np.asarray([(point.x, point.y) for point in landmarks], dtype=np.float32)
                if hand_xy.shape != (21, 2):
                    continue
                points[frame_index, start:start + 21] = hand_xy
                category = handedness[hand_index][0]
                visible[frame_index, start:start + 21] = np.clip(float(getattr(category, "score", 1.0)), 0.0, 1.0)
                hand_detected += 1
                if label == "left":
                    left_counts += 1
                else:
                    right_counts += 1
    if shoulder_valid.any():
        # Matches upstream pose-format normalization: sequence-average shoulder midpoint and width.
        center = shoulder_centers[shoulder_valid].mean(axis=0)
        mean_shoulder_width = float(shoulder_widths[shoulder_valid].mean())
        if mean_shoulder_width > 1e-6:
            normalized = (points - center) / mean_shoulder_width
            points = np.where(visible[..., np.newaxis] > 0, normalized, 0.0).astype(np.float32)
        points[:, list(hidden_pose_indices)] = 0.0
    diagnostics = {
        "normalization": "sequence_mean_shoulder_midpoint_and_width; upstream DGS pose-format convention",
        "frame_count": int(len(frames)),
        "pose_frame_coverage": float(pose_detected / max(1, len(frames))),
        "hand_observation_count": int(hand_detected),
        "hand_visibility_confidence_proxy": "handedness category confidence repeated for detected hand landmarks; not landmark-specific visibility",
        "left_hand_frame_count": left_counts,
        "right_hand_frame_count": right_counts,
        "sample_fps": SAMPLE_FPS,
        "input_frame_size": [FRAME_WIDTH, FRAME_HEIGHT],
    }
    return points, visible, diagnostics
def _create_landmark_tasks(pose_model: Path, hand_model: Path):
    try:
        import mediapipe as mp
        from mediapipe.tasks import python
        from mediapipe.tasks.python import vision
    except ImportError as exc:
        raise RuntimeError("Instale MediaPipe com uv sync --extra activity-model") from exc
    if not pose_model.is_file() or not hand_model.is_file():
        raise FileNotFoundError("Pesos oficiais MediaPipe ausentes em app/model/")
    pose_options = vision.PoseLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path=str(pose_model)),
        running_mode=vision.RunningMode.IMAGE, num_poses=1, output_segmentation_masks=False,
    )
    hand_options = vision.HandLandmarkerOptions(
        base_options=python.BaseOptions(model_asset_path=str(hand_model)),
        running_mode=vision.RunningMode.IMAGE, num_hands=2,
        min_hand_detection_confidence=0.5, min_hand_presence_confidence=0.5, min_tracking_confidence=0.5,
    )
    return mp, vision.PoseLandmarker.create_from_options(pose_options), vision.HandLandmarker.create_from_options(hand_options)


def _landmarks_to_sequence(frames: np.ndarray, *, pose_model: Path, hand_model: Path) -> tuple[np.ndarray, np.ndarray, dict]:
    mp, pose_landmarker, hand_landmarker = _create_landmark_tasks(pose_model, hand_model)
    try:
        points, visible, diagnostics = _landmarks_from_frames(frames, pose_landmarker, hand_landmarker, mp)
    finally:
        pose_landmarker.close()
        hand_landmarker.close()
    diagnostics["pose_model_sha256"] = _sha(pose_model)
    diagnostics["hand_model_sha256"] = _sha(hand_model)
    return points, visible, diagnostics


class ActivityFeatureExtractor:
    """Reusable pretrained MediaPipe pose/hand feature extractor."""
    def __init__(self, app_root: Path):
        self.app_root = app_root
        self.model_dir = app_root / "model"
        self.pose_task = self.model_dir / POSE_TASK
        self.hand_task = self.model_dir / HAND_TASK
        self.mp, self.pose_landmarker, self.hand_landmarker = _create_landmark_tasks(self.pose_task, self.hand_task)

    def close(self) -> None:
        self.pose_landmarker.close()
        self.hand_landmarker.close()

    def extract(self, video_path: Path) -> tuple[np.ndarray, dict]:
        frames, duration = _decode_video(video_path)
        points, visible, diagnostics = _landmarks_from_frames(frames, self.pose_landmarker, self.hand_landmarker, self.mp)
        diagnostics["pose_model_sha256"] = _sha(self.pose_task)
        diagnostics["hand_model_sha256"] = _sha(self.hand_task)
        if diagnostics["pose_frame_coverage"] == 0.0:
            return np.zeros(19, dtype=np.float32), {
                "status": "INSUFFICIENT_EVIDENCE", "reason": "POSE_NOT_DETECTED", "duration_seconds": duration,
                "input_sha256": _sha(video_path), **diagnostics,
            }
        flow = _flow_sequence(points, visible)
        features = _video_feature_vector(flow, visible[1:])
        return features, {
            "status": "SUCCESS", "reason": None, "duration_seconds": duration, "input_sha256": _sha(video_path), **diagnostics,
        }

    def extract_temporal(self, video_path: Path) -> tuple[TemporalFeatureSequence, np.ndarray, dict]:
        """Extract ordered pairwise motion without changing the legacy video vector."""
        frames, duration = _decode_video(video_path)
        points, visible, diagnostics = _landmarks_from_frames(
            frames, self.pose_landmarker, self.hand_landmarker, self.mp,
        )
        diagnostics["pose_model_sha256"] = _sha(self.pose_task)
        diagnostics["hand_model_sha256"] = _sha(self.hand_task)
        frame_timestamps = np.arange(len(frames), dtype=np.float64) / SAMPLE_FPS
        timestamps = flow_timestamps(frame_timestamps)
        if len(frames) < 2:
            flow = np.zeros((0, 75), dtype=np.float32)
            pair_visibility = np.zeros((0, 75), dtype=np.float32)
        else:
            flow = _flow_sequence(points, visible)
            pair_visibility = np.minimum(visible[:-1], visible[1:])
        status = "SUCCESS" if diagnostics["pose_frame_coverage"] > 0 and len(flow) else "INSUFFICIENT_EVIDENCE"
        sequence = TemporalFeatureSequence.from_arrays(
            timestamps_seconds=timestamps,
            flow=flow,
            visibility=pair_visibility,
            extraction_status=status,
        )
        legacy_features = (
            _video_feature_vector(flow, pair_visibility)
            if len(flow)
            else np.zeros(19, dtype=np.float32)
        )
        diagnostics.update({
            "status": status,
            "reason": None if status == "SUCCESS" else "INSUFFICIENT_TEMPORAL_LANDMARK_EVIDENCE",
            "duration_seconds": duration,
            "input_sha256": _sha(video_path),
            "temporal_feature_schema": sequence.feature_schema_version,
            "temporal_sample_count": int(len(timestamps)),
            "temporal_timestamp_reference": "midpoint_between_adjacent_samples_at_existing_10_fps",
        })
        return sequence, legacy_features, diagnostics

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
        return False
def _flow_sequence(points: np.ndarray, visible: np.ndarray, fps: float = SAMPLE_FPS) -> np.ndarray:
    points = np.asarray(points, dtype=np.float32)
    visible = np.asarray(visible, dtype=np.float32)
    if points.ndim != 3 or points.shape[1:] != (75, 2) or visible.shape != points.shape[:2]:
        raise ValueError("Contrato de landmarks inválido; esperado (frames,75,2) e visibilidade pareada")
    if len(points) < 2:
        raise ValueError("Sequência curta demais para calcular movimento")
    delta = np.diff(points, axis=0)
    valid = (visible[:-1] > 0) & (visible[1:] > 0)
    flow = np.linalg.norm(delta, axis=-1) * float(fps)
    return np.where(valid, flow, 0.0).astype(np.float32)


def _video_feature_vector(flow: np.ndarray, visible: np.ndarray) -> np.ndarray:
    flow = np.asarray(flow, dtype=np.float32)
    visible = np.asarray(visible, dtype=np.float32)
    if flow.ndim != 2 or flow.shape[1] != 75 or visible.shape != (len(flow), 75):
        raise ValueError("Contrato temporal incompatível; esperado fluxo (frames,75) e visibilidade pareada")
    result = []
    regions = (flow, flow[:, :33], flow[:, 33:54], flow[:, 54:75])
    for values in regions:
        result.extend([float(np.mean(values)), float(np.std(values)), float(np.quantile(values, 0.9)), float(np.max(values))])
    result.extend([float(np.mean(visible[:, :33])), float(np.mean(visible[:, 33:54])), float(np.mean(visible[:, 54:75]))])
    vector = np.asarray(result, dtype=np.float32)
    if not np.isfinite(vector).all():
        raise ValueError("Características não finitas")
    return vector
def extract_video_features(video_path: Path, app_root: Path) -> tuple[np.ndarray, dict]:
    with ActivityFeatureExtractor(app_root) as extractor:
        return extractor.extract(video_path)


def extract_inventory_features(inventory_csv: Path, app_root: Path, *, run_id: str) -> dict:
    import pandas as pd
    inventory = pd.read_csv(inventory_csv)
    required = {"source_dataset", "source_id", "path", "sha256", "partition", "supervision_role", "evidence_reliability", "split_group", "file_status", "split_status"}
    if not required.issubset(inventory.columns):
        raise ValueError(f"Colunas ausentes no inventário: {sorted(required - set(inventory.columns))}")
    selected = inventory[
        inventory.supervision_role.isin(["PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"])
        & inventory.file_status.eq("PRESENT")
        & inventory.split_status.eq("INCLUDED")
    ].copy()
    cache_root = app_root / "data" / "processed" / "signing-activity" / "feature-cache"
    output = app_root / "data" / "processed" / "signing-activity" / f"video-features-{run_id}.csv"
    if output.exists():
        raise FileExistsError(output)
    rows = []
    failures: dict[str, int] = {}
    cache_hits = 0
    pose_sha = None
    with ActivityFeatureExtractor(app_root) as extractor:
        pose_sha = _sha(extractor.pose_task)
        hand_sha = _sha(extractor.hand_task)
        for index, source in enumerate(selected.to_dict("records"), start=1):
            path = Path(source["path"])
            cache_key = hashlib.sha256(
                f"{source['sha256']}:{source['partition']}:{ACTIVITY_MODEL_VERSION}:{pose_sha}:{hand_sha}:{SAMPLE_FPS}".encode()
            ).hexdigest()
            cache_path = cache_root / f"{cache_key}.json"
            if cache_path.is_file():
                cached = json.loads(cache_path.read_text(encoding="utf-8"))
                cache_hits += 1
            else:
                try:
                    vector, diagnostics = extractor.extract(path)
                    cached = {"feature_status": diagnostics["status"], "feature_vector": vector.tolist(), "diagnostics": diagnostics, "error": None}
                except Exception as exc:
                    reason = type(exc).__name__
                    failures[reason] = failures.get(reason, 0) + 1
                    cached = {"feature_status": "ERROR", "feature_vector": None, "diagnostics": {}, "error": f"{reason}: {exc}"}
                cache_root.mkdir(parents=True, exist_ok=True)
                temporary = cache_path.with_suffix(".json.tmp")
                if temporary.exists():
                    raise FileExistsError(temporary)
                temporary.write_text(json.dumps(cached, ensure_ascii=False) + "\n", encoding="utf-8")
                temporary.replace(cache_path)
            rows.append({
                **{key: source[key] for key in ("source_dataset", "source_id", "source_label", "partition", "supervision_role", "evidence_reliability", "split_group", "sha256")},
                "feature_status": cached["feature_status"],
                "feature_json": json.dumps(cached["feature_vector"], separators=(",", ":")) if cached["feature_vector"] is not None else None,
                "diagnostics_json": json.dumps(cached["diagnostics"], ensure_ascii=False, separators=(",", ":")),
                "error": cached["error"],
            })
            if index % 25 == 0 or index == len(selected):
                print(f"Extração de landmarks e fluxo: {index}/{len(selected)}", flush=True)
    result = pd.DataFrame(rows)
    result.to_csv(output, index=False)
    manifest = {
        "run_id": run_id,
        "input_inventory": str(inventory_csv),
        "selected_rows": len(selected),
        "success_count": int(result.feature_status.eq("SUCCESS").sum()),
        "insufficient_evidence_count": int(result.feature_status.eq("INSUFFICIENT_EVIDENCE").sum()),
        "error_count": int(result.feature_status.eq("ERROR").sum()),
        "error_types": failures,
        "cache_hits": cache_hits,
        "output": str(output),
        "sample_fps": SAMPLE_FPS,
        "frame_size": [FRAME_WIDTH, FRAME_HEIGHT],
        "raw_sources_written": False,
    }
    manifest_path = output.with_suffix(".manifest.json")
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"features": output, "manifest": manifest_path, "summary": manifest}
def _classification_metrics(y_true: np.ndarray, y_pred: np.ndarray, labels: list[str]) -> dict:
    matrix = confusion_matrix(y_true, y_pred, labels=labels).tolist()
    precision, recall, f1, support = precision_recall_fscore_support(y_true, y_pred, labels=labels, zero_division=0)
    return {
        "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
        "confusion_matrix_labels": labels,
        "confusion_matrix": matrix,
        "per_label": {label: {"precision": float(precision[i]), "recall": float(recall[i]), "f1": float(f1[i]), "support": int(support[i])} for i, label in enumerate(labels)},
    }


def train_activity_adapter(features_csv: Path, app_root: Path, *, run_id: str) -> dict:
    import pandas as pd

    table = pd.read_csv(features_csv)
    required = {"source_dataset", "source_id", "partition", "supervision_role", "evidence_reliability", "feature_json", "feature_status", "split_group"}
    if not required.issubset(table.columns):
        raise ValueError(f"Colunas ausentes no cache de features: {sorted(required - set(table.columns))}")
    table = table[table.supervision_role.isin(["PRELIMINARY_POSITIVE", "WEAK_NEGATIVE_CANDIDATE"]) & table.feature_status.eq("SUCCESS")].copy()
    table["target"] = np.where(table.supervision_role.eq("PRELIMINARY_POSITIVE"), "SIGN_ACTIVITY_PRELIMINARY", "HMDB_WEAK_NEGATIVE_CANDIDATE")
    if table.groupby("partition").target.nunique().get("train", 0) != 2:
        raise ValueError("Treino requer evidência positiva preliminar e candidatos negativos fracos")
    if table.groupby("partition").target.nunique().get("validation", 0) != 2:
        raise ValueError("Validação requer ambas as classes sob seus rótulos de evidência")
    if table.groupby("partition").target.nunique().get("test", 0) != 2:
        raise ValueError("Teste requer ambas as classes sob seus rótulos de evidência")
    # Source identities and labels are metadata only; they are not predictors.
    X = np.stack([np.asarray(json.loads(value), dtype=np.float32) for value in table.feature_json])
    y = table.target.to_numpy()
    train_mask = table.partition.eq("train").to_numpy()
    validation_mask = table.partition.eq("validation").to_numpy()
    test_mask = table.partition.eq("test").to_numpy()
    if len({*table.loc[train_mask, "split_group"]} & {*table.loc[validation_mask, "split_group"]}) or len({*table.loc[train_mask, "split_group"]} & {*table.loc[test_mask, "split_group"]}) or len({*table.loc[validation_mask, "split_group"]} & {*table.loc[test_mask, "split_group"]}):
        raise ValueError("Vazamento de grupos entre treino, validação e teste")

    search = []
    best = None
    for c_value in (0.01, 0.1, 1.0, 10.0):
        classifier = LogisticRegression(C=c_value, class_weight="balanced", max_iter=2000, random_state=20261206)
        classifier.fit(X[train_mask], y[train_mask])
        validation_pred = classifier.predict(X[validation_mask])
        score = balanced_accuracy_score(y[validation_mask], validation_pred)
        row = {"C": c_value, "validation_balanced_accuracy_on_declared_labels": float(score)}
        search.append(row)
        if best is None or score > best["score"]:
            best = {"score": float(score), "C": c_value}
    classifier = LogisticRegression(C=best["C"], class_weight="balanced", max_iter=2000, random_state=20261206)
    classifier.fit(X[train_mask], y[train_mask])
    test_pred = classifier.predict(X[test_mask])
    test_prob = classifier.predict_proba(X[test_mask])
    labels = list(classifier.classes_)
    label_to_prob = {label: test_prob[:, index] for index, label in enumerate(labels)}
    predictions = table.loc[test_mask, ["source_dataset", "source_id", "source_label", "partition", "supervision_role", "evidence_reliability", "split_group"]].copy()
    predictions["predicted_activity_label"] = test_pred
    predictions["confidence_margin_uncalibrated"] = np.max(test_prob, axis=1) - np.partition(test_prob, -2, axis=1)[:, -2]
    predictions["probability_preliminary_sign_activity"] = label_to_prob["SIGN_ACTIVITY_PRELIMINARY"]
    predictions["error_interpretation"] = np.where(
        (predictions.evidence_reliability == "WEAK_NEGATIVE_CANDIDATE") & (predictions.predicted_activity_label == "SIGN_ACTIVITY_PRELIMINARY"),
        "WEAK_LABEL_FALSE_POSITIVE_CANDIDATE", np.where(
            (predictions.evidence_reliability == "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE") & (predictions.predicted_activity_label == "HMDB_WEAK_NEGATIVE_CANDIDATE"),
            "PRELIMINARY_POSITIVE_FALSE_NEGATIVE_CANDIDATE", "NO_ERROR_AGAINST_DECLARED_SOURCE_LABEL"))

    test_evaluation = predictions.copy()
    test_evaluation["correct_against_declared_label"] = test_pred == y[test_mask]
    per_source_test_metrics = {}
    for source_name, group in test_evaluation.groupby(["source_dataset", "evidence_reliability"], dropna=False):
        key = "|".join(str(part) for part in source_name)
        per_source_test_metrics[key] = {
            "n": int(len(group)),
            "correct_against_declared_label": int(group.correct_against_declared_label.sum()),
            "incorrect_against_declared_label": int((~group.correct_against_declared_label).sum()),
            "weak_label_false_positive_candidates": int((group.error_interpretation == "WEAK_LABEL_FALSE_POSITIVE_CANDIDATE").sum()),
            "preliminary_positive_false_negative_candidates": int((group.error_interpretation == "PRELIMINARY_POSITIVE_FALSE_NEGATIVE_CANDIDATE").sum()),
            "interpretation": "Counts are conditional on source labels and reliability class; not gold-reference error rates.",
        }
    per_source_label_test_metrics = {}
    for source_name, group in test_evaluation.groupby(["source_dataset", "source_label", "evidence_reliability"], dropna=False):
        key = "|".join(str(part) for part in source_name)
        per_source_label_test_metrics[key] = {
            "n": int(len(group)),
            "correct_against_declared_label": int(group.correct_against_declared_label.sum()),
            "incorrect_against_declared_label": int((~group.correct_against_declared_label).sum()),
            "predicted_sign_activity_count": int(group.predicted_activity_label.eq("SIGN_ACTIVITY_PRELIMINARY").sum()),
            "weak_label_false_positive_candidates": int(group.error_interpretation.eq("WEAK_LABEL_FALSE_POSITIVE_CANDIDATE").sum()),
            "preliminary_positive_false_negative_candidates": int(group.error_interpretation.eq("PRELIMINARY_POSITIVE_FALSE_NEGATIVE_CANDIDATE").sum()),
            "interpretation": "Per original source action/class label; not gold-reference error rates.",
        }

    # Exploratory abstention curve selected on validation labels only; test remains untouched for final evaluation.
    validation_prob = classifier.predict_proba(X[validation_mask])
    validation_margins = np.max(validation_prob, axis=1) - np.partition(validation_prob, -2, axis=1)[:, -2]
    validation_pred = classifier.predict(X[validation_mask])
    validation_correct = validation_pred == y[validation_mask]
    validation_rows = table.loc[validation_mask, ["source_dataset", "evidence_reliability"]].reset_index(drop=True)
    abstention_curve = []
    for quantile in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
        cutoff = float(np.quantile(validation_margins, quantile))
        accepted = validation_margins >= cutoff
        abstention_curve.append({
            "validation_margin_quantile": quantile,
            "exploratory_margin_cutoff": cutoff,
            "validation_coverage": float(accepted.mean()),
            "validation_conditional_error_on_declared_labels": float(1.0 - validation_correct[accepted].mean()) if accepted.any() else None,
            "label_interpretation": "Weak-label/preliminary-source conditional error only; not a scientifically validated abstention threshold.",
        })
    abstention_curve_by_source = {}
    for source_name, indexes in validation_rows.groupby(["source_dataset", "evidence_reliability"], dropna=False).groups.items():
        selected_indexes = np.asarray(list(indexes), dtype=int)
        key = "|".join(str(part) for part in source_name)
        rows_for_source = []
        source_margins = validation_margins[selected_indexes]
        source_correct = validation_correct[selected_indexes]
        test_source = test_evaluation[
            test_evaluation.source_dataset.eq(source_name[0])
            & test_evaluation.evidence_reliability.eq(source_name[1])
        ]
        for quantile in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
            cutoff = float(np.quantile(source_margins, quantile))
            accepted = source_margins >= cutoff
            test_accepted = test_source.confidence_margin_uncalibrated >= cutoff
            rows_for_source.append({
                "n": int(len(selected_indexes)),
                "validation_margin_quantile": quantile,
                "exploratory_margin_cutoff": cutoff,
                "validation_coverage": float(accepted.mean()),
                "validation_conditional_error_on_declared_labels": float(1.0 - source_correct[accepted].mean()) if accepted.any() else None,
                "heldout_test_n": int(len(test_source)),
                "heldout_test_coverage_at_validation_cutoff": float(test_accepted.mean()) if len(test_source) else None,
                "heldout_test_conditional_error_at_validation_cutoff": float(1.0 - test_source.loc[test_accepted, "correct_against_declared_label"].mean()) if test_accepted.any() else None,
                "label_interpretation": "Por fonte/confiabilidade; apenas diagnóstico sob rótulos disponíveis, sem calibração científica.",
            })
        abstention_curve_by_source[key] = rows_for_source
    model_dir = app_root / "model"
    model_dir.mkdir(parents=True, exist_ok=True)
    artifact = model_dir / f"signing-activity-experimental-{run_id}.joblib"
    metadata_path = artifact.with_suffix(".json")
    model_card = artifact.with_suffix(".md")
    if artifact.exists() or metadata_path.exists() or model_card.exists():
        raise FileExistsError(artifact)
    joblib.dump(classifier, artifact, compress=3)
    test_table = table.loc[test_mask].copy()
    test_table["prediction"] = test_pred
    summary = {
        "status": EXPERIMENTAL_STATUS,
        "model_version": ACTIVITY_MODEL_VERSION,
        "software_versions": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "pandas": pd.__version__,
            "scikit_learn": __import__("sklearn").__version__,
            "joblib": joblib.__version__,
            "mediapipe": _optional_package_version("mediapipe"),
        },
        "uv_lock_sha256": _sha(app_root / "uv.lock") if (app_root / "uv.lock").is_file() else None,
        "feature_extraction_configuration": {
            "sample_fps": SAMPLE_FPS,
            "frame_size": [FRAME_WIDTH, FRAME_HEIGHT],
            "mediapipe_running_mode": "IMAGE; stateless per frame; no cross-video tracking state",
            "normalization": "sequence-mean shoulder center/width",
            "handedness_caveat": "MediaPipe left/right is subject-relative and flips for horizontally mirrored input; no mirror normalization is applied.",
        },
        "scope": "visible signing-activity candidate detection only",
        "scope_limits": ["does not identify Libras", "does not verify linguistic validity", "does not establish gloss-free translation readiness"],
        "input_feature_width": int(X.shape[1]),
        "feature_names": ["overall_flow_mean", "overall_flow_std", "overall_flow_q90", "overall_flow_max", "pose_flow_mean", "pose_flow_std", "pose_flow_q90", "pose_flow_max", "left_hand_flow_mean", "left_hand_flow_std", "left_hand_flow_q90", "left_hand_flow_max", "right_hand_flow_mean", "right_hand_flow_std", "right_hand_flow_q90", "right_hand_flow_max", "pose_visibility_mean", "left_hand_visibility_mean", "right_hand_visibility_mean"],
        "training_counts_by_partition_and_reliability": table.groupby(["partition", "evidence_reliability"]).size().unstack(fill_value=0).to_dict(),
        "hyperparameter_search": search,
        "selected_C_from_validation": best["C"],
        "held_out_test_metrics_against_declared_labels": _classification_metrics(y[test_mask], test_pred, labels),
        "held_out_test_metrics_by_source_and_reliability": per_source_test_metrics,
        "held_out_test_metrics_by_source_label_and_reliability": per_source_label_test_metrics,
        "weak_label_false_positive_candidates": int(((predictions.evidence_reliability == "WEAK_NEGATIVE_CANDIDATE") & (predictions.predicted_activity_label == "SIGN_ACTIVITY_PRELIMINARY")).sum()),
        "preliminary_positive_false_negative_candidates": int(((predictions.evidence_reliability == "SOURCE_TASK_LABEL_PRELIMINARY_POSITIVE") & (predictions.predicted_activity_label == "HMDB_WEAK_NEGATIVE_CANDIDATE")).sum()),
        "gold_reference_fpr_fnr": "NOT_ESTIMABLE: no independently reviewed specialist reference subset is available",
        "abstention_curve": abstention_curve,
        "abstention_curve_by_source_and_reliability": abstention_curve_by_source,
        "abstention_policy": "Runtime abstains only when pose evidence is not detected; probability-margin curves are exploratory and not deployed as validated cutoffs.",
        "video_count_scope": "Inventory includes 4,886 canonical positive-source rows; 9 V-LIBRASIL paths are missing locally and excluded from extraction without reacquisition. HMDB archive contains 6,766 extracted clips versus the published 6,849 claim; 83 unavailable IDs are not inferred.",
        "source_group_overlap": False,
        "researcher_reviewed_examples": 0,
        "specialist_reference_examples": 0,
        "feature_cache_csv": str(features_csv),
        "feature_cache_csv_sha256": _sha(features_csv),
        "model_artifact_sha256": _sha(artifact),
        "implementation_sha256": _sha(Path(__file__)),
        "pretrained_feature_extractors": {"mediapipe_pose": {"asset": POSE_TASK, "sha256": _sha(model_dir / POSE_TASK), "license": "Apache-2.0", "source": "Google MediaPipe official model bundle"}, "mediapipe_hands": {"asset": HAND_TASK, "sha256": _sha(model_dir / HAND_TASK), "license": "Apache-2.0", "source": "Google MediaPipe official model bundle"}},
        "restricted_transfer_candidate_not_used": {"repository": DGS_REPOSITORY, "commit": DGS_COMMIT, "sha256": DGS_SHA256, "code_license": "MIT", "training_corpus": "Public DGS Corpus", "use_status": "NOT_USED_PENDING_RIGHTS_CLARIFICATION", "reason": "DGS Corpus terms limit use to linguistic research and request contact for other research; this detector research does not assume that permission."},
        "pose_model_sha256": _sha(model_dir / POSE_TASK),
        "hand_model_sha256": _sha(model_dir / HAND_TASK),
        "run_id": run_id,
        "random_seed": 20261206,
        "report_limitation": "All performance values are conditional on preliminary positive source labels and weak HMDB action-label candidates; none are human-validated false-positive/negative rates.",
    }
    feature_manifest_path = features_csv.with_suffix(".manifest.json")
    if feature_manifest_path.is_file():
        feature_manifest = json.loads(feature_manifest_path.read_text(encoding="utf-8"))
        inventory_path = Path(feature_manifest["input_inventory"])
        summary["training_source_inventory"] = {
            "path": str(inventory_path),
            "sha256": _sha(inventory_path) if inventory_path.is_file() else None,
            "feature_manifest_path": str(feature_manifest_path),
            "feature_manifest_sha256": _sha(feature_manifest_path),
        }
    predictions_path = app_root / "data" / "processed" / "signing-activity" / f"heldout-predictions-{run_id}.csv"
    predictions_path.parent.mkdir(parents=True, exist_ok=True)
    if predictions_path.exists():
        raise FileExistsError(predictions_path)
    predictions.to_csv(predictions_path, index=False)
    metadata_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    model_card.write_text(
        "\n".join([
            f"# {artifact.stem}",
            "",
            f"Status: `{summary['status']}`.",
            "",
            "## Intended scope",
            "",
            "Experimental screening for visible signing-activity candidates from pose/hand motion features. It does not identify Libras, validate linguistic content, or decide gloss-free translation readiness.",
            "",
            "## Training and evaluation evidence",
            "",
            "Counts and metrics below are conditional on the declared source labels. MINDS/V-LIBRASIL source task labels are preliminary positives; selected HMDB action labels are weak negative candidates, not verified negatives. No specialist-reviewed reference examples were available.",
            "",
            "```json",
            json.dumps({
                "training_counts_by_partition_and_reliability": summary["training_counts_by_partition_and_reliability"],
                "held_out_test_metrics_against_declared_labels": summary["held_out_test_metrics_against_declared_labels"],
                "held_out_test_metrics_by_source_and_reliability": summary["held_out_test_metrics_by_source_and_reliability"],
                "held_out_test_metrics_by_source_label_and_reliability": summary["held_out_test_metrics_by_source_label_and_reliability"],
                "abstention_curve_by_source_and_reliability": summary["abstention_curve_by_source_and_reliability"],
                "gold_reference_fpr_fnr": summary["gold_reference_fpr_fnr"],
            }, ensure_ascii=False, indent=2),
            "```",
            "",
            "## Limitations and release status",
            "",
            "The data sources remain domain-confounded and label reliability is limited. Landmark handedness may invert for mirrored videos, pose projection emitted a non-square `NORM_RECT` warning in smoke checks, and probability margins are uncalibrated. No readiness thresholds or score are defined. Do not publish the weights until upstream dataset terms and artifact redistribution rights are reviewed.",
            "",
            f"Model weights: `{artifact.name}`. Full provenance and environment metadata: `{metadata_path.name}`. Test predictions: `{predictions_path.name}`.",
            "",
        ]),
        encoding="utf-8",
    )
    return {"model": artifact, "metadata": metadata_path, "model_card": model_card, "predictions": predictions_path, "summary": summary}


def load_activity_model(app_root: Path, artifact_path: Path | None = None) -> tuple[object, dict, Path]:
    if artifact_path is None:
        candidates = sorted((app_root / "model").glob("signing-activity-experimental-*.joblib"), reverse=True)
        if not candidates:
            raise FileNotFoundError("Modelo experimental de atividade não encontrado em app/model/")
        artifact_path = candidates[0]
    metadata_path = artifact_path.with_suffix(".json")
    if not artifact_path.is_file() or not metadata_path.is_file():
        raise FileNotFoundError("Modelo ou metadados estão ausentes")
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    if metadata.get("status") != EXPERIMENTAL_STATUS or metadata.get("model_version") != ACTIVITY_MODEL_VERSION:
        raise ValueError("Contrato do modelo experimental incompatível")
    return joblib.load(artifact_path), metadata, artifact_path


def predict_activity_paths(video_paths: list[Path], app_root: Path, artifact_path: Path | None = None) -> list[dict]:
    classifier, metadata, artifact = load_activity_model(app_root, artifact_path)
    results = []
    with ActivityFeatureExtractor(app_root) as extractor:
        for video_path in video_paths:
            try:
                features, diagnostics = extractor.extract(video_path)
                if diagnostics["status"] != "SUCCESS":
                    results.append({
                        "video": str(video_path), "activity_status": "EVIDÊNCIAS INSUFICIENTES",
                        "reason": diagnostics["reason"], "diagnostics": diagnostics,
                    })
                    continue
                probabilities = classifier.predict_proba(features.reshape(1, -1))[0]
                classes = list(classifier.classes_)
                signing_index = classes.index("SIGN_ACTIVITY_PRELIMINARY")
                probability = float(probabilities[signing_index])
                prediction = classes[int(np.argmax(probabilities))]
                results.append({
                    "video": str(video_path),
                    "activity_status": "ATIVIDADE DE SINALIZAÇÃO CANDIDATA" if prediction == "SIGN_ACTIVITY_PRELIMINARY" else "SEM CANDIDATO DE ATIVIDADE DE SINALIZAÇÃO",
                    "probability_preliminary_sign_activity_uncalibrated": probability,
                    "confidence_margin_uncalibrated": float(np.max(probabilities) - np.partition(probabilities, -2)[-2]),
                    "evidence_reliability": "predição experimental; treino com positivos preliminares e negativos HMDB fracos",
                    "diagnostics": diagnostics,
                })
            except Exception as exc:
                results.append({
                    "video": str(video_path), "activity_status": "EVIDÊNCIAS INSUFICIENTES",
                    "reason": f"FALHA_DE_PROCESSAMENTO:{type(exc).__name__}",
                    "error": str(exc),
                })
    for result in results:
        result["model"] = artifact.name
        result["scientific_status"] = metadata["status"]
        result["scope"] = metadata["scope_limits"]
        result["recommendation"] = "Evidência experimental de atividade apenas; revisar antes de decisões de inclusão/exclusão. Não identifica Libras nem adequação gloss-free."
    return results


def predict_activity_video(video_path: Path, app_root: Path, artifact_path: Path | None = None) -> dict:
    return predict_activity_paths([video_path], app_root, artifact_path)[0]
