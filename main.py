import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent

print("\n🚀 STEP 1: Generating scenes...")
subprocess.run(
    ["python", "scripts/generate_scenes.py"],
    cwd=ROOT,
    check=True
)

print("\n🎬 STEP 2: Stitching scenes...")
subprocess.run(
    ["python", "scripts/stitch_scenes.py"],
    cwd=ROOT,
    check=True
)

print("\n🏁 Pipeline complete. Final video ready.")
