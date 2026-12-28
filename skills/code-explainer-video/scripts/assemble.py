#!/usr/bin/env python3
"""Join paired animation and speech clips into one chaptered whiteboard lesson."""
import argparse
import json
import math
import os
from fractions import Fraction
from pathlib import Path
import subprocess
import tempfile

FPS = 24
SAMPLE_RATE = 48000


def duration(path, stream):
    if not path.is_file():
        raise ValueError(f"Missing clip: {path}")
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", stream, "-show_entries",
         "stream=duration_ts,time_base,duration:format=duration", "-of", "json", str(path)],
        check=True, stdout=subprocess.PIPE, text=True,
    )
    info = json.loads(result.stdout)
    if not info["streams"]:
        raise ValueError(f"No {stream} stream in {path}")
    media = info["streams"][0]
    ticks = media.get("duration_ts")
    if isinstance(ticks, int) and ticks > 0 and media.get("time_base"):
        return ticks * Fraction(media["time_base"])
    for item in (media, info.get("format", {})):
        value = item.get("duration")
        if value and value != "N/A" and Fraction(value) > 0:
            return Fraction(value)
    raise ValueError(f"Cannot measure {path}")


def chapter_title(title):
    # FFmetadata treats these characters specially, including inside values.
    return "".join("\\" + ch if ch in "\\=;#" else ch for ch in title)


def assemble(manifest, output):
    scenes = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(scenes, list) or not scenes:
        raise ValueError("Provide a nonempty JSON array of scenes.")
    if output.exists():
        raise FileExistsError(f"Choose a new output filename: {output}")

    inputs, filters, streams = [], [], []
    metadata = [";FFMETADATA1"]
    cursor = 0
    for i, scene in enumerate(scenes):
        keys = ("title", "visual", "voice")
        if not isinstance(scene, dict) or not all(
            isinstance(scene.get(key), str) and scene[key].strip() for key in keys
        ):
            raise ValueError(f"Scene {i + 1} requires a title, visual, and voice.")
        title = " ".join(scene["title"].splitlines())
        visual = (manifest.parent / scene["visual"]).resolve()
        voice = (manifest.parent / scene["voice"]).resolve()
        frames = math.ceil(FPS * max(duration(visual, "v:0"), duration(voice, "a:0")))
        inputs.extend(["-i", str(visual), "-i", str(voice)])
        filters.append(
            f"[{2*i}:v:0]setpts=PTS-STARTPTS,fps={FPS}:round=up,"
            "scale=w='max(2,trunc(min(1280,720*dar)/2)*2)':"
            "h='max(2,trunc(min(720,1280/dar)/2)*2)',"
            "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p,"
            f"tpad=stop_mode=clone:stop=-1,trim=end_frame={frames},setpts=N/({FPS}*TB)[v{i}]"
        )
        samples = frames * (SAMPLE_RATE // FPS)
        filters.append(
            f"[{2*i+1}:a:0]aresample={SAMPLE_RATE},"
            "aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"apad,atrim=end_sample={samples},asetpts=N/SR/TB[a{i}]"
        )
        streams.append(f"[v{i}][a{i}]")
        metadata.extend(["[CHAPTER]", f"TIMEBASE=1/{FPS}", f"START={cursor}",
                         f"END={cursor + frames}", f"title={chapter_title(title)}"])
        cursor += frames
    filters.append("".join(streams) + f"concat=n={len(scenes)}:v=1:a=1[video][speech]")

    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        chapters = Path(tmp) / "chapters.ffmeta"
        chapters.write_text("\n".join(metadata) + "\n", encoding="utf-8")
        movie = Path(tmp) / "lesson.mp4"
        chapter_input = str(2 * len(scenes))
        subprocess.run([
            "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", *inputs,
            "-f", "ffmetadata", "-i", str(chapters), "-filter_complex_threads", "2",
            "-filter_complex", ";".join(filters), "-map", "[video]", "-map", "[speech]",
            "-map_metadata", chapter_input, "-map_chapters", chapter_input,
            "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(movie),
        ], check=True)
        # Reserve the output exclusively before replacing it with the completed file.
        with output.open("xb"):
            pass
        try:
            os.replace(movie, output)
        except OSError:
            output.unlink()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        assemble(args.manifest.resolve(), args.output.resolve())
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
