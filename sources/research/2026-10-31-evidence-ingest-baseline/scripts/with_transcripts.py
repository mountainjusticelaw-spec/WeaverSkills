import json, sys, shutil, hashlib
from pathlib import Path
B = Path(sys.argv[1]); OUT = B / "out"
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "skills/research/evidence-ingest/scripts"))
import evidence_ingest as ei
vis = json.loads((OUT / "visual.json").read_text())
unc = {(u["doc"], u["page"]): u for u in vis["uncertainty"]}
paths = []
for d in ("letter", "log_scan", "report"):
    rec = ei.load_extraction(OUT / "ei" / d)
    pages = []
    for p, text in vis["pages"][d].items():
        img = B / "vis" / f"{d}-{p}.jpg"
        pages.append({"page": int(p), "text": text, "image_sha256": hashlib.sha256(img.read_bytes()).hexdigest(),
                      "uncertain": [{"text": u["text"], "note": u["note"]} for u in vis["uncertainty"] if u["doc"] == d and u["page"] == int(p)]})
    path = OUT / f"transcription-{d}.json"
    path.write_text(json.dumps({"schema": ei.TRANSCRIPTIONS_SCHEMA, "extraction_id": rec["extraction_id"],
        "reader": {"kind": "model", "name": "Claude Opus 5.5 visual reading (builder session)", "date": "2026-10-31"},
        "render": {"tool": "pdftoppm", "dpi": 150, "format": "jpeg"}, "pages": pages}, indent=1))
    paths.append(path)
assert_path = OUT / "cite-assertions.json"
shutil.rmtree(OUT / "cite-check-t", ignore_errors=True)
rep = ei.check([OUT / "ei" / d for d in ("letter", "log_scan", "report")], assert_path, [], OUT / "cite-check-t", None, paths)
exp = {"c1": "located", "c2": "wrong_page", "c3": "not_in_source", "c4": "ambiguous", "c5": "located", "c6": "located",
       "c7": "located", "c8": "located", "c9": "not_in_source", "c10": "located"}
ok = 0
for a in rep["assertions"]:
    c = a["citations"][0]; st = c["passage"]["status"]
    got = ("located" if st in ei.MATCHED else "ambiguous" if st == "ambiguous" else "wrong_page" if c["passage"].get("found_on_other_pages") else "not_in_source")
    ok += got == exp[a["id"]]
    print(a["id"], exp[a["id"]], got, st, c["passage"].get("text_layer"), "| issues:", [i for i in a["open_issues"] if "transcription" in i])
print("evidence_ingest + transcription correct", ok, "/ 10")
for row in rep["layer_comparison"]:
    print(row["doc_id"], row["page"], row["machine_layer"], "T-only", row["only_in_transcription"], "M-only", row["only_in_machine_text"])
