"""Create four in-body offer cards used by the guide and PDF."""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

VISUALS = Path(__file__).resolve().parent / "doc_visuals"
LOGO = VISUALS / "izop-logo-official.png"
WENDY_ONE = VISUALS / "WendyOne-Regular.ttf"
W, H = 1400, 260

OFFERS = [
    ("01_magi2_offer.png", "Make your first MAGI-2 video", "30-day Starter trial  +  $4.50 in free credits", "CLAIM YOUR OFFER"),
    ("02_credits_offer.png", "Claim $4.50 in free AI video credits", "Use MAGI-2 with a 30-day Starter trial", "GET MY CREDITS"),
    ("03_starter_offer.png", "Start creating with MAGI-2", "Your 30-day Starter trial includes $4.50 in free credits", "START MY TRIAL"),
    ("04_first_video_offer.png", "Your first AI jewellery video starts here", "30-day Starter trial  +  $4.50 in MAGI-2 video credits", "BOOK TO CLAIM"),
]


def font(size, bold=False):
    candidates = (
        ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
        if bold else
        ["C:/Windows/Fonts/arial.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    )
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def make_card(filename, headline, detail, button):
    im = Image.new("RGB", (W, H), "#08172e")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, W - 3, H - 3), radius=28, outline="#557493", width=3)
    d.rounded_rectangle((28, 73, 162, 207), radius=26, fill="#17395b")

    mark = Image.open(LOGO).convert("RGB").resize((128, 128), Image.Resampling.LANCZOS)
    alpha = mark.convert("L").point(lambda p: 0 if p < 80 else min(255, (p - 80) * 2))
    white_mark = Image.new("RGBA", (128, 128), (255, 255, 255, 0))
    white_mark.putalpha(alpha)
    im.paste(white_mark, (31, 76), white_mark)

    d.text((188, 16), "iZop AI", font=ImageFont.truetype(WENDY_ONE, 49), fill="white")
    d.rounded_rectangle((410, 24, 722, 69), radius=22, fill="#d62839")
    d.text((440, 34), "LIMITED-TIME OFFER", font=font(22, True), fill="white")
    d.text((188, 85), headline, font=font(38, True), fill="white")
    d.text((188, 143), detail, font=font(27), fill="#d6e5f0")
    d.text((188, 208), "Book a 10-minute setup call to claim", font=font(20), fill="#a9c6db")

    d.rounded_rectangle((1084, 84, 1365, 165), radius=20, fill="#d8ba83")
    tw = d.textlength(button, font=font(24, True))
    d.text((1084 + (281 - tw) / 2, 108), button, font=font(24, True), fill="#10243e")
    url = "izop.ai/demo"
    url_font = font(31, True)
    url_width = d.textlength(url, font=url_font)
    d.text((1084 + (281 - url_width) / 2, 183), url, font=url_font, fill="white")
    out = VISUALS / filename
    im.save(out, optimize=True)
    print(out)


if __name__ == "__main__":
    for offer in OFFERS:
        make_card(*offer)
