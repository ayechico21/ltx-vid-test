import os
import subprocess
from pathlib import Path

# ---------- Paths ----------
ROOT = Path(__file__).resolve().parents[1]
SCENES_DIR = ROOT / "renders" / "scenes"
STORY_DIR = ROOT / "renders" / "story"
STORY_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_VIDEO = STORY_DIR / "story.mp4"
CONCAT_FILE = SCENES_DIR / "concat.txt"

# ---------- Collect scenes ----------
scenes = sorted(
    f for f in os.listdir(SCENES_DIR)
    if f.startswith("scene_") and f.endswith(".mp4")
)

if not scenes:
    raise RuntimeError("❌ No scenes found to stitch.")

# ---------- Write concat file (absolute paths) ----------
with open(CONCAT_FILE, "w", encoding="utf-8") as f:
    for scene in scenes:
        scene_path = (SCENES_DIR / scene).resolve()
        f.write(f"file '{scene_path}'\n")

print("🔹 Scenes to stitch:")
for s in scenes:
    print("   ", s)

# ---------- Run ffmpeg ----------
cmd = [
    "ffmpeg",
    "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", str(CONCAT_FILE),
    "-c", "copy",
    str(OUTPUT_VIDEO)
]

print("\n🎞️ Stitching final story...")
subprocess.run(cmd, check=True)

print(f"\n✅ Story created: {OUTPUT_VIDEO}")
