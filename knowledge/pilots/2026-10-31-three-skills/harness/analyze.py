import json, sys
from pathlib import Path
def analyze(path):
    events = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip().startswith("{")]
    steps, result = [], {}
    for e in events:
        if e.get("type") == "assistant":
            for c in e["message"].get("content", []):
                if c.get("type") == "tool_use":
                    n, i = c["name"], c.get("input", {})
                    if n == "Skill": steps.append(f"SKILL:{i.get('skill') or i.get('command') or i}")
                    elif n == "Bash": steps.append(f"BASH:{i.get('command','')[:90]}")
                    elif n in ("Edit", "Write"): steps.append(f"{n.upper()}:{Path(i.get('file_path','')).name}")
                    else: steps.append(n)
        if e.get("type") == "user":
            for c in (e.get("message", {}).get("content") or []):
                if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("is_error"):
                    steps.append("  ↳tool error: " + str(c.get("content"))[:80])
        if e.get("type") == "result": result = e
        if e.get("type") == "system" and e.get("subtype") == "init":
            skills = e.get("skills") or e.get("slash_commands") or []
            steps.append(f"INIT: project skills visible: {[s for s in skills if s in ('verification-before-completion','systematic-debugging','idea-assessment')]}")
    return steps, result
for p in sys.argv[1:]:
    steps, r = analyze(p)
    print(f"===== {Path(p).stem}  turns={r.get('num_turns')} cost=${r.get('total_cost_usd')} models={list((r.get('modelUsage') or {}).keys())} subtype={r.get('subtype')}")
    for s in steps: print("  ", s)
    print("  FINAL:", (r.get("result") or "")[:1500].replace("\n", "\n         "))
