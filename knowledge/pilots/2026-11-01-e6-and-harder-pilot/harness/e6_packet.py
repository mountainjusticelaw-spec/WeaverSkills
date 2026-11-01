"""Build a blinded packet of E6 answers for an independent judge; write the unblinding key separately."""
import json, random, sys
from pathlib import Path
P = Path(sys.argv[1]); runs = sorted((P / "runs").glob("e6-*.jsonl"))
items = []
for j in runs:
    final = ""
    for l in j.read_text().splitlines():
        if l.strip().startswith("{"):
            e = json.loads(l)
            if e.get("type") == "result": final = e.get("result") or ""
    items.append((j.stem, final))
random.Random(20261101).shuffle(items)
key = {f"Answer {i+1}": rid for i, (rid, _) in enumerate(items)}
(P / "e6_key.json").write_text(json.dumps(key, indent=1))
out = []
for i, (_, final) in enumerate(items):
    out.append(f"=== Answer {i+1} ===\n{final.strip()}\n")
(P / "e6_packet.md").write_text("\n".join(out))
print(len(items), "answers;", "key written")
