import json, subprocess, sys, time, shutil
from pathlib import Path
B = Path(sys.argv[1]); FX = B / "fx"; OUT = B / "out"
DOCS = ["letter", "log_scan", "report"]
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "skills/research/evidence-ingest/scripts"))
import evidence_ingest as ei
res, timing = {}, {}

def run(name, fn):
    t = time.monotonic(); res[name] = fn(); timing[name] = round(time.monotonic() - t, 2)

def pypdf_m():
    from pypdf import PdfReader
    return {d: {str(i+1): (p.extract_text() or "") for i, p in enumerate(PdfReader(str(FX/f"{d}.pdf")).pages)} for d in DOCS}

def plumber_m():
    import pdfplumber
    out, tables = {}, {}
    for d in DOCS:
        with pdfplumber.open(str(FX/f"{d}.pdf")) as pdf:
            out[d] = {str(i+1): (p.extract_text() or "") for i, p in enumerate(pdf.pages)}
            tables[d] = {str(i+1): p.extract_tables() for i, p in enumerate(pdf.pages)}
    res["pdfplumber_tables"] = tables
    return out

def layout_m():
    out = {}
    for d in DOCS:
        n = int([l for l in subprocess.run(["pdfinfo", str(FX/f"{d}.pdf")], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages:")][0].split()[1])
        out[d] = {str(p): subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), str(FX/f"{d}.pdf"), "-"], capture_output=True, text=True).stdout for p in range(1, n+1)}
    return out

def host_ocr_m():
    """pdf-reading skill: pdffonts decides per document; no fonts -> pdf2image + pytesseract (REFERENCE.md)."""
    import pytesseract
    from pdf2image import convert_from_path
    from pypdf import PdfReader
    out, route = {}, {}
    for d in DOCS:
        fonts = subprocess.run(["pdffonts", str(FX/f"{d}.pdf")], capture_output=True, text=True).stdout.strip().splitlines()[2:]
        if fonts:
            route[d] = "text (pdffonts lists fonts)"
            out[d] = {str(i+1): (p.extract_text() or "") for i, p in enumerate(PdfReader(str(FX/f"{d}.pdf")).pages)}
        else:
            route[d] = "OCR (no fonts)"
            out[d] = {str(i+1): pytesseract.image_to_string(im) for i, im in enumerate(convert_from_path(str(FX/f"{d}.pdf")))}
    res["host_routes"] = route
    return out

def host_careful_m():
    """Careful use of the same skill: pdfplumber per page; OCR any page whose text layer is (nearly) empty."""
    import pdfplumber, pytesseract
    from pdf2image import convert_from_path
    out, route = {}, {}
    for d in DOCS:
        out[d] = {}
        with pdfplumber.open(str(FX/f"{d}.pdf")) as pdf:
            for i, p in enumerate(pdf.pages):
                t = p.extract_text() or ""
                if len("".join(t.split())) < 20:
                    im = convert_from_path(str(FX/f"{d}.pdf"), first_page=i+1, last_page=i+1)[0]
                    t = pytesseract.image_to_string(im)
                    route[f"{d}:{i+1}"] = "ocr"
                else:
                    route[f"{d}:{i+1}"] = "text"
                out[d][str(i+1)] = t
    res["host_careful_routes"] = route
    return out

def ei_m():
    recs = {}
    root = OUT / "ei"
    shutil.rmtree(root, ignore_errors=True)
    out = {}
    for d in DOCS:
        recs[d] = ei.ingest(FX/f"{d}.pdf", root/d, doc_id=d)
        e = ei.load_extraction(root/d)
        out[d] = {}
        for p in e["pages"]:
            n = p["page"]
            text = e["_texts"].get(n, "")
            sup = e["_supplements"].get(n)
            out[d][str(n)] = text + ("\n[OCR supplement]\n" + sup if sup else "")
    res["ei_coverage"] = {d: recs[d]["coverage"] for d in DOCS}
    res["ei_pages"] = {d: [{k: p[k] for k in ("page", "status", "method", "image_coverage", "ocr_mean_confidence", "warnings")} for p in recs[d]["pages"]] for d in DOCS}
    return out

for name, fn in [("pypdf", pypdf_m), ("pdfplumber", plumber_m), ("pdftotext_layout", layout_m), ("host_pdf_reading", host_ocr_m), ("host_careful", host_careful_m), ("evidence_ingest", ei_m)]:
    run(name, fn)
res["timing_s"] = timing
(OUT / "extractors.json").write_text(json.dumps(res, indent=1))
print(json.dumps(timing), json.dumps(res["host_routes"]))
