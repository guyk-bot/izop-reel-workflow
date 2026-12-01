"""Render the vertical review reel from the four approved image pairs and MAGI-2 shots."""

import argparse
import json
import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from shot_data import SHOTS


HERE = Path(__file__).resolve().parent
CANVAS_SIZE = (1080, 1920)
FPS = 25
VIDEO = (64, 914, 952, 536)
INK = "#eef4ff"
SILVER = "#bccbe1"
GOLD = "#e6c591"
EDGE = "#34465f"


def font(size, serif=False, bold=False):
    families = {
        (True, False): ("georgia.ttf", "Georgia.ttf", "DejaVuSerif.ttf"),
        (False, False): ("segoeui.ttf", "Arial.ttf", "DejaVuSans.ttf"),
        (False, True): ("segoeuib.ttf", "Arial Bold.ttf", "DejaVuSans-Bold.ttf"),
    }
    roots = (
        Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
        Path("/System/Library/Fonts/Supplemental"),
        Path("/usr/share/fonts/truetype/dejavu"),
    )
    for root in roots:
        for family in families[(serif, bold)]:
            candidate = root / family
            if candidate.is_file():
                return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default(size=size)


def title(draw, text, position, size, color=INK, serif=False, bold=False):
    draw.text(position, text, font=font(size, serif, bold), fill=color, anchor="mm")


def brand_sticker():
    # Draw at 4× so the rim and slanted joins remain clean in the portrait export.
    badge = Image.new("RGBA", (1280, 440))
    draw = ImageDraw.Draw(badge)
    draw.polygon([(106, 120), (1240, 62), (1170, 325), (30, 382)], fill=(0, 0, 0, 150))
    badge = badge.filter(ImageFilter.GaussianBlur(18))
    face = Image.new("RGBA", (1280, 440))
    draw = ImageDraw.Draw(face)
    draw.polygon([(134, 119), (1228, 53), (1125, 302), (25, 368)], fill=INK)
    draw.polygon([(146, 133), (1203, 69), (1113, 288), (50, 352)], fill="#233d63")
    logo = Image.open(HERE / "doc_visuals/izop-logo-official.png").convert("L")
    logo = logo.crop(logo.getbbox()).resize((130, 124), Image.Resampling.LANCZOS)
    wordmark = Image.new("RGBA", face.size)
    wordmark.paste(INK, (323, 148), logo)
    title(ImageDraw.Draw(wordmark), "iZop AI", (717, 208), 132, bold=True)
    face.alpha_composite(wordmark.rotate(3.4, Image.Resampling.BICUBIC))
    badge.alpha_composite(face)
    return badge.resize((320, 110), Image.Resampling.LANCZOS)


def backdrop():
    gradient = Image.new("RGB", (1, CANVAS_SIZE[1]))
    top, bottom = (15, 30, 54), (5, 11, 24)
    gradient.putdata([
        tuple(round(a + (b - a) * y / (CANVAS_SIZE[1] - 1)) for a, b in zip(top, bottom))
        for y in range(CANVAS_SIZE[1])
    ])
    image = gradient.resize(CANVAS_SIZE)
    badge = brand_sticker()
    image.paste(badge, (380, 218), badge)
    draw = ImageDraw.Draw(image)
    title(draw, "A jewel. A wild reveal.", (540, 384), 76, serif=True)
    return image


def add_image(image, name, box):
    x, y, width, height = box
    ImageDraw.Draw(image).rectangle((x - 2, y - 2, x + width + 1, y + height + 1), fill=EDGE)
    with Image.open(HERE / "frames" / name) as source:
        frame = ImageOps.fit(source.convert("RGB"), (width, height), Image.Resampling.LANCZOS)
    image.paste(frame, (x, y))


def scene_card(shot):
    image = backdrop()
    draw = ImageDraw.Draw(image)
    title(draw, f"{shot['name'].title()}  /  {shot['piece']}", (540, 475), 42, GOLD)
    title(draw, "FIRST FRAME", (276, 557), 29, SILVER, bold=True)
    title(draw, "LAST FRAME", (804, 557), 29, SILVER, bold=True)
    add_image(image, shot["first"], (64, 585, 424, 238))
    add_image(image, shot["last"], (592, 585, 424, 238))
    draw.line((527, 704, 553, 704), fill=GOLD, width=3)
    draw.line((540, 691, 540, 717), fill=GOLD, width=3)
    title(draw, "MAGI-2", (540, 869), 36, bold=True)
    x, y, width, height = VIDEO
    draw.rectangle((x - 2, y - 2, x + width + 1, y + height + 1), fill=EDGE)
    title(draw, "@izop.ai", (540, 1530), 28, SILVER)
    return image


def closing_card():
    image = backdrop()
    draw = ImageDraw.Draw(image)
    add_image(image, "05_ensemble.png", (64, 536, 952, 536))
    title(draw, "Get the prompts + full guide", (540, 1187), 49, bold=True)
    title(draw, "izop.ai  →  Resources", (540, 1264), 38, GOLD)
    title(draw, "Search “A jewel. A wild reveal.”", (540, 1324), 35, SILVER)
    return image


def render(input_dir, output):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cuts = json.loads((input_dir / "cuts.json").read_text(encoding="utf-8"))
    encode = [
        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_trc", "bt709",
        "-color_primaries", "bt709", "-movflags", "+faststart",
    ]
    with TemporaryDirectory(prefix="moonlit-reel-") as temp:
        work = Path(temp)
        segments = []
        for index, shot in enumerate(SHOTS):
            bg, segment = work / "scene.png", work / f"{index}.mp4"
            scene_card(shot).save(bg)
            cut = cuts[shot["n"]]
            start, duration = cut["startSeconds"], cut["durationSeconds"]
            x, y, width, height = VIDEO
            filters = (
                f"[1:v]fps={FPS},scale={width}:{height}:force_original_aspect_ratio=decrease,"
                f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=0x051020,setsar=1[result];"
                f"[0:v][result]overlay={x}:{y}:shortest=1[scene]"
            )
            subprocess.run([
                ffmpeg, "-v", "error", "-y", "-filter_complex_threads", "1",
                "-loop", "1", "-framerate", str(FPS), "-i", str(bg),
                "-ss", str(start), "-i", str(input_dir / cut["file"]),
                "-t", str(duration), "-filter_complex", filters, "-map", "[scene]",
                *encode, str(segment),
            ], check=True)
            segments.append(segment)
        bg, end = work / "closing.png", work / "end.mp4"
        closing_card().save(bg)
        subprocess.run([
            ffmpeg, "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS),
            "-i", str(bg), "-t", "3.2", *encode, str(end),
        ], check=True)
        segments.append(end)
        playlist = work / "segments.txt"
        playlist.write_text("".join(f"file '{p.name}'\n" for p in segments), encoding="utf-8")
        output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            ffmpeg, "-v", "error", "-y", "-f", "concat", "-safe", "1", "-i", str(playlist),
            "-c", "copy", "-movflags", "+faststart", str(output),
        ], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    render(args.input_dir, args.output)
