# Video production scripts

How `docs/assets/video/solar-story-*.mp4` was made. Everything is code: no video editor.

| Step | Script | What it does |
|---|---|---|
| 1 | `script.json` | narration, one entry per scene |
| 2 | `tts_chunks.py` | voices every subtitle-sized phrase separately ([Kokoro](https://github.com/thewh1teagle/kokoro-onnx) TTS), so subtitle timings are exact; writes `timing.json` |
| 3 | `robot.py` | **Volt**, the robot narrator, drawn with cairo; mouth driven by the voice loudness |
| 4 | `render.py` | renders the 15 scenes frame by frame (1920×1080, 30 fps) and pipes them to ffmpeg |
| 5 | `assemble.py` | joins the voice per scene, writes SRT/VTT |
| 6 | `music.py` | synthesizes the upbeat 112 bpm background track (royalty-free, no samples); ffmpeg `sidechaincompress` ducks it under the voice |

```bash
pip install cairocffi kokoro-onnx soundfile numpy pillow
export KOKORO_MODEL=kokoro-v1.0.onnx KOKORO_VOICES=voices-v1.0.bin
python tts_chunks.py && python render.py full && python assemble.py
python render.py full title outro   # re-render single scenes
python render.py poster             # video poster (stills/poster.png)
# then concatenate build/scenes/*.mp4 in scene order and mux with build/narration_mix.wav
```

The second-by-second plan is in [docs/video/storyboard.md](../../docs/video/storyboard.md).
