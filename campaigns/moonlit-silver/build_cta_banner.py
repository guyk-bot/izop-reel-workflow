from pathlib import Path
from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
VISUALS = ROOT / "doc_visuals"
LOGO = VISUALS / "izop-logo-official.png"
OUTPUT = VISUALS / "izop-magi2-offer-footer.png"
W, H = 1300, 220


def font(size, bold=False):
    name = "arialbd.ttf" if bold else "arial.ttf"
    return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)


im = Image.new("RGB", (W, H), "#08172e")
d = ImageDraw.Draw(im)
d.rounded_rectangle((1, 1, W - 2, H - 2), radius=26, outline="#375d83", width=3)
d.rounded_rectangle((22, 43, 140, 161), radius=24, fill="#142d4b")

mark = Image.open(LOGO).convert("RGB").resize((84, 84), Image.Resampling.LANCZOS)
alpha = mark.convert("L").point(lambda p: 0 if p < 80 else min(255, (p - 80) * 2))
white_mark = Image.new("RGBA", (84, 84), (255, 255, 255, 0))
white_mark.putalpha(alpha)
im.paste(white_mark, (39, 60), white_mark)

d.rounded_rectangle((165, 25, 394, 59), radius=17, fill="#d8ba83")
d.text((184, 30), "LIMITED-TIME OFFER", font=font(18, True), fill="#10243e")
d.text((165, 67), "Make your first MAGI-2 video", font=font(37, True), fill="white")
d.text((165, 122), "30-day Starter trial  +  $4.50 in free credits", font=font(25), fill="#d5e5f3")
d.text((165, 166), "iZop AI  ·  Your first video starts here", font=font(19), fill="#a9c6db")

d.rounded_rectangle((963, 65, 1268, 137), radius=18, fill="#d8ba83")
d.text((993, 88), "CLAIM YOUR OFFER  →", font=font(23, True), fill="#10243e")
d.text((1043, 155), "www.izop.ai", font=font(22, True), fill="#d8e9f6")

im.save(OUTPUT, optimize=True)
print(OUTPUT)
