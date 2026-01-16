# LTX Video Story Pipeline

An end-to-end, scene-based AI video generation pipeline built on **LTX-Video**.  
This project generates short video scenes from text prompts and stitches them into a complete story video.

👉 From this point onward, **the entire pipeline is intended to run on Windows (GPU)**.  
There are no macOS-specific paths, scripts, or assumptions.

---

## Project Goals

- Generate short AI video scenes (2–10 seconds each)
- Stitch scenes into a 1–3 minute story video
- Fully local execution (no cloud dependency)
- Deterministic results using per-scene seeds
- Simple, debuggable, end-to-end workflow

---

## Project Structure

    ltx_video_lab/
    ├── LTX-Video/                # LTX-Video source & inference engine
    │
    ├── prompts/                  # Text prompts per scene
    │   ├── global_style.txt
    │   ├── scene_01.txt
    │   ├── scene_02.txt
    │   └── ...
    │
    ├── scenes_config/            # Scene configuration JSONs
    │   ├── scene_01.json
    │   ├── scene_02.json
    │   └── ...
    │
    ├── renders/
    │   ├── scenes/               # Generated scene videos (scene_XX.mp4)
    │   └── story/                # Final stitched output
    │
    ├── scripts/
    │   ├── generate_scenes.py    # Runs LTX inference per scene
    │   └── stitch_scenes.py      # Stitches scenes using ffmpeg
    │
    ├── main.py                   # End-to-end entrypoint
    └── README.md

---

## Pipeline Overview

1. Each scene is defined by:
   - A prompt file in `prompts/scene_XX.txt`
   - A config file in `scenes_config/scene_XX.json`
   - A fixed random seed for reproducibility

2. Scene generation:
   - `generate_scenes.py` loads scene configs and prompts
   - Runs LTX-Video inference per scene
   - Outputs individual videos to `renders/scenes/`

3. Story assembly:
   - `stitch_scenes.py` collects all scene videos
   - Orders them numerically
   - Uses ffmpeg concat to produce a final video in `renders/story/`

---

## Scene Config Format

Each scene config controls timing and determinism.

Example (`scenes_config/scene_01.json`):

    {
      "scene_id": "scene_01",
      "duration_sec": 5,
      "fps": 10,
      "frames": 50,
      "seed": 12345,
      "prompt_file": "scene_01.txt",
      "output": "scene_01.mp4"
    }

---

## Requirements (Windows)

- Windows 10 / 11
- NVIDIA GPU (RTX 30xx / 40xx recommended)
- NVIDIA drivers (latest)
- CUDA-compatible PyTorch
- Python 3.10
- ffmpeg available in PATH

---

## Setup

1. Create and activate virtual environment

    python -m venv .venv
    .venv\Scripts\activate

2. Install dependencies

    pip install -e LTX-Video

3. Verify ffmpeg

    ffmpeg -version

---

## Running the Full Pipeline

Single command (recommended):

    python main.py

This will:
- Generate all scene videos
- Stitch them into a single story video
- Output final result to `renders/story/`

---

## Outputs

- Individual scenes:
  
      renders/scenes/scene_01.mp4
      renders/scenes/scene_02.mp4
      ...

- Final story video:

      renders/story/story.mp4

---

## Notes

- Number of scenes is dynamic (2, 5, 10, or more)
- Scene order is inferred from filename numbering
- All paths are OS-agnostic (work on Windows)
- This structure supports future upgrades:
  - AnimateDiff
  - Audio / TTS
  - Upscaling
  - Shot interpolation

---

## Status

✔ Pipeline validated  
✔ Scene generation works  
✔ Stitching works  
✔ Windows-first workflow established
