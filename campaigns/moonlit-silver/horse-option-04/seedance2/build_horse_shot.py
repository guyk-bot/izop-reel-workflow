"""Fit the 1080p Seedance source into the five-second reel opening."""

import subprocess
from pathlib import Path

import imageio_ffmpeg


def main():
    directory = Path(__file__).resolve().parent
    source = directory / "horse-amethyst-seedance2-source.mp4"
    output = directory / "horse-amethyst-seedance2.mp4"
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    filters = "tpad=stop_duration=1.04:stop_mode=clone,fps=25"
    subprocess.run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
        "-vf", filters, "-frames:v", "125", "-an", "-c:v", "libx264",
        "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(output),
    ], check=True)
    subprocess.run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(output),
        "-vf", r"select=eq(n\,124)", "-frames:v", "1", "-update", "1",
        str(directory / "last-frame.png"),
    ], check=True)


if __name__ == "__main__":
    main()
