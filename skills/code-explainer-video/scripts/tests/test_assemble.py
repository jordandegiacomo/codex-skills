import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


HELPER = Path(__file__).resolve().parents[1] / "assemble.py"


def ffmpeg(*args):
    return subprocess.check_output(["ffmpeg", "-v", "error", "-nostdin", *args])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "requires FFmpeg and ffprobe")
class AssemblyTest(unittest.TestCase):
    def test_chapters_follow_the_longer_track_and_preserve_scene_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            scenes = []
            for title, color, visual_length, voice_length in [
                ("First #1", "red", 0.25, 0.5), ("Next = blue", "blue", 0.75, 0.25),
            ]:
                visual = root / (color + ".mp4")
                voice = root / (color + ".wav")
                ffmpeg("-f", "lavfi", "-i", f"color={color}:s=96x64:r=24:d={visual_length}",
                       "-c:v", "libx264", str(visual))
                ffmpeg("-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono",
                       "-t", str(voice_length), str(voice))
                scenes.append({"title": title, "visual": visual.name, "voice": voice.name})
            manifest = root / "scenes.json"
            manifest.write_text(json.dumps(scenes), encoding="utf-8")
            output = root / "lesson.mp4"
            subprocess.run([sys.executable, str(HELPER), str(manifest), str(output)], check=True)
            info = json.loads(subprocess.check_output([
                "ffprobe", "-v", "error", "-show_streams", "-show_chapters", "-of", "json", str(output),
            ]))
            streams = {s["codec_type"]: s for s in info["streams"]}
            self.assertEqual(streams["video"]["nb_frames"], "30")
            self.assertAlmostEqual(float(streams["audio"]["duration"]), 1.25, delta=0.025)
            self.assertEqual([c["tags"]["title"] for c in info["chapters"]],
                             ["First #1", "Next = blue"])
            self.assertEqual(float(info["chapters"][1]["start_time"]), 0.5)
            for time, expected_channel in [("0.4", 0), ("0.9", 2)]:
                rgb = ffmpeg("-ss", time, "-i", str(output), "-frames:v", "1",
                             "-vf", "crop=2:2,scale=1:1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-")
                self.assertGreater(rgb[expected_channel], 200)

    def test_uses_display_aspect_ratio_and_exact_frame_ticks(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            ffmpeg("-f", "lavfi", "-i", "color=white:s=720x480:r=24",
                   "-vf", "setsar=32/27", "-frames:v", "4", "-c:v", "libx264", str(root / "board.mp4"))
            ffmpeg("-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.08", str(root / "voice.wav"))
            manifest = root / "scenes.json"
            manifest.write_text(json.dumps([{"title": "Edges", "visual": "board.mp4", "voice": "voice.wav"}]))
            output = root / "lesson.mp4"
            subprocess.run([sys.executable, str(HELPER), str(manifest), str(output)], check=True)
            frames = subprocess.check_output([
                "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames",
                "-of", "default=nw=1:nk=1", str(output),
            ])
            self.assertEqual(int(frames), 4)
            rgb = ffmpeg("-i", str(output), "-frames:v", "1", "-vf", "crop=2:2:0:0,scale=1:1",
                         "-f", "rawvideo", "-pix_fmt", "rgb24", "-")
            self.assertGreater(min(rgb), 245)


if __name__ == "__main__":
    unittest.main()
