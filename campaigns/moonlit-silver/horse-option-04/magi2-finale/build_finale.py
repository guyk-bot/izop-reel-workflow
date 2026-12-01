"""Export the first three seconds of the MAGI-2 ensemble source."""

from pathlib import Path
import subprocess

import imageio_ffmpeg


def main():
    directory = Path(__file__).resolve().parent
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    source = directory / "moonlit-ensemble-magi2-source.mp4"
    output = directory / "moonlit-ensemble-magi2-three-seconds.mp4"
    subprocess.run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(source),
        "-vf", "fps=25", "-frames:v", "75", "-an", "-c:v", "libx264",
        "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(output),
    ], check=True)


if __name__ == "__main__":
    main()
