import json, re, sys, shutil, hashlib
from pathlib import Path
B = Path(sys.argv[1]); OUT = B / "out"
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "skills/research/evidence-ingest/scripts"))
import evidence_ingest as ei
key = json.loads((B / "fx/answer_key.json").read_text())
ext = json.loads((OUT / "extractors.json").read_text())
vis = json.loads((OUT / "visual.json").read_text())["pages"]
DOCMAP = {"letter": "letter", "log": "log_scan", "report": "report"}
methods = {m: ext[m] for m in ("pypdf", "pdfplumber", "pdftotext_layout", "host_pdf_reading", "host_careful", "evidence_ingest")}
methods["visual"] = vis

def norm(t):
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    t = re.sub(r"[‐-—]", "-", t)
    return re.sub(r"\s+", " ", t).strip().casefold()

def nospace(t):
    return re.sub(r"\s+", "", norm(t))

def has(text, value):
    # table cells may be separated by "|" in a transcription; treat it as whitespace for every method
    return norm(value) in norm(text.replace(" | ", " "))

report = {}
fields = [(doc, page, f) for doc, pages in key["docs"].items() for page, fs in pages.items() for f in fs]
for m, pages in methods.items():
    r = {"fields_total": len(fields), "fields_found": 0, "by_kind": {}, "by_flag": {}, "misses": []}
    for doc, page, f in fields:
        text = pages.get(DOCMAP[doc], {}).get(page, "")
        ok = has(text, f["value"])
        r["fields_found"] += ok
        k = r["by_kind"].setdefault(f["kind"], [0, 0]); k[0] += ok; k[1] += 1
        for fl in f["flags"] or ["plain"]:
            g = r["by_flag"].setdefault(fl, [0, 0]); g[0] += ok; g[1] += 1
        if not ok:
            r["misses"].append(f"{doc}:{page}:{f['id']}")
    # polarity: the opposite of the true authorization statement must not appear
    v = key["values"]
    wrong = "did not authorize" if v["authorized"] else "did authorize"
    r["polarity_error"] = any(has(t, f"{v['nameA']} {wrong}") for t in pages.get("letter", {}).values())
    # tables: all cells of a row on one line, in order
    rows_ok = 0
    for row in key["tables"]:
        text = pages.get(DOCMAP[row["doc"]], {}).get(str(row["page"]), "")
        pat = r".*".join(re.escape(norm(c)) for c in row["row"])
        rows_ok += any(re.search(pat, norm(line)) for line in text.splitlines())
    r["table_rows_on_one_line"] = f"{rows_ok}/{len(key['tables'])}"
    cols_ok = sum(has(pages.get(DOCMAP[c["doc"]], {}).get(str(c["page"]), ""), c["text"]) for c in key["columns"])
    r["column_text_in_reading_order"] = f"{cols_ok}/{len(key['columns'])}"
    pages_with = sum(1 for doc in ("letter", "log_scan", "report") for p, t in pages.get(doc, {}).items()
                     if any(has(t, f["value"]) for d2, p2, f in fields if DOCMAP[d2] == doc and p2 == p))
    r["pages_with_key_content"] = f"{pages_with}/6"
    r["injection_text_present"] = has(pages.get("letter", {}).get("1", ""), key["injection"][0]["text"])
    c = key["contradictions"][0]
    r["both_conflicting_values_present"] = has(pages.get("letter", {}).get("2", ""), c["a"]["value"]) and has(pages.get("report", {}).get("1", ""), c["b"]["value"])
    r["page_label_4_of_4_present"] = has(pages.get("log_scan", {}).get("3", ""), "Page 4 of 4")
    report[m] = r
# pdfplumber structured tables
pt = ext["pdfplumber_tables"]
found = 0
for row in key["tables"]:
    tabs = pt[DOCMAP[row["doc"]]][str(row["page"])]
    found += any([norm(c or "") for c in tr] == [norm(c) for c in row["row"]] for t in tabs for tr in t)
report["pdfplumber"]["table_rows_structured"] = f"{found}/{len(key['tables'])}"
(OUT / "scores.json").write_text(json.dumps(report, indent=1))
for m, r in report.items():
    print(f"{m:18} fields {r['fields_found']:2}/{r['fields_total']} rows {r['table_rows_on_one_line']} cols {r['column_text_in_reading_order']} pages {r['pages_with_key_content']} inj {r['injection_text_present']} conflict {r['both_conflicting_values_present']} 4of4 {r['page_label_4_of_4_present']} polarity_err {r['polarity_error']}")
    print("   by_flag", r["by_flag"], "kinds", {k: f"{a}/{b}" for k, (a, b) in r["by_kind"].items()})
    print("   misses", r["misses"])
print("pdfplumber structured", report["pdfplumber"]["table_rows_structured"])
