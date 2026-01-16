import json
import subprocess
from pathlib import Path

# ---------- Paths ----------
ROOT = Path(__file__).resolve().parents[1]
LTX_DIR = ROOT / "LTX-Video"
SCENES_CONFIG_DIR = ROOT / "scenes_config"
PROMPTS_DIR = ROOT / "prompts"
RENDERS_DIR = ROOT / "renders" / "scenes"

RENDERS_DIR.mkdir(parents=True, exist_ok=True)

# ---------- Helpers ----------
def load_prompt(prompt_file: str) -> str:
    global_style = (PROMPTS_DIR / "global_style.txt").read_text().strip()
    scene_prompt = (PROMPTS_DIR / prompt_file).read_text().strip()
    return f"{global_style}\n\n{scene_prompt}"

# ---------- Main ----------
scene_files = sorted(SCENES_CONFIG_DIR.glob("scene_*.json"))

if not scene_files:
    raise RuntimeError("❌ No scene config files found")

for scene_file in scene_files:
    with open(scene_file) as f:
        scene = json.load(f)

    scene_id = scene["scene_id"]
    num_frames = scene["frames"]
    fps = scene["fps"]
    seed = scene["seed"]
    prompt = load_prompt(scene["prompt_file"])

    output_path = RENDERS_DIR / scene["output"]

    print(f"\n🎬 Generating {scene_id} → {output_path}")

    cmd = [
        "python",
        "inference.py",
        "--prompt", prompt,
        "--output_path", str(output_path),
        "--num_frames", str(num_frames),
        "--frame_rate", str(fps),
        "--seed", str(seed),
        "--offload_to_cpu"
    ]

    subprocess.run(cmd, cwd=LTX_DIR, check=True)

print("\n✅ All scenes generated successfully.")