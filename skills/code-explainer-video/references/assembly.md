# Assemble recorded scenes

The optional helper needs Python 3.9+, FFmpeg with libx264 and AAC, and ffprobe. It accepts one local animation clip and one local narration clip per scene. Render or record these with tools available in the project. It keeps each visual's aspect ratio, holds the last frame for longer speech, and pads shorter speech with silence. Each scene becomes one chapter.

Create a JSON array in the working project. Paths resolve relative to the JSON file.

```json
[
  {"title": "Find the boundary", "visual": "bounds.mp4", "voice": "bounds.wav"},
  {"title": "Read the loop", "visual": "loop.mp4", "voice": "loop.wav"}
]
```

Resolve the helper from this skill's installed directory and run:

```sh
python3 "$SKILL_DIR/scripts/assemble.py" scenes.json lesson.mp4
```

The output is a new 1280 × 720, 24 fps H.264/AAC file. The helper uses the first video stream of the visual and first audio stream of the narration. For a single scene with several important reveals, time those reveals inside the animation to the actual speech, or split at natural pauses. Holding a final frame aligns scene boundaries only.

Check chapter starts and the presence of both media streams with `ffprobe -v error -show_chapters -show_streams lesson.mp4`. Scrub the actual export as well. Listen when audio perception is available; otherwise report the listening limitation and use transcript/timing checks without claiming an audible review.
