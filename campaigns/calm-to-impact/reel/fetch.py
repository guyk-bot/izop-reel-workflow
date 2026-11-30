"""Download the approved frames and clips listed in campaign.json into input/. Run from anywhere."""
import json
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
campaign = json.loads((HERE / "campaign.json").read_text(encoding="utf-8"))
(HERE / "input").mkdir(exist_ok=True)

for n, scene in enumerate(campaign["scenes"], 1):
    for key, name in (("firstImage", f"{n}a.webp"), ("lastImage", f"{n}b.webp"), ("video", f"{n}.mp4")):
        target = HERE / "input" / name
        if target.exists():
            continue
        request = urllib.request.Request(scene[key], headers={"User-Agent": "reel-builder"})
        with urllib.request.urlopen(request, timeout=180) as response:
            target.write_bytes(response.read())
        print("saved", target.name, target.stat().st_size)
