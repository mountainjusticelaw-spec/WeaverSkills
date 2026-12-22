"""Cross-check every Dropbox reference in the three ingested records against
metadata retrieved from Dropbox (source_metadata_batch1/2.json).

Checks: each ledger row's file ID, path, filename, size and full content_hash
equal the retrieved metadata; every file ID and full 64-hex hash quoted in the
register and memo resolves to a retrieved metadata record with the same hash.
Prints a report and exits non-zero on any mismatch. Does not modify files.
"""
import csv, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIB = HERE / "library_files"
meta = []
for name in ("source_metadata_batch1.json", "source_metadata_batch2.json"):
    meta += json.loads((HERE / name).read_text())
by_id = {m["id"]: m for m in meta}
by_hash = {m["content_hash"]: m for m in meta}
problems, checked = [], 0

ledger = LIB / "CRIMINAL_PrimarySourceVerification_Ledger_2026-10-30_v01.csv"
rows = list(csv.DictReader(ledger.open(newline="", encoding="utf-8")))
for r in rows:
    m = by_id.get(r["dropbox_file_id"])
    if not m:
        problems.append(f"{r['doc_id']}: file id {r['dropbox_file_id']!r} not in retrieved metadata")
        continue
    for col, key in (("dropbox_path", "path_display"), ("filename", "name"),
                     ("content_hash", "content_hash")):
        if r[col] != m[key]:
            problems.append(f"{r['doc_id']}: {col} {r[col]!r} != Dropbox {m[key]!r}")
    if int(r["size_bytes"]) != int(m["size"]):
        problems.append(f"{r['doc_id']}: size {r['size_bytes']} != Dropbox {m['size']}")
    checked += 1
print(f"ledger rows checked: {checked}/{len(rows)}")

for name in ("CRIMINAL_CourtRulesLocalOrders_Register_2026-10-30_v01.md",
             "CRIMINAL_Subjects1-4_ResearchMemo_2026-10-30_v01.md"):
    text = (LIB / name).read_text(encoding="utf-8")
    ids = set(re.findall(r"id:[A-Za-z0-9_-]{16,}", text))
    hashes = set(re.findall(r"\b[0-9a-f]{64}\b", text))
    for i in sorted(ids):
        if i not in by_id:
            problems.append(f"{name}: file id {i} not in retrieved metadata")
    for h in sorted(hashes):
        if h not in by_hash:
            problems.append(f"{name}: hash {h} not in retrieved metadata")
    # each quoted id that appears on the same line as a hash must pair with that hash
    for line in text.splitlines():
        li = re.findall(r"id:[A-Za-z0-9_-]{16,}", line)
        lh = re.findall(r"\b[0-9a-f]{64}\b", line)
        if len(li) == 1 and len(lh) == 1 and li[0] in by_id and by_id[li[0]]["content_hash"] != lh[0]:
            problems.append(f"{name}: id {li[0]} paired with wrong hash {lh[0][:12]}")
    print(f"{name}: {len(ids)} file ids, {len(hashes)} full hashes referenced")

print(f"metadata records retrieved: {len(meta)}")
if problems:
    print("DISCREPANCIES:"); [print("  " + p) for p in problems]; sys.exit(1)
print("RESULT: all references match retrieved Dropbox metadata")
