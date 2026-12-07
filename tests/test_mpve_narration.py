import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.mpve_narration import build_narration_plan, caption_words_from_plan, mix_narration
from scripts.video_explainer import build_storyboard


class MPVENarrationTests(unittest.TestCase):
    def test_narration_plan_matches_arbitrary_storyboard_duration(self):
        storyboard = build_storyboard(
            topic="Hydrostatic Pressure",
            objective="Explain pressure variation with depth.",
            narration="Start with a slab. Derive the pressure difference. Apply the result.",
            mastery_check="Predict the result at double depth.",
            duration=120,
            derived=True,
        )
        turns = build_narration_plan(storyboard)
        self.assertEqual(len(turns), len(storyboard.scenes))
        self.assertEqual(turns[0].start_seconds, 0)
        self.assertEqual(turns[-1].end_seconds, 120)
        self.assertTrue(all(turn.end_seconds > turn.start_seconds for turn in turns))

    def test_mix_narration_builds_duration_aware_ffmpeg_command(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "narrated.mp4"
            completed = type("Completed", (), {})()
            with patch("scripts.mpve_narration.shutil.which", return_value="/usr/bin/ffmpeg"), patch("scripts.mpve_narration._probe_duration", return_value=100.0), patch("scripts.mpve_narration.subprocess.run", return_value=completed) as run:
                video = Path(directory) / "video.mp4"
                audio = Path(directory) / "narration.mp3"
                video.write_bytes(b"video")
                audio.write_bytes(b"audio")
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(b"output")
                result = mix_narration(video, audio, output, duration_seconds=120)
                self.assertEqual(result, output.resolve())
                command = run.call_args.args[0]
                filter_graph = command[command.index("-filter_complex") + 1]
                self.assertIn("apad=pad_dur=0.75", filter_graph)
                self.assertNotIn("atrim", filter_graph)
                self.assertIn("120.000", command)

    def test_mix_narration_extends_video_for_longer_audio_and_keeps_end_hold(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "narrated.mp4"
            video = Path(directory) / "video.mp4"
            audio = Path(directory) / "narration.mp3"
            video.write_bytes(b"video")
            audio.write_bytes(b"audio")
            output.write_bytes(b"output")
            with patch("scripts.mpve_narration.shutil.which", return_value="/usr/bin/ffmpeg"), patch("scripts.mpve_narration._probe_duration", side_effect=[30.0, 34.0]), patch("scripts.mpve_narration.subprocess.run") as run:
                mix_narration(video, audio, output)
                command = run.call_args.args[0]
                filter_graph = command[command.index("-filter_complex") + 1]
                self.assertIn("tpad=stop_mode=clone", filter_graph)
                self.assertIn("stop_duration=4.75", filter_graph)
                self.assertNotIn("atrim", filter_graph)

    def test_caption_words_cover_the_full_storyboard(self):
        storyboard = build_storyboard(
            topic="Hydrostatic Pressure", objective="Explain pressure variation with depth.",
            narration="Start with a slab. Derive pressure. Apply the result.",
            mastery_check="Predict pressure at double depth.", duration=60, derived=True,
        )
        words = caption_words_from_plan(storyboard)
        self.assertTrue(words)
        self.assertEqual(words[0]["start_ms"], 0)
        self.assertEqual(words[-1]["end_ms"], 60000)


if __name__ == "__main__":
    unittest.main()
