"""Same reel with ffmpeg (Windows, Linux or Mac). NOT YET TESTED: check the output before using it.

Run fetch.py first; overlays/ is already committed. Writes out/<slug>-reel.mp4.
"""
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
campaign = json.loads((HERE / "campaign.json").read_text(encoding="utf-8"))
count = len(campaign["scenes"])
(HERE / "out").mkdir(exist_ok=True)

inputs, filters, joined = [], [], ""
for i in range(count):
    inputs += ["-i", str(HERE / "input" / f"{i + 1}.mp4")]
    inputs += ["-loop", "1", "-framerate", "25", "-i", str(HERE / "overlays" / f"bg{i + 1}.png")]
    v, bg = 2 * i, 2 * i + 1
    filters.append(f"[{v}:v]scale=892:668:force_original_aspect_ratio=increase,crop=892:668,fps=25,setsar=1[v{i}]")
    filters.append(f"[{bg}:v][v{i}]overlay=94:882:shortest=1,format=yuv420p[s{i}]")
    filters.append(f"[{v}:a]afade=t=in:d=0.2,afade=t=out:st=9.8:d=0.2,aresample=48000[a{i}]")
    joined += f"[s{i}][a{i}]"
filters.append(f"{joined}concat=n={count}:v=1:a=1[vout][aout]")

out = HERE / "out" / f"{campaign['slug']}-reel.mp4"
subprocess.run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[vout]", "-map", "[aout]",
                "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", str(out)], check=True)
print("saved", out)
