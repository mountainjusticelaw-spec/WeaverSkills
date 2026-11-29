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


def stamp_scan(path: Path) -> None:
    """Native-text production stamp (over 20 characters) on top of a scanned body.

    Version 0.1.0 treated this page as native text and never OCR'd the body.
    """
    dpi = 200
    img = Image.new("L", (int(8.5 * dpi), int(11 * dpi)), 255)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(FONT, 44)
    draw.text((160, 400), "The operator signed the logbook at 3:15 PM.", fill=0, font=font)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    buf.seek(0)
    c = canvas.Canvas(str(path), pagesize=letter, invariant=1)
    c.drawImage(ImageReader(buf), 0, 0, WIDTH, HEIGHT)
    c.setFont("DejaVu", 9)
    c.drawString(54, 36, "CONFIDENTIAL - SYNTHETIC PRODUCTION STAMP")
    c.drawRightString(WIDTH - 54, 36, "SYNTH-000777")
    c.showPage()
    c.save()


# --------------------------------------------------------------------------- geometry fixture
#
# Each page is one raster image laid out in *display space* (what a viewer shows after
# /Rotate is applied, cropped to the CropBox). Word positions are known in image pixels,
# so the expected display-space box of every word, in points, is known independently of
# the code under test. The PDF placement (rotation, crop box, nonzero origins) is applied
# here with explicit affine transforms; the expected PDF user-space boxes are computed from
# that placement, not from the conversion code in scripts/evidence_ingest.py.

GEO_DPI = 200
GEO_FONT_PX = 44
GEO_PAGES = [
    {   # page 1: upright, two columns, a repeated sentence, a two-line passage
        "rotate": 0, "mediabox": [0, 0, 612, 792], "cropbox": [0, 0, 612, 792],
        "lines": [
            (140, 330, "Alpha valve opened at noon."), (980, 330, "Alpha valve opened at noon."),
            (140, 400, "Bravo gauge read normal."), (980, 400, "Charlie line stayed shut."),
            (140, 470, "Delta tank was drained."), (980, 470, "Echo door was locked."),
        ],
    },
    {   # page 2: /Rotate 90 with an offset crop box inside a larger media box
        "rotate": 90, "mediabox": [0, 0, 700, 900], "cropbox": [40, 30, 652, 822],
        "lines": [(200, 300, "Foxtrot pump restarted at dawn.")],
    },
    {   # page 3: nonzero media-box origin and a smaller crop box
        "rotate": 0, "mediabox": [100, 200, 712, 992], "cropbox": [150, 250, 662, 942],
        "lines": [(160, 300, "Golf report filed late.")],
    },
]


def _display_size(spec: dict) -> tuple[float, float]:
    x0, y0, x1, y1 = spec["cropbox"]
    w, h = x1 - x0, y1 - y0
    return (h, w) if spec["rotate"] in (90, 270) else (w, h)


def _display_to_user(spec: dict, x: float, y: float) -> tuple[float, float]:
    """Display point (origin top-left, y down) to PDF user space for this fixture's placement."""
    cx0, cy0, cx1, cy1 = spec["cropbox"]
    if spec["rotate"] == 0:
        return cx0 + x, cy1 - y
    if spec["rotate"] == 90:
        return cx0 + y, cy0 + x
    raise ValueError("fixture supports rotate 0 and 90 only")


def geometry(path: Path, expected_path: Path) -> None:
    import json

    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject

    font = ImageFont.truetype(FONT, GEO_FONT_PX)
    raw = io.BytesIO()
    big = max(max(s["mediabox"][2], s["mediabox"][3]) for s in GEO_PAGES)
    c = canvas.Canvas(raw, pagesize=(big, big), invariant=1)
    expected = {"dpi_of_source_images": GEO_DPI, "font_px": GEO_FONT_PX, "pages": []}
    for number, spec in enumerate(GEO_PAGES, start=1):
        dw, dh = _display_size(spec)
        wpx, hpx = round(dw * GEO_DPI / 72), round(dh * GEO_DPI / 72)
        sx, sy = dw / wpx, dh / hpx
        img = Image.new("L", (wpx, hpx), 255)
        draw = ImageDraw.Draw(img)
        words = []
        for (lx, ly, text) in spec["lines"]:
            x = lx
            for word in text.split(" "):
                l, t, r, b = draw.textbbox((x, ly), word, font=font)
                draw.text((x, ly), word, fill=0, font=font)
                disp = [round(l * sx, 2), round(t * sy, 2), round(r * sx, 2), round(b * sy, 2)]
                ux0, uy0 = _display_to_user(spec, disp[0], disp[1])
                ux1, uy1 = _display_to_user(spec, disp[2], disp[3])
                user = [round(min(ux0, ux1), 2), round(min(uy0, uy1), 2), round(max(ux0, ux1), 2), round(max(uy0, uy1), 2)]
                words.append({"text": word, "line": text, "box_display_pt": disp, "box_user_pt": user})
                x += draw.textlength(word + " ", font=font)
        buf = io.BytesIO()
        img.save(buf, format="PNG", optimize=True)
        buf.seek(0)
        cx0, cy0, _, _ = spec["cropbox"]
        c.saveState()
        if spec["rotate"] == 0:
            c.drawImage(ImageReader(buf), cx0, cy0, dw, dh)
        else:  # rotate 90: display x -> user +Y, display y (down) -> user +X
            c.transform(0, 1, -1, 0, cx0 + dh, cy0)
            c.drawImage(ImageReader(buf), 0, 0, dw, dh)
        c.restoreState()
        c.showPage()
        expected["pages"].append({"page": number, "rotate": spec["rotate"], "mediabox": spec["mediabox"],
                                  "cropbox": spec["cropbox"], "display_size_pt": [dw, dh], "words": words})
    c.save()
    raw.seek(0)
    reader = PdfReader(raw)
    writer = PdfWriter()
    for spec, page in zip(GEO_PAGES, reader.pages):
        page.mediabox = RectangleObject(spec["mediabox"])
        page.cropbox = RectangleObject(spec["cropbox"])
        if spec["rotate"]:
            page.rotate(spec["rotate"])
        writer.add_page(page)
    writer.add_metadata({"/Producer": "evidence-ingest make_fixtures.py"})
    with path.open("wb") as handle:
        writer.write(handle)
    expected_path.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    memo(HERE / "memo_v1.pdf", MEMO_V1, 1)
    memo(HERE / "memo_v2.pdf", MEMO_V2, 1)
    mixed(HERE / "mixed_scan.pdf")
    stamp_scan(HERE / "stamp_scan.pdf")
    geometry(HERE / "geometry.pdf", HERE / "geometry_expected.json")
    for name in ("memo_v1.pdf", "memo_v2.pdf", "mixed_scan.pdf", "stamp_scan.pdf", "geometry.pdf"):
        print(name, (HERE / name).stat().st_size)
