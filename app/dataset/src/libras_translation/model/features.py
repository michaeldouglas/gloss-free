from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

FEATURE_VERSION = "gray-hog-motion-letterbox-v1"
WIDTH = 128
HEIGHT = 72
SAMPLE_FRAMES = 8
HOG_BINS = 8
CELL = 8


def sha256_file(path: Path, chunk_size: int = 4 * 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _probe_duration(video: Path, ffprobe: str = "ffprobe") -> float:
    result = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(video)],
        check=True, capture_output=True, text=True, timeout=60,
    )
    duration = float(result.stdout.strip())
    if not np.isfinite(duration) or duration <= 0:
        raise ValueError(f"Duração inválida: {video.name}")
    return duration


def decode_uniform_frames(video: Path, ffmpeg: str = "ffmpeg", ffprobe: str = "ffprobe") -> np.ndarray:
    """Decode uniform grayscale samples, preserving the complete frame by letterboxing."""
    duration = _probe_duration(video, ffprobe)
    rate = SAMPLE_FRAMES / duration
    vf = (
        f"fps={rate:.10f},scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease:flags=area,"
        f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=black,format=gray"
    )
    result = subprocess.run(
        [ffmpeg, "-nostdin", "-v", "error", "-i", str(video), "-an", "-sn", "-dn", "-vf", vf,
         "-frames:v", str(SAMPLE_FRAMES * 3), "-f", "rawvideo", "-pix_fmt", "gray", "pipe:1"],
        check=True, capture_output=True, timeout=max(120, duration * 30),
    )
    frame_bytes = WIDTH * HEIGHT
    count = len(result.stdout) // frame_bytes
    if count < 1 or len(result.stdout) % frame_bytes:
        raise ValueError(f"FFmpeg não produziu frames válidos: {video.name}")
    decoded = np.frombuffer(result.stdout[:count * frame_bytes], dtype=np.uint8).reshape(count, HEIGHT, WIDTH)
    indices = np.rint(np.linspace(0, count - 1, SAMPLE_FRAMES)).astype(int)
    return decoded[indices].copy()


def _hog(frame: np.ndarray) -> np.ndarray:
    image = frame.astype(np.float32) / 255.0
    gy, gx = np.gradient(image)
    magnitude = np.hypot(gx, gy)
    angle = (np.arctan2(gy, gx) % np.pi) * (HOG_BINS / np.pi)
    lower = np.floor(angle).astype(np.int32) % HOG_BINS
    upper = (lower + 1) % HOG_BINS
    upper_weight = angle - np.floor(angle)
    cells = []
    for y in range(0, HEIGHT, CELL):
        for x in range(0, WIDTH, CELL):
            cell_mag = magnitude[y:y + CELL, x:x + CELL].ravel()
            lo = lower[y:y + CELL, x:x + CELL].ravel()
            hi = upper[y:y + CELL, x:x + CELL].ravel()
            weight = upper_weight[y:y + CELL, x:x + CELL].ravel()
            hist = np.bincount(lo, weights=cell_mag * (1 - weight), minlength=HOG_BINS)
            hist += np.bincount(hi, weights=cell_mag * weight, minlength=HOG_BINS)
            hist /= max(float(np.linalg.norm(hist)), 1e-8)
            cells.extend(hist)
    return np.asarray(cells, dtype=np.float32)


def features_from_frames(frames: np.ndarray) -> np.ndarray:
    frames = np.asarray(frames)
    if frames.shape != (SAMPLE_FRAMES, HEIGHT, WIDTH) or frames.dtype != np.uint8:
        raise ValueError(f"Esperado array uint8 ({SAMPLE_FRAMES}, {HEIGHT}, {WIDTH})")
    spatial = np.mean(np.stack([_hog(frame) for frame in frames]), axis=0)
    motion = []
    for left, right in zip(frames[:-1], frames[1:]):
        difference = np.abs(right.astype(np.float32) - left.astype(np.float32)) / 255.0
        motion.extend(float(np.mean(difference[y:y + CELL, x:x + CELL]))
                      for y in range(0, HEIGHT, CELL) for x in range(0, WIDTH, CELL))
    return np.concatenate((spatial, np.asarray(motion, dtype=np.float32)))


def extract_video_features(video: Path, ffmpeg: str = "ffmpeg", ffprobe: str = "ffprobe") -> np.ndarray:
    return features_from_frames(decode_uniform_frames(video, ffmpeg, ffprobe))


def letterbox_image(image: Image.Image) -> np.ndarray:
    """Shared inference/test helper: grayscale full-frame aspect-preserving letterbox."""
    image = image.convert("L")
    image.thumbnail((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    canvas = Image.new("L", (WIDTH, HEIGHT), 0)
    canvas.paste(image, ((WIDTH - image.width) // 2, (HEIGHT - image.height) // 2))
    return np.asarray(canvas, dtype=np.uint8)
