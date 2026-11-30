"""Draw one 1080x1920 background per scene: teal sticker label, frame pair, model name, handle.

Needs Pillow and the macOS system fonts. On another system, reuse the committed overlays/ images,
or point FONTS to equivalent files (the result will differ slightly).
Run fetch.py first. Writes overlays/bg1.png ... and assets/label.png.
"""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = "/System/Library/Fonts/"
CAMPAIGN = json.loads((HERE / "campaign.json").read_text(encoding="utf-8"))
COLORS = {k: v for k, v in CAMPAIGN["colors"].items()}

# layout, in final-frame pixels
LABEL_Y = 350                     # centre of the sticker
STRIP = (268, 420)                # vertical band redrawn for the sticker
TEXT_Y, THUMB_Y, THUMB_W, THUMB_H = 475, 506, 390, 292
MODEL_BASELINE = 857
VIDEO = (94, 882, 892, 668)       # x, y, width, height (the joiners use the same numbers)
HANDLE_Y = 1572

K = 3                             # the sticker is drawn at 3x and scaled down


def s(v):
    return v * K


def font(name, size, weight=None):
    f = ImageFont.truetype(FONTS + name, size)
    if weight:
        f.set_variation_by_name(weight)
    return f


SIZE = (s(1080), s(STRIP[1] - STRIP[0]))
CX, CY = s(540), s(LABEL_Y - STRIP[0])


def quad(w, h, skew, angle):
    t = math.tan(math.radians(angle))
    points = [(-w / 2 + skew, -h / 2), (w / 2 + skew, -h / 2), (w / 2 - skew, h / 2), (-w / 2 - skew, h / 2)]
    return [(CX + s(x), CY + s(y) - s(x) * t) for x, y in points]


def inset(poly, dist):
    """Move every edge of a clockwise convex polygon inward by dist."""
    edges = []
    for i in range(len(poly)):
        (ax, ay), (bx, by) = poly[i], poly[(i + 1) % len(poly)]
        dx, dy = bx - ax, by - ay
        n = math.hypot(dx, dy)
        edges.append(((ax - dy / n * dist, ay + dx / n * dist), (dx, dy)))
    out = []
    for i in range(len(poly)):
        (p, r), (q, t) = edges[i - 1], edges[i]
        u = ((q[0] - p[0]) * t[1] - (q[1] - p[1]) * t[0]) / (r[0] * t[1] - r[1] * t[0])
        out.append((p[0] + r[0] * u, p[1] + r[1] * u))
    return out


def mask(poly):
    m = Image.new("L", SIZE, 0)
    ImageDraw.Draw(m).polygon(poly, fill=255)
    return m


def sticker(width=284, height=70, skew=18, angle=4.6):
    """Slanted sticker: soft lifted shadow, white rim, teal gradient, inner line, white mark and name."""
    im = Image.new("RGB", SIZE, "white")
    outer = quad(width, height, skew, angle)
    tl, tr, br, bl = outer
    shadow = [(tl[0] + s(40), tl[1] + s(6)), (tr[0] + s(1), tr[1] - s(6)), (tr[0] - s(2), tr[1] + s(14)),
              (br[0] - s(40), br[1] + s(2)), (bl[0] + s(20), bl[1] + s(9)), (bl[0] + s(4), bl[1] - s(8))]
    soft = mask(shadow).filter(ImageFilter.GaussianBlur(s(4.5))).point(lambda v: int(v * 0.5))
    im.paste((0, 0, 0), (0, 0), soft)
    ImageDraw.Draw(im).polygon(outer, fill="white")
    body = inset(outer, s(5))
    body_mask = mask(body)

    xs, ys = [p[0] for p in body], [p[1] for p in body]
    x0, y0 = int(min(xs)), int(min(ys))
    bw, bh = int(max(xs)) + 1 - x0, int(max(ys)) + 1 - y0
    low, mid, high = (tuple(c) for c in COLORS["labelStops"])
    glow = COLORS["labelGlow"]
    gx, gy = 0.80 * bw, 0.10 * bh
    reach = 0.55 * (gx ** 2 + (bh - gy) ** 2) ** 0.5 + 0.18 * bw
    dx, dy = math.sin(math.radians(125)), -math.cos(math.radians(125))
    length = abs(bw * dx) + abs(bh * dy)
    small = Image.new("RGB", (bw // 3 + 1, bh // 3 + 1))
    px = small.load()
    for j in range(small.height):
        for i in range(small.width):
            x, y = i * 3, j * 3
            t = min(1, max(0, ((x - bw / 2) * dx + (y - bh / 2) * dy) / length + 0.5))
            a, b, u = (low, mid, t / 0.5) if t < 0.5 else (mid, high, (t - 0.5) / 0.5)
            c = [a[k] + (b[k] - a[k]) * u for k in range(3)]
            g = 0.55 * max(0, 1 - ((x - gx) ** 2 + (y - gy) ** 2) ** 0.5 / reach)
            px[i, j] = tuple(round(c[k] + (glow[k] - c[k]) * g) for k in range(3))
    fill = Image.new("RGB", SIZE)
    fill.paste(small.resize((bw, bh), Image.BICUBIC), (x0, y0))
    im.paste(fill, (0, 0), body_mask)
    ring = inset(body, s(5))
    ImageDraw.Draw(im).line(ring + ring[:2], fill=tuple(COLORS["labelInnerLine"]), width=s(2), joint="curve")

    name_font = font("SFNS.ttf", s(42), "Semibold")
    mark = Image.open(HERE / "assets" / "mark.png").convert("L")
    mark_h = s(36)
    mark_w = round(mark.width * mark_h / mark.height)
    mark = mark.resize((mark_w, mark_h), Image.LANCZOS)
    gap = s(13)
    glyphs = Image.new("L", SIZE, 0)
    d = ImageDraw.Draw(glyphs)
    content = mark_w + gap + d.textlength(CAMPAIGN["labelText"], font=name_font)
    cap = -name_font.getbbox("H", anchor="ls")[1]
    x = CX - content / 2
    glyphs.paste(255, (round(x), round(CY - mark_h / 2)), mark)
    d.text((x + mark_w + gap, CY + cap / 2), CAMPAIGN["labelText"], font=name_font, fill=255, anchor="ls")
    glyphs = glyphs.rotate(angle, resample=Image.BICUBIC, center=(CX, CY))
    im.paste((255, 255, 255), (0, 0), Image.composite(glyphs, Image.new("L", SIZE, 0), body_mask))
    return im.resize((1080, STRIP[1] - STRIP[0]), Image.LANCZOS)


def main():
    label = sticker()
    label.save(HERE / "assets" / "label.png")
    handle = Image.open(HERE / "assets" / "handle.png").convert("RGB")
    serif = font("Supplemental/Georgia.ttf", 34)
    model = font("Supplemental/Georgia.ttf", 39)
    digit = font("Supplemental/Arial Bold.ttf", 37)
    word, number = CAMPAIGN["modelLabel"]
    plus = tuple(COLORS["plus"])
    (HERE / "overlays").mkdir(exist_ok=True)
    for n, _ in enumerate(CAMPAIGN["scenes"], 1):
        bg = Image.new("RGB", (1080, 1920), "white")
        bg.paste(label, (0, STRIP[0]))
        d = ImageDraw.Draw(bg)
        for text, key, x in (("FIRST FRAME", "a", 540 - 50 - THUMB_W), ("LAST FRAME", "b", 590)):
            widths = [d.textlength(c, font=serif) for c in text]
            cx = x + THUMB_W / 2 - (sum(widths) + 2 * (len(text) - 1)) / 2
            for c, w in zip(text, widths):
                d.text((cx, TEXT_Y), c, font=serif, fill="black", anchor="lm")
                cx += w + 2
            frame = Image.open(HERE / "input" / f"{n}{key}.webp").convert("RGB")
            bg.paste(frame.resize((THUMB_W, THUMB_H), Image.LANCZOS), (x, THUMB_Y))
        cy = THUMB_Y + THUMB_H // 2
        d.rectangle((525, cy - 2, 555, cy + 2), fill=plus)
        d.rectangle((538, cy - 15, 542, cy + 15), fill=plus)
        word_width = sum(d.textlength(c, font=model) + 3 for c in word)
        x = 540 - (word_width + d.textlength(number, font=digit)) / 2
        for c in word:
            d.text((x, MODEL_BASELINE), c, font=model, fill="black", anchor="ls")
            x += d.textlength(c, font=model) + 3
        d.text((x, MODEL_BASELINE), number, font=digit, fill="black", anchor="ls")
        bg.paste(handle, (455, HANDLE_Y))
        bg.save(HERE / "overlays" / f"bg{n}.png", optimize=True)
        print("overlay", n)


if __name__ == "__main__":
    main()
