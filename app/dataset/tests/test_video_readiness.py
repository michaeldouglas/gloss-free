from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from libras_translation.config import Settings
from libras_translation.video_readiness import inspect_video


class VideoReadinessTests(unittest.TestCase):
    def _probe_result(self):
        return {
            "status": "ok",
            "exit_code": 0,
            "video_stream_count": 1,
            "multiple_video_streams": False,
            "actual_width": 320,
            "actual_height": 240,
            "actual_fps": 25.0,
            "actual_fps_source": "avg_frame_rate",
            "avg_frame_rate": "25/1",
            "r_frame_rate": "25/1",
            "actual_frame_count": 100,
            "actual_frame_count_source": "nb_frames",
            "actual_duration_seconds": 4.0,
            "actual_duration_source": "format.duration",
            "codec": "h264",
            "codec_long_name": "H.264 / AVC / MPEG-4 AVC / MPEG-4 part 10",
            "time_base": "1/12800",
            "format_name": "mov,mp4,m4a,3gp,3g2,mj2",
            "field_status": {
                "width": "available",
                "height": "available",
                "fps": "available",
                "frame_count": "available",
                "duration": "available",
                "codec": "available",
            },
            "raw": {
                "width": "320", "height": "240", "avg_frame_rate": "25/1", "r_frame_rate": "25/1",
                "nb_frames": "100", "nb_read_frames": None, "duration": "4.000000",
                "codec_name": "h264", "format_name": "mov,mp4,m4a,3gp,3g2,mj2",
            },
            "error": None,
            "command": ["ffprobe", "--private-path"],
        }

    def test_inspection_records_normalized_fields_and_leaves_input_unchanged(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "entrada.mp4"
            video.write_bytes(b"fixture bytes, not a real video")
            before = hashlib.sha256(video.read_bytes()).hexdigest()
            output_root = root / "derived"
            calls = []

            def fake_probe(path, **kwargs):
                calls.append((path, kwargs))
                return self._probe_result()

            result = inspect_video(video, output_root, probe=fake_probe, assessment_id="run-test-001")

            self.assertEqual(result["source"]["sha256"], before)
            self.assertEqual(result["technical_fields"]["actual_width"]["value"], 320)
            self.assertEqual(result["technical_fields"]["actual_fps"]["raw_value"], "25/1")
            self.assertEqual(result["inspection"]["probe"]["video_stream_count"], 1)
            self.assertFalse(result["inspection"]["probe"]["multiple_video_streams"])
            self.assertEqual(result["inspection"]["status"], "SUCCESS")
            self.assertEqual(len(calls), 1)
            self.assertEqual(calls[0][0], video.resolve())
            self.assertEqual(hashlib.sha256(video.read_bytes()).hexdigest(), before)

            output = output_root / "run-test-001" / "video_readiness.json"
            self.assertTrue(output.is_file())
            saved = json.loads(output.read_text(encoding="utf-8"))
            self.assertEqual(saved["assessment_id"], "run-test-001")
            self.assertEqual(saved["technical_fields"], result["technical_fields"])
            self.assertFalse(output.parent.parent == video.parent)

    def test_language_and_task_dimensions_stay_unassessed_without_reference(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "clip.mp4"
            video.write_bytes(b"fixture")
            result = inspect_video(video, root / "derived", probe=lambda *_args, **_kwargs: self._probe_result())

        statuses = result["dimension_status"]
        for key in (
            "perceptual_quality",
            "sign_activity",
            "language_identity",
            "domain_status",
            "gloss_free_task_suitability",
            "model_compatibility",
        ):
            self.assertIn(statuses[key]["state"], {"NOT EVALUATED", "INSUFFICIENT EVIDENCE"})
        serialized = json.dumps(result, ensure_ascii=False)
        self.assertNotIn('"score"', serialized)
        self.assertNotIn('"decision": "GO"', serialized)
        self.assertNotIn('"language_identity": "LIBRAS"', serialized)

    def test_visual_candidates_are_additive_and_leave_language_and_regions_unassessed(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "clip.mp4"
            video.write_bytes(b"fixture")
            before_hash = hashlib.sha256(video.read_bytes()).hexdigest()
            visual = {
                "status": "COMPLETE",
                "scientific_validation": "NOT_VALIDATED_FOR_LIBRAS_READINESS",
                "frames": [{"frame_index": 0, "timestamp_seconds": 0.0, "blur_candidate": {"value": 1.2, "status": "OBSERVED_CANDIDATE"}, "luma": {"yavg": 100.0, "status": "OBSERVED_CANDIDATE"}}],
                "sampling": {"fps": 1.0},
            }
            result = inspect_video(
                video,
                root / "derived",
                probe=lambda *_args, **_kwargs: self._probe_result(),
                visual_candidates=True,
                visual_inspector=lambda *_args, **_kwargs: visual,
            )
            after_hash = hashlib.sha256(video.read_bytes()).hexdigest()

        self.assertEqual(result["schema_version"], "1.1")
        self.assertEqual(result["visual_observations"], visual)
        self.assertEqual(result["source"]["sha256"], before_hash)
        self.assertEqual(after_hash, before_hash)
        for key in ("perceptual_quality", "framing", "regional_visibility", "occlusion", "visual_continuity", "sign_activity", "language_identity", "gloss_free_task_suitability"):
            self.assertIn(result["dimension_status"][key]["state"], {"NOT EVALUATED", "INSUFFICIENT EVIDENCE"})
        self.assertNotIn("\"score\":", json.dumps(result))
        self.assertNotIn('"decision": "GO"', json.dumps(result))

    def test_visual_probe_is_opt_in(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "clip.mp4"
            video.write_bytes(b"fixture")
            def unexpected_visual(*_args, **_kwargs):
                raise AssertionError("visual inspector must stay opt-in")
            result = inspect_video(video, root / "derived", probe=lambda *_args, **_kwargs: self._probe_result(), visual_inspector=unexpected_visual)
        self.assertIsNone(result["visual_observations"])

    def test_probe_error_is_reported_as_error_without_success_status(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "broken.mp4"
            video.write_bytes(b"fixture")
            probe = lambda *_args, **_kwargs: {
                "status": "error",
                "exit_code": 1,
                "video_stream_count": 0,
                "field_status": {"width": "error", "height": "error", "fps": "error", "frame_count": "error", "duration": "error", "codec": "error"},
                "raw": {},
                "error": {"message": "private path must not be persisted", "stderr": "secret"},
                "command": ["ffprobe", str(video)],
            }
            result = inspect_video(video, root / "derived", probe=probe)
            saved = json.loads(next((root / "derived").glob("*/video_readiness.json")).read_text(encoding="utf-8"))

        self.assertEqual(result["inspection"]["status"], "ERROR")
        self.assertEqual(saved["inspection"]["status"], "ERROR")
        serialized = json.dumps(saved, ensure_ascii=False)
        self.assertEqual(saved["source"]["path"], str(video.resolve()))
        self.assertEqual(saved["inspection"]["probe"]["error"]["code"], "PROBE_FAILED")
        self.assertNotIn("secret", serialized)
        self.assertNotIn("private path", serialized)
        self.assertNotIn('"command"', serialized)

    def test_multiple_video_streams_are_reported_without_interpreting_content(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "multi.mp4"
            video.write_bytes(b"fixture")
            probe = self._probe_result()
            probe["video_stream_count"] = 2
            probe["multiple_video_streams"] = True
            result = inspect_video(video, root / "derived", probe=lambda *_args, **_kwargs: probe)
        self.assertEqual(result["inspection"]["probe"]["video_stream_count"], 2)
        self.assertTrue(result["inspection"]["probe"]["multiple_video_streams"])
        self.assertEqual(result["dimension_status"]["language_identity"]["state"], "INSUFFICIENT EVIDENCE")

    def test_missing_input_does_not_create_report(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            with self.assertRaises(FileNotFoundError):
                inspect_video(root / "missing.mp4", root / "derived")
            self.assertFalse((root / "derived").exists())

    def test_existing_assessment_is_not_overwritten(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "clip.mp4"
            video.write_bytes(b"fixture")
            output = root / "derived" / "same-id" / "video_readiness.json"
            output.parent.mkdir(parents=True)
            output.write_text("preserve", encoding="utf-8")

            with self.assertRaises(FileExistsError):
                inspect_video(video, root / "derived", probe=lambda *_args, **_kwargs: self._probe_result(), assessment_id="same-id")

            self.assertEqual(output.read_text(encoding="utf-8"), "preserve")

    def test_output_under_raw_is_rejected_before_creating_anything(self):
        with TemporaryDirectory() as temporary_directory:
            video = Path(temporary_directory) / "clip.mp4"
            video.write_bytes(b"fixture")
            output = Settings().raw_data_dir / "_readiness-test-must-not-exist"
            with self.assertRaises(ValueError):
                inspect_video(video, output, probe=lambda *_args, **_kwargs: self._probe_result())
            self.assertFalse(output.exists())

    def test_input_change_during_probe_prevents_report_creation(self):
        with TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            video = root / "clip.mp4"
            video.write_bytes(b"original")

            def mutating_probe(_path, **_kwargs):
                video.write_bytes(b"changed")
                return self._probe_result()

            with self.assertRaisesRegex(RuntimeError, "mudou durante a inspeção"):
                inspect_video(video, root / "derived", probe=mutating_probe)
            self.assertFalse((root / "derived").exists())


if __name__ == "__main__":
    unittest.main()
