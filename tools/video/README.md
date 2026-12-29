# Video production scripts

How `docs/assets/video/solar-story-*.mp4` was made. Everything is code: no video editor.

| Step | Script | What it does |
|---|---|---|
| 1 | `script.json` | narration, one entry per scene |
| 2 | `tts_chunks.py` | voices every subtitle-sized phrase separately ([Kokoro](https://github.com/thewh1teagle/kokoro-onnx) TTS), so subtitle timings are exact; writes `timing.json` |
| 3 | `robot.py` | **Volt**, the narrator: a transparent picture per frame, the mouth follows the loudness of the voice |
| 4 | `film/film.html`, `film/film.js` | the 15 scenes as a web page; every frame is a pure function of the time |
| 5 | `film/capture.mjs` | films the page: 1920×1080, 30 fps, one file per scene |
| 6 | `music.py`, `assemble.py` | synthesizes the 112 bpm background track, joins the voice, writes SRT and VTT; ffmpeg lowers the music under the voice |

```bash
pip install cairocffi kokoro-onnx soundfile numpy
export VIDEO_BUILD=$PWD/build KOKORO_MODEL=kokoro-v1.0.onnx KOKORO_VOICES=voices-v1.0.bin
python tools/video/tts_chunks.py && python tools/video/robot.py
node tools/video/film/capture.mjs stills          # three frames per scene, to check the layout
node tools/video/film/capture.mjs full            # all scenes, or name single ones
node tools/video/film/capture.mjs poster
```

The battery scene reads the rendered frames from `build/pack/000.png` to `047.png` (output of `tools/render/exploded.py`). The second-by-second plan is in [docs/video/storyboard.md](../../docs/video/storyboard.md).
