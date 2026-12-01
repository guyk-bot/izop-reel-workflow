"""Finish the profile-to-jewellery move with a uniform lens crop."""

from pathlib import Path
import subprocess

import imageio_ffmpeg


def main():
    directory = Path(__file__).resolve().parent
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    clip = directory / "horse-amethyst-camera-push.mp4"
    ramp = "clip((on-55)/69,0,1)"
    zoom = f"1+0.51*({ramp}*{ramp}*(3-2*{ramp}))"
    filters = ",".join((
        "trim=end_frame=81",
        "setpts=1.55*PTS",
        "tpad=stop_duration=0.24:stop_mode=clone",
        "minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
        "scale=3840:2160:flags=lanczos",
        f"zoompan=z='{zoom}':x='clip(iw*0.57-iw/zoom/2,0,iw-iw/zoom)'"
        ":y='clip(ih*0.405-ih/zoom/2,0,ih-ih/zoom)':d=1:s=1920x1080:fps=25",
        "setsar=1",
    ))
    subprocess.run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(directory / "horse-amethyst-magi2-source.mp4"),
        "-vf", filters, "-frames:v", "125", "-an", "-c:v", "libx264",
        "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(clip),
    ], check=True)
    subprocess.run([
        ffmpeg, "-hide_banner", "-loglevel", "error", "-y", "-i", str(clip),
        "-vf", "select=eq(n\\,124)", "-frames:v", "1", "-update", "1",
        str(directory / "last-frame.png"),
    ], check=True)


if __name__ == "__main__":
    main()
