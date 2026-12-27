from __future__ import annotations

import subprocess
import unittest
from pathlib import Path
from types import SimpleNamespace

from libras_translation.video_visual_quality import (
    inspect_visual_video,
    parse_visual_metadata,
)


SAMPLE_METADATA = """frame:0 pts:0 pts_time:0.000000
lavfi.blur=1.250000
lavfi.signalstats.YMIN=16
lavfi.signalstats.YLOW=24
lavfi.signalstats.YAVG=118.5
lavfi.signalstats.YHIGH=211
lavfi.signalstats.YMAX=235
frame:1 pts:1000000 pts_time:1.000000
lavfi.blur=2.750000
lavfi.signalstats.YMIN=12
lavfi.signalstats.YLOW=20
lavfi.signalstats.YAVG=125
lavfi.signalstats.YHIGH=220
lavfi.signalstats.YMAX=245
"""


class ParseVisualMetadataTests(unittest.TestCase):
    def test_parses_frame_timestamps_blur_and_luma_without_aggregation(self):
        frames = parse_visual_metadata(SAMPLE_METADATA)

        self.assertEqual(len(frames), 2)
        self.assertEqual(frames[0]["frame_index"], 0)
        self.assertEqual(frames[0]["timestamp_seconds"], 0.0)
        self.assertEqual(frames[0]["blur_candidate"]["value"], 1.25)
        self.assertEqual(frames[0]["blur_candidate"]["status"], "OBSERVED_CANDIDATE")
        self.assertEqual(frames[0]["luma"]["ymin"], 16.0)
        self.assertEqual(frames[0]["luma"]["ylow"], 24.0)
        self.assertEqual(frames[0]["luma"]["yavg"], 118.5)
        self.assertEqual(frames[0]["luma"]["yhigh"], 211.0)
        self.assertEqual(frames[0]["luma"]["ymax"], 235.0)
        self.assertEqual(frames[1]["timestamp_seconds"], 1.0)
        self.assertEqual(frames[1]["blur_candidate"]["value"], 2.75)

    def test_missing_fields_remain_null_with_field_status(self):
        frames = parse_visual_metadata(
            "frame:3 pts:NOPTS pts_time:N/A\n"
            "lavfi.signalstats.YAVG=80\n"
        )

        self.assertEqual(len(frames), 1)
        self.assertIsNone(frames[0]["timestamp_seconds"])
        self.assertEqual(frames[0]["timestamp_status"], "INSUFFICIENT_EVIDENCE")
        self.assertIsNone(frames[0]["blur_candidate"]["value"])
        self.assertEqual(frames[0]["blur_candidate"]["status"], "UNAVAILABLE")
        self.assertEqual(frames[0]["luma"]["yavg"], 80.0)
        self.assertIsNone(frames[0]["luma"]["ymin"])

    def test_malformed_values_do_not_become_numeric_measurements(self):
        frames = parse_visual_metadata(
            "frame:0 pts:0 pts_time:NaN\n"
            "lavfi.blur=Infinity\n"
            "lavfi.signalstats.YAVG=not-a-number\n"
        )

        self.assertIsNone(frames[0]["timestamp_seconds"])
        self.assertIsNone(frames[0]["blur_candidate"]["value"])
        self.assertIsNone(frames[0]["luma"]["yavg"])

    def test_malformed_lines_are_ignored_and_repeated_timestamps_are_preserved(self):
        frames = parse_visual_metadata(
            "unrelated malformed line\n"
            "frame:4 pts:0 pts_time:2.000000\n"
            "lavfi.blur=1.0\n"
            "frame:5 pts:1 pts_time:2.000000\n"
            "lavfi.blur=2.0\n"
        )
        self.assertEqual([frame["timestamp_seconds"] for frame in frames], [2.0, 2.0])
        self.assertEqual([frame["frame_index"] for frame in frames], [4, 5])
        self.assertEqual([frame["blur_candidate"]["value"] for frame in frames], [1.0, 2.0])


class InspectVisualVideoTests(unittest.TestCase):
    def _runner(self, *, metadata=SAMPLE_METADATA, filter_exit=0, stderr=""):
        calls = []

        def runner(command, **kwargs):
            calls.append((command, kwargs))
            if "-version" in command:
                return SimpleNamespace(
                    returncode=0,
                    stdout="ffmpeg version test-build\n",
                    stderr="",
                )
            return SimpleNamespace(
                returncode=filter_exit,
                stdout=metadata,
                stderr=stderr,
            )

        return runner, calls

    def test_records_tool_version_sampling_and_filter_provenance(self):
        runner, calls = self._runner()
        result = inspect_visual_video(
            Path("temporary-video.mp4"),
            runner=runner,
            sample_fps=1.0,
        )

        self.assertEqual(result["status"], "COMPLETE")
        self.assertEqual(result["scientific_validation"], "NOT_VALIDATED_FOR_LIBRAS_READINESS")
        self.assertEqual(result["tool"]["version"], "ffmpeg version test-build")
        self.assertEqual(result["sampling"]["fps"], 1.0)
        self.assertEqual(len(result["frames"]), 2)
        self.assertIn("version", result["tool"])
        self.assertIn("filter_chain", result["method"])
        self.assertNotIn("score", result)
        self.assertNotIn("decision", result)
        self.assertIn("blurdetect", result["method"]["filter_chain"])
        self.assertIn("signalstats", result["method"]["filter_chain"])
        self.assertEqual(len(calls), 2)
        self.assertFalse(calls[1][1]["shell"])
        self.assertIn("fps=fps=1", calls[1][0][calls[1][0].index("-vf") + 1])

    def test_missing_filter_or_nonzero_exit_returns_error_without_stderr(self):
        runner, _calls = self._runner(filter_exit=1, stderr="SECRET_TOKEN=do-not-persist")
        result = inspect_visual_video(Path("temporary-video.mp4"), runner=runner)

        self.assertEqual(result["status"], "ERROR")
        self.assertEqual(result["frames"], [])
        self.assertIsNotNone(result["error"])
        self.assertNotIn("SECRET_TOKEN", str(result))

    def test_empty_or_malformed_metadata_is_insufficient_evidence(self):
        runner, _calls = self._runner(metadata="no frame metadata here")
        result = inspect_visual_video(Path("temporary-video.mp4"), runner=runner)

        self.assertEqual(result["status"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(result["frames"], [])

    def test_missing_executable_and_timeout_return_sanitized_errors(self):
        def missing_runner(*_args, **_kwargs):
            raise FileNotFoundError("private path")
        missing = inspect_visual_video(Path("temporary.mp4"), runner=missing_runner)
        self.assertEqual(missing["error"]["code"], "FFMPEG_UNAVAILABLE")
        self.assertNotIn("private path", str(missing))

        calls = 0
        def timeout_runner(command, **_kwargs):
            nonlocal calls
            calls += 1
            if "-version" in command:
                return SimpleNamespace(returncode=0, stdout="ffmpeg version test-build\n", stderr="")
            raise subprocess.TimeoutExpired(command, 60, stderr="secret")
        timed_out = inspect_visual_video(Path("temporary.mp4"), runner=timeout_runner)
        self.assertEqual(timed_out["error"]["code"], "FFMPEG_TIMEOUT")
        self.assertNotIn("secret", str(timed_out))
        self.assertEqual(calls, 2)

    def test_invalid_sample_rate_is_rejected(self):
        runner, calls = self._runner()

        with self.assertRaises(ValueError):
            inspect_visual_video(Path("temporary-video.mp4"), runner=runner, sample_fps=0)

        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
