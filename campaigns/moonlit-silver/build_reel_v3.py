"""Build the second Moonlit Silver social cut from the ten revised frames and five MAGI-2 clips."""

import argparse
import json
import subprocess
import wave
from pathlib import Path
from tempfile import TemporaryDirectory

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageOps

from build_reel import CANVAS_SIZE, EDGE, GOLD, HERE, INK, SILVER, brand_sticker, title


FPS = 25
SAMPLE_RATE = 48000
FRAMES = HERE / "frames-v3"
SCENES = (
    ("01-horse", "Tourmaline headpiece"),
    ("02-hare", "Moonstone necklace"),
    ("03-stag", "Garnet drop earring"),
    ("04-wolf", "Amethyst bracelet"),
    ("05-ensemble", "The collection"),
)


def still(canvas, path, x, y, width, height):
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((x - 1, y - 1, x + width, y + height), fill=EDGE)
    with Image.open(path) as image:
        canvas.paste(ImageOps.fit(image.convert("RGB"), (width, height)), (x, y))


def make_layout(index, slug, piece, reference_frames=None, model_label="MAGI-2"):
    image = Image.new("RGB", CANVAS_SIZE, "#080e1c")
    badge = brand_sticker().resize((228, 78), Image.Resampling.LANCZOS)
    image.paste(badge, (426, 196), badge)
    draw = ImageDraw.Draw(image)
    if index == 4:
        title(draw, "Moonlit Silver", (540, 371), 75, serif=True)
        title(draw, "Get the prompts + full guide", (540, 1247), 51, bold=True)
        title(draw, "izop.ai  →  Resources", (540, 1320), 43, GOLD)
        title(draw, "Search “A jewel. A wild reveal.”", (540, 1378), 33, SILVER)
        return image, 512
    if index == 0:
        title(draw, "A jewel. A wild reveal.", (540, 350), 69, serif=True)
    if index < 2:
        for anchor, label, x in (("first", "FIRST FRAME", 192), ("last", "LAST FRAME", 598)):
            title(draw, label, (x + 145, 464), 24, SILVER, bold=True)
            frame = reference_frames[anchor] if reference_frames else FRAMES / f"{slug}-{anchor}.png"
            still(image, frame, x, 488, 290, 164)
        title(draw, "→", (540, 570), 39, GOLD)
    else:
        title(draw, "STARTING FRAME", (540, 406), 24, SILVER, bold=True)
        frame = reference_frames["first"] if reference_frames else FRAMES / f"{slug}-first.png"
        still(image, frame, 348, 441, 384, 216)
    title(draw, model_label, (540, 693), 27, SILVER, bold=True)
    title(draw, piece, (540, 1400), 52, INK, serif=True)
    return image, 727


def make_white_layout(index, frames):
    image = Image.new("RGB", CANVAS_SIZE, "#ffffff")
    badge = brand_sticker()
    image.paste(badge, (380, 224), badge)
    draw = ImageDraw.Draw(image)
    ink, accent, muted = "#181a1f", "#233d63", "#68707b"
    if index == 4:
        title(draw, "Moonlit Silver", (540, 432), 66, ink, serif=True)
        title(draw, "MAGI-2", (540, 510), 35, ink, serif=True)
        title(draw, "Get the prompts + full guide", (540, 1231), 47, ink, bold=True)
        title(draw, "izop.ai  →  Resources", (540, 1310), 39, accent, bold=True)
        title(draw, "Search “A jewel. A wild reveal.”", (540, 1371), 32, muted)
        y = 558
    else:
        for anchor, label, x in (("first", "FIRST FRAME", 67), ("last", "LAST FRAME", 609)):
            title(draw, label, (x + 202, 416), 33, ink, serif=True)
            with Image.open(frames[anchor]) as frame:
                image.paste(ImageOps.fit(frame.convert("RGB"), (404, 227)), (x, 453))
        title(draw, "+", (540, 566), 48, accent, bold=True)
        title(draw, "MAGI-2", (540, 769), 43, ink, serif=True)
        y = 824
    title(draw, "@IZOP.AI", (540, 1514), 30, muted, bold=True)
    return image, y


def extract_shown_frames(ffmpeg, source, work, start, duration):
    frames = {}
    for anchor, timestamp in (("first", start), ("last", start + duration - 1 / FPS)):
        frame = work / f"{anchor}.png"
        subprocess.run([
            ffmpeg, "-v", "error", "-y", "-ss", f"{timestamp:.6f}", "-i", str(source),
            "-vf", f"fps={FPS}", "-frames:v", "1", "-update", "1", str(frame),
        ], check=True)
        frames[anchor] = frame
    return frames


def synthesize_score(path, durations):
    """Compose one original pulse and bell score with accents at the scene changes."""
    length = sum(durations)
    rate = SAMPLE_RATE
    rng = np.random.default_rng(713)
    mix = np.zeros((round(length * rate), 2), dtype=np.float32)

    def add(start, sound, volume, pan=0):
        offset = round(start * rate)
        count = min(len(sound), len(mix) - offset)
        if count > 0:
            mix[offset:offset + count, 0] += sound[:count] * volume * (1 - pan)
            mix[offset:offset + count, 1] += sound[:count] * volume * (1 + pan)

    def span(seconds):
        return np.arange(round(seconds * rate)) / rate

    def tone(midi):
        return 440 * 2 ** ((midi - 69) / 12)

    starts = np.cumsum([0, *durations[:-1]])
    chords = [(39, 54, 58), (35, 54, 59), (42, 54, 61), (37, 56, 61), (39, 54, 58)]
    for start, duration, (root, third, top) in zip(starts, durations, chords):
        t = span(duration + 0.45)
        env = np.minimum(t / 0.35, 1) * np.clip((duration + 0.45 - t) / 0.7, 0, 1)
        for midi, pan in [(root + 12, -0.27), (third, 0.23), (top, -0.11)]:
            phase = 2 * np.pi * tone(midi) * t
            pad = (np.sin(phase + 0.11 * np.sin(2 * np.pi * 0.8 * t))
                   + 0.23 * np.sin(2.002 * phase)) * env
            add(start, pad, 0.035, pan)
        for beat in np.arange(0, duration, 0.5):
            t = span(0.36)
            bass = np.sin(2 * np.pi * tone(root) * t) * np.exp(-7 * t) * np.minimum(t / 0.013, 1)
            add(start + beat, bass, 0.108 if beat % 1 == 0 else 0.073)
            if beat % 1 == 0:
                t = span(0.24)
                phase = 2 * np.pi * (43 * t + 7 * (1 - np.exp(-18 * t)))
                add(start + beat, np.sin(phase) * np.exp(-22 * t) * np.minimum(t / .008, 1), .18)
            else:
                t = span(.095)
                noise = np.diff(rng.normal(size=len(t) + 1))
                add(start + beat, noise * np.exp(-47 * t) * np.minimum(t / .005, 1), .018, .27)

    for index, (start, duration) in enumerate(zip(starts, durations)):
        t = span(1.3)
        f = tone((75, 78, 80, 82, 87)[index])
        bell = (
            np.sin(2 * np.pi * f * t) + .22 * np.sin(2 * np.pi * 2.71 * f * t)
        ) * np.exp(-4.4 * t) * np.minimum(t / .018, 1)
        accent = start + (0.45 if index in (0, 3) else duration - 1.4)
        add(accent, bell, .105, -.30)
        add(accent + .166, bell, .031, .48)
    end = round(SAMPLE_RATE * .65)
    mix[-end:] *= np.linspace(1, 0, end)[:, None]
    mix *= min(2.2, 0.79 / float(np.abs(mix).max()))
    with wave.open(str(path), "wb") as score:
        score.setparams((2, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        score.writeframes((mix * 32767).astype("<i2").tobytes())


def render(input_dir, output, *, white=False, music=None, music_start=0):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cuts = json.loads((input_dir / "cuts.json").read_text(encoding="utf-8"))
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="moonlit-v3-") as temp:
        work = Path(temp)
        durations = []
        for index, (slug, piece) in enumerate(SCENES):
            cut = cuts[slug]
            duration = cut["durationSeconds"]
            start = cut.get("startSeconds", 0)
            source = input_dir / cut["file"]
            if white:
                frames = extract_shown_frames(ffmpeg, source, work, start, duration) if index < 4 else {}
                layout, y = make_white_layout(index, frames)
                width, height, left, pad = 1000, 562, 40, "white"
            else:
                reference_frames = {
                    anchor: input_dir / name for anchor, name in cut.get("referenceFrames", {}).items()
                }
                layout, y = make_layout(
                    index, slug, cut.get("piece", piece), reference_frames, cut.get("modelLabel", "MAGI-2")
                )
                width, height, left, pad = 1080, 608, 0, "0x080e1c"
            backdrop = work / "layout.png"
            layout.save(backdrop)
            durations.append(duration)
            filters = (
                f"[1:v]fps={FPS},scale={width}:{height}:force_original_aspect_ratio=decrease,"
                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color={pad},setsar=1[result];"
                f"[0:v][result]overlay={left}:{y}:shortest=1[scene]"
            )
            subprocess.run([
                ffmpeg, "-v", "error", "-y", "-filter_complex_threads", "1",
                "-loop", "1", "-framerate", str(FPS), "-i", str(backdrop),
                "-ss", str(start), "-i", str(source),
                "-t", str(duration), "-filter_complex", filters, "-map", "[scene]",
                "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
                str(work / f"{index}.mp4"),
            ], check=True)

        manifest = work / "segments.txt"
        manifest.write_text("".join(f"file '{i}.mp4'\n" for i in range(len(SCENES))), encoding="utf-8")
        if music is None:
            audio = work / "score.wav"
            synthesize_score(audio, durations)
            audio_input = ["-i", str(audio)]
            audio_filter = []
        else:
            length = sum(durations)
            audio_input = ["-ss", str(music_start), "-i", str(music)]
            audio_filter = ["-af", f"volume=0.75,afade=t=in:d=0.08,afade=t=out:st={length - 0.65}:d=0.65"]
        subprocess.run([
            ffmpeg, "-v", "error", "-y", "-f", "concat", "-safe", "1", "-i", str(manifest),
            *audio_input, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
            *audio_filter, "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(output),
        ], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--white", action="store_true", help="Use the white frame-pair layout")
    parser.add_argument("--music", type=Path, help="Authorized soundtrack file")
    parser.add_argument("--music-start", type=float, default=0, help="Soundtrack start in seconds")
    args = parser.parse_args()
    render(args.input_dir, args.output, white=args.white, music=args.music, music_start=args.music_start)
