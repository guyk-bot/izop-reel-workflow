"""Build the minimal customer guide PDF and its editable Markdown mirror."""

from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from shot_data import SHOTS, VIDEO_PROMPTS

ROOT = Path(__file__).resolve().parent
VISUALS = ROOT / "doc_visuals"
PDF = ROOT / "moonlit-silver-v2-approval-guide.pdf"
MARKDOWN = ROOT / "APPROVAL_GUIDE.md"
OFFER_URL = "https://www.izop.ai/demo"
CTA_FILES = [
    "01_magi2_offer.png",
    "02_credits_offer.png",
    "03_starter_offer.png",
    "04_first_video_offer.png",
]

W, H = 595.28, 841.89
NAVY = HexColor("#08172e")
BLUE = HexColor("#335a79")
INK = HexColor("#17283a")
PAPER = HexColor("#f8fafb")
PANEL = HexColor("#eaf0f5")


def wrap(text, width, font, size):
    lines, current = [], ""
    for word in text.split():
        candidate = f"{current} {word}".strip()
        if current and stringWidth(candidate, font, size) > width:
            lines.append(current)
            current = word
        else:
            current = candidate
    if current:
        lines.append(current)
    return lines


def prompt_card(pdf, y, label, prompt):
    x, width, height = 42, W - 84, 100
    pdf.setFillColor(PANEL)
    pdf.roundRect(x, y, width, height, 9, fill=1, stroke=0)
    pdf.setFillColor(BLUE)
    pdf.setFont("Helvetica-Bold", 8.5)
    pdf.drawString(x + 15, y + height - 19, label)
    size = 9.1
    while size > 7.8 and len(wrap(prompt, width - 30, "Helvetica", size)) > 5:
        size -= 0.2
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica", size)
    for index, line in enumerate(wrap(prompt, width - 30, "Helvetica", size)):
        pdf.drawString(x + 15, y + height - 38 - index * 11.5, line)


pdf = canvas.Canvas(str(PDF), pagesize=(W, H))
pdf.setTitle("Moonlit Silver | Image and video prompts")
pdf.setAuthor("iZop AI")

parts = [
    "# Moonlit Silver",
    "",
    "Image pairs and prompts for four original animal jewellery videos. Video prompts are production drafts until a generated result is reviewed.",
    "",
]

for index, shot in enumerate(SHOTS):
    pdf.setFillColor(PAPER)
    pdf.rect(0, 0, W, H, fill=1, stroke=0)
    pdf.setFillColor(NAVY)
    pdf.setFont("Helvetica-Bold", 23)
    pdf.drawString(42, 801, "MOONLIT SILVER")
    pdf.setFillColor(BLUE)
    pdf.setFont("Helvetica", 11)
    pdf.drawString(42, 778, f"{shot['n']}  {shot['name'].title()}  |  {shot['piece']}")

    pair = VISUALS / f"{shot['n']}_{shot['name'].lower()}_pair.jpg"
    pdf.drawImage(str(pair), 42, 552, width=W - 84, height=193.5)
    prompt_card(pdf, 439, "FIRST IMAGE PROMPT", shot["first_prompt"])
    prompt_card(pdf, 326, "LAST IMAGE PROMPT", shot["last_prompt"])
    prompt_card(pdf, 213, "VIDEO PROMPT", VIDEO_PROMPTS[shot["n"]])

    cta = VISUALS / CTA_FILES[index]
    pdf.drawImage(str(cta), 42, 94, width=W - 84, height=95)
    pdf.linkURL(OFFER_URL, (42, 94, W - 42, 189), relative=0)
    pdf.setFont("Helvetica-Bold", 10)
    pdf.setFillColor(BLUE)
    pdf.drawString(42, 75, "Open the booking page: izop.ai/demo")
    pdf.linkURL(OFFER_URL, (42, 69, 250, 87), relative=0)
    pdf.showPage()

    parts.extend([
        f"## {shot['n']} {shot['name'].title()} | {shot['piece']}",
        "",
        f"![{shot['name'].title()} first and last frames](doc_visuals/{pair.name})",
        "",
        "**First image prompt**",
        "",
        shot["first_prompt"],
        "",
        "**Last image prompt**",
        "",
        shot["last_prompt"],
        "",
        "**Video prompt**",
        "",
        VIDEO_PROMPTS[shot["n"]],
        "",
        f"[![Limited-time iZop AI offer](doc_visuals/{CTA_FILES[index]})]({OFFER_URL})",
        "",
        f"[Open the booking page: izop.ai/demo]({OFFER_URL})",
        "",
    ])

pdf.save()
MARKDOWN.write_text("\n".join(parts), encoding="utf-8")
print(PDF)
print(MARKDOWN)
