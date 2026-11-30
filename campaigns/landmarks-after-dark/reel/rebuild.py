"""Rebuild the landmark teaching reel using the committed overlay and licensed source.

Requires ffmpeg on PATH (or imageio-ffmpeg). Supply downloaded original silent
source and the authorized Sahara source; no credentials or music are fetched.
The iZop browser export is authoritative; this is a portable equivalent edit,
not a promise of identical encoder bytes.
"""
import argparse
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original silent 1080x1920 reel")
    parser.add_argument("audio", type=Path, help="Licensed full Sahara source, not the 46s excerpt")
    parser.add_argument("--output", type=Path, default=HERE.parent / "drafts" / "landmarks-sahara-rebuild.mp4")
    args = parser.parse_args()
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        import imageio_ffmpeg
        ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([
        ffmpeg, "-y", "-i", str(args.source),
        "-loop", "1", "-i", str(HERE / "assets" / "brand-overlay.png"),
        "-ss", "26.3333333333", "-i", str(args.audio),
        "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto[v];[2:a]volume=0.8[a]",
        "-map", "[v]", "-map", "[a]", "-t", "18.1666666667",
        "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(args.output),
    ], check=True)


if __name__ == "__main__":
    main()
