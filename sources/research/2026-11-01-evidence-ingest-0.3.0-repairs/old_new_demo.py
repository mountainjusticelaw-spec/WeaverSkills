"""Old-code/new-code demonstration of memo failures R1-R5 on synthetic fixtures.

usage: python -B -I old_new_demo.py <research-dir-containing-evidence-ingest-and-evidence-ingest-legal>
Prints one JSON line per scenario. Uses only fields both 0.2.0 and 0.3.0 emit, plus review_binding
when the code under test provides it (0.3.0), because that is how a reviewer binds a review there.
"""
import contextlib, hashlib, io, json, os, shutil, sys, tempfile, time
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT / "evidence-ingest" / "scripts"))
sys.path.insert(0, str(ROOT / "evidence-ingest-legal" / "scripts"))
import evidence_ingest as ei  # noqa: E402
import legal_gate as lg  # noqa: E402

FIX = ROOT / "evidence-ingest" / "evals" / "fixtures" / "memo_v1.pdf"
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()
tmp = Path(tempfile.mkdtemp(prefix="demo-"))
rec = ei.ingest(FIX, tmp / "v1", doc_id="memo")
SHA = rec["source"]["sha256"]
n = [0]


def check(assertions):
    n[0] += 1
    a = tmp / f"a{n[0]}.json"
    a.write_text(json.dumps({"schema": ei.ASSERTIONS_SCHEMA, "assertions": assertions}))
    ei.check([tmp / "v1"], a, [], tmp / f"c{n[0]}")
    return tmp / f"c{n[0]}" / "check.json"


def gate(path):
    try:
        return lg.gate(path, [tmp / "v1"], prefixes=["SYNTH"])
    except lg.GateError as exc:
        return {"error": str(exc)}


def cite(page, quote, occ=None, doc="memo"):
    c = {"doc_id": doc, "source_sha256": SHA, "page": page, "quote": quote}
    if occ:
        c["occurrence"] = occ
    return c


def current_review(c):
    """The review a reviewer could record for this citation with this version of the code."""
    first = json.loads(check([{"id": "A", "statement": "s", "citations": [c]}]).read_text())
    res = first["assertions"][0]["citations"][0]
    if "review_binding" in res:          # 0.3.0: None when nothing was located (e.g. doc_id_mismatch)
        return {"support": "supported", "reviewer": "Synthetic Reviewer", "bound_to": res["review_binding"] or {}}
    bound = {"statement_sha256": sha("s"), "quote_sha256": sha(c["quote"]),
                                          "source_sha256": SHA, "page": c["page"],
                                          "passage_sha256": res["passage"]["passage_binding_sha256"]}
    return {"support": "supported", "reviewer": "Synthetic Reviewer", "bound_to": bound}


def emit(name, **fields):
    print(json.dumps({"version": lg.VERSION, "scenario": name, **fields}))


# R1: review recorded for occurrence 1 reused after the citation moves to occurrence 2 (same words).
rv = current_review(cite(1, "pump was", 1))
ok = gate(check([{"id": "A", "statement": "s", "citations": [dict(cite(1, "pump was", 1), review=rv)]}]))
moved = gate(check([{"id": "A", "statement": "s", "citations": [dict(cite(1, "pump was", 2), review=rv)]}]))
emit("R1 review reused at another occurrence", control_ready=ok["citations"][0]["quotation_ready"],
     moved_ready=moved["citations"][0]["quotation_ready"])

# R2: stored original replaced after a valid check; only the gate runs again.
q = "No leaks were observed at either pump."
path = check([{"id": "A", "statement": "s", "citations": [dict(cite(2, q), review=current_review(cite(2, q)))]}])
before = gate(path)["citations"][0]["quotation_ready"]
stored = tmp / "v1" / rec["source"]["stored_copy"]
os.chmod(stored, 0o644)
original = stored.read_bytes()
stored.write_bytes(b"%PDF-1.7 replaced after the check")
after = gate(path)
emit("R2 stored original replaced after check", before_ready=before,
     after=after.get("error") or after["citations"][0]["quotation_ready"])
stored.write_bytes(original)

# R3: wrong document label on a correct hash.
g = gate(check([{"id": "A", "statement": "s", "citations": [dict(cite(2, q, doc="unrelated-document"),
                                                                  review=current_review(cite(2, q, doc="unrelated-document")))]}]))
row = g["citations"][0]
emit("R3 wrong doc_id label", ready=row["quotation_ready"], pin=row["pin"])

# R4: uncited assertion only; CLI exit code.
path = check([{"id": "U1", "statement": "an uncited claim", "citations": []}])
with contextlib.redirect_stdout(io.StringIO()):
    code = lg.main(["gate", "--check", str(path), "--extraction", str(tmp / "v1"), "--prefix", "SYNTH",
                    "--out", str(tmp / "gate-r4")])
emit("R4 uncited-only report", exit_code=code,
     gate_rows=len(json.loads((tmp / "gate-r4" / "gate.json").read_text())["citations"]))

# R5: leader exits at once; its child keeps the captured pipes open. Timeout 1 s.
code = "import subprocess, sys; subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])"
start = time.monotonic()
try:
    ei.run_bounded([sys.executable, "-c", code], 1, [])
except ei.ToolTimeout:
    pass
emit("R5 exited leader, child holds pipes", elapsed_s=round(time.monotonic() - start, 1))
shutil.rmtree(tmp, ignore_errors=True)
