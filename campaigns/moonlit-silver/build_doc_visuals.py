from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
FRAMES = ROOT / 'frames'
OUT = ROOT / 'doc_visuals'
OUT.mkdir(exist_ok=True)

SHOTS = [
    ('horse', '01  HORSE', 'JEWELLERY  →  ANIMAL'),
    ('hare', '02  HARE', 'ANIMAL  →  JEWELLERY DETAIL'),
    ('stag', '03  STAG', 'WIDE PROFILE  →  CLOSER FRONT'),
    ('wolf', '04  WOLF', 'JEWELLERY DETAIL  →  ANIMAL'),
]

def font(size, bold=False):
    candidates = (
        ['C:/Windows/Fonts/arialbd.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
        if bold else
        ['C:/Windows/Fonts/arial.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']
    )
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

for index, (animal, title, move) in enumerate(SHOTS, 1):
    image = Image.new('RGB', (1400, 530), '#08172E')
    draw = ImageDraw.Draw(image)
    draw.text((40, 24), title, font=font(38, True), fill='white')
    draw.text((40, 74), move, font=font(24), fill='#C5D9E8')
    for j, label in enumerate(('FIRST FRAME', 'LAST FRAME')):
        path = FRAMES / f'{index:02}_{animal}_{"first" if j == 0 else "last"}.png'
        with Image.open(path) as source:
            frame = ImageOps.fit(source.convert('RGB'), (650, 365), method=Image.Resampling.LANCZOS)
        x = 35 + j * 680
        image.paste(frame, (x, 128))
        draw.text((x + 10, 500), label, font=font(20, True), fill='#C5D9E8')
    image.save(OUT / f'{index:02}_{animal}_pair.jpg', quality=90, optimize=True)

with Image.open(FRAMES / '05_ensemble.png') as source:
    cover = ImageOps.fit(source.convert('RGB'), (1400, 788), method=Image.Resampling.LANCZOS)
cover.save(OUT / '05_ensemble.jpg', quality=90, optimize=True)
