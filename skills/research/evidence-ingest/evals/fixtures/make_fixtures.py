"""Regenerate the synthetic PDF fixtures for evidence-ingest tests.

Every fixture is fictional. No client, matter, or real-person data.

The committed PDFs are the test inputs; this script records how they were
made. Regenerating them with a different reportlab, Pillow, or font version
can change their bytes and therefore their SHA-256 values, which the tests
read from the files themselves rather than hard-coding.

Dev-only dependencies (not needed to run the skill or its tests):
    reportlab (tested 5.0.1), Pillow (tested 12.3.0), DejaVu Sans TTF.

Run:
    python3 -B evals/fixtures/make_fixtures.py
"""
from __future__ import annotations

import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
pdfmetrics.registerFont(TTFont("DejaVu", FONT))
WIDTH, HEIGHT = letter

BANNER = "SYNTHETIC TEST RECORD - FICTIONAL - NOT REAL DATA"

MEMO_V1 = [
    [
        BANNER,
        "Harbor Street Pump Station - Inspection Memo",
        "Prepared 12 March 2025 by inspector R. Vale (fictional).",
        "",
        "The north pump was inspected at 09:40 and found running within normal pressure.",
        "The south pump was not inspected because the access hatch was locked.",
        "",
        "The ﬁlter housing showed minor corrosion that needs routine mainte-",
        "nance before the summer season.",
    ],
    [
        BANNER,
        "Follow-up actions",
        "1. Replace the south hatch lock by 30 April 2025.",
        "2. Schedule a re-inspection of the south pump.",
        "",
        "No leaks were observed at either pump.",
    ],
    [
        BANNER,
        "Sign-off",
        "This memo reflects observations made on the date above only.",
    ],
]

MEMO_V2 = [list(page) for page in MEMO_V1]
MEMO_V2[0][5] = "The south pump was inspected at 10:15 after the hatch was opened."


def text_page(c: canvas.Canvas, lines: list[str], bates: str) -> None:
    c.setFont("DejaVu", 11)
    y = HEIGHT - 72
    for line in lines:
        if line:
            c.drawString(72, y, line)
        y -= 18
    c.setFont("DejaVu", 9)
    c.drawRightString(WIDTH - 54, 36, bates)
    c.showPage()


def image_page(c: canvas.Canvas, lines: list[str]) -> None:
    """A page that is only a raster image (simulates a scan)."""
    dpi = 200
    img = Image.new("L", (int(8.5 * dpi), int(11 * dpi)), 255)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 40)
    y = 160
    for line in lines:
        if line:
            draw.text((160, y), line, fill=0, font=font)
        y += 70
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    buf.seek(0)
    c.drawImage(ImageReader(buf), 0, 0, WIDTH, HEIGHT)
    c.showPage()


def blank_image_page(c: canvas.Canvas) -> None:
    """An image-only page with no legible text (OCR should find nothing)."""
    img = Image.new("L", (850, 1100), 255)
    draw = ImageDraw.Draw(img)
    draw.rectangle((200, 300, 650, 700), fill=225)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    buf.seek(0)
    c.drawImage(ImageReader(buf), 0, 0, WIDTH, HEIGHT)
    c.showPage()


def memo(path: Path, pages: list[list[str]], first_bates: int) -> None:
    c = canvas.Canvas(str(path), pagesize=letter, invariant=1)
    for index, lines in enumerate(pages):
        text_page(c, lines, f"SYNTH-{first_bates + index:06d}")
    c.save()


def mixed(path: Path) -> None:
    c = canvas.Canvas(str(path), pagesize=letter, invariant=1)
    text_page(c, [BANNER, "Maintenance Log - page 1 (native text)",
                  "Valve V-12 was closed at 14:05 for maintenance."], "SYNTH-000101")
    image_page(c, ["SYNTHETIC TEST RECORD - FICTIONAL", "Technician note (scanned page)",
                   "Pressure gauge G-3 read 42 psi after restart.",
                   "The bypass line remained isolated.", "", "", "", "", "", "", "", "", "", "",
                   "", "", "", "", "", "", "", "", "", "", "SYNTH-000102"])
    blank_image_page(c)
    c.save()


if __name__ == "__main__":
    memo(HERE / "memo_v1.pdf", MEMO_V1, 1)
    memo(HERE / "memo_v2.pdf", MEMO_V2, 1)
    mixed(HERE / "mixed_scan.pdf")
    for name in ("memo_v1.pdf", "memo_v2.pdf", "mixed_scan.pdf"):
        print(name, (HERE / name).stat().st_size)
