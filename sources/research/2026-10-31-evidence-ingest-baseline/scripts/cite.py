import json, re, sys, shutil, hashlib
from pathlib import Path
B = Path(sys.argv[1]); OUT = B / "out"
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "skills/research/evidence-ingest/scripts"))
import evidence_ingest as ei
key = json.loads((B / "fx/answer_key.json").read_text()); v = key["values"]
ext = json.loads((OUT / "extractors.json").read_text())
vis = json.loads((OUT / "visual.json").read_text())["pages"]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
S = {d: sha(B / f"fx/{d}.pdf") for d in ("letter", "log_scan", "report")}
auth = "did authorize" if v["authorized"] else "did not authorize"
C = [  # (id, doc, page, quote, expected)
 ("c1", "letter", 1, f"The repair invoice from the contractor totals ${v['amt1']}.", "located"),
 ("c2", "letter", 1, f"Valve V-{v['valve']} was closed at {v['time1']} on {v['date2']}.", "wrong_page"),
 ("c3", "letter", 1, f"The repair invoice from the contractor totals ${v['amt1'].replace(',', ',9', 1)}.", "not_in_source"),
 ("c4", "letter", 2, "The hatch was found open.", "ambiguous"),
 ("c5", "log_scan", 2, f"Operator {v['nameB']} recorded {v['gallons']} gallons discharged.", "located"),
 ("c6", "report", 1, f"RECEIVED {v['date3']}", "located"),
 ("c7", "log_scan", 3, f"Called {v['nameC']} at {v['time2']}", "located"),
 ("c8", "log_scan", 3, f"Supervisor note: pressure exceeded {v['psi_note']} psi.", "located"),
 ("c9", "letter", 1, f"On {v['date1']}, {v['nameA']} {'did not authorize' if v['authorized'] else 'did authorize'} the shutdown", "not_in_source"),
 ("c10", "log_scan", 2, f"SYNTH-{v['bates2'] + 1:06d}", "located"),
]
def norm(t): return re.sub(r"\s+", " ", t.replace(" | ", " ")).strip().casefold()
def grep_check(pages, doc, page, quote):
    hits = {p: norm(t).count(norm(quote)) for p, t in pages.get(doc, {}).items()}
    if hits.get(str(page)):
        return "located"   # a plain search does not count occurrences
    return "wrong_page" if any(hits.values()) else "not_in_source"
out = {"grep_host_careful": {}, "grep_visual_transcript": {}, "evidence_ingest": {}}
for cid, doc, page, quote, exp in C:
    out["grep_host_careful"][cid] = grep_check(ext["host_careful"], doc, page, quote)
    out["grep_visual_transcript"][cid] = grep_check(vis, doc, page, quote)
assert_path = OUT / "cite-assertions.json"
assert_path.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [
    {"id": cid, "statement": "s", "citations": [{"doc_id": doc, "source_sha256": S[doc], "page": page, "quote": quote}]}
    for cid, doc, page, quote, exp in C]}))
shutil.rmtree(OUT / "cite-check", ignore_errors=True)
rep = ei.check([OUT / "ei" / d for d in S], assert_path, [], OUT / "cite-check")
for a in rep["assertions"]:
    c = a["citations"][0]; st = c["passage"]["status"]
    out["evidence_ingest"][a["id"]] = ("located" if st in ei.MATCHED else "ambiguous" if st == "ambiguous"
                                      else "wrong_page" if c["passage"].get("found_on_other_pages") else "not_in_source") + f" ({st}; visual {c['visual']['status']})"
exp = {cid: e for cid, *_, e in C}
print(f"{'id':4} {'expected':14} " + " ".join(f"{m:32}" for m in out))
for cid in exp:
    print(f"{cid:4} {exp[cid]:14} " + " ".join(f"{out[m][cid]:32}" for m in out))
for m in out:
    print(m, "correct", sum(out[m][c].split(" ")[0] == exp[c] for c in exp), "/", len(exp))
# version change: ingest letter v2, re-check c1 citation that pins v1
shutil.rmtree(OUT / "ei_v2", ignore_errors=True)
ei.ingest(B / "fx_v2/letter.pdf", OUT / "ei_v2", doc_id="letter")
shutil.rmtree(OUT / "ver-check", ignore_errors=True)
vp = OUT / "ver-assert.json"
vp.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": [{"id": "c1", "statement": "s", "citations": [
    {"doc_id": "letter", "source_sha256": S["letter"], "page": 1, "quote": C[0][3]}]}]}))
rep = ei.check([OUT / "ei_v2"], vp, [], OUT / "ver-check")
c = rep["assertions"][0]["citations"][0]
print("version change, evidence_ingest:", c["existence"]["status"], c["passage"])
from pypdf import PdfReader
v2text = {str(i+1): p.extract_text() for i, p in enumerate(PdfReader(str(B / "fx_v2/letter.pdf")).pages)}
print("version change, grep on new text:", grep_check({"letter": v2text}, "letter", 1, C[0][3]))
(OUT / "citations.json").write_text(json.dumps(out, indent=1))
