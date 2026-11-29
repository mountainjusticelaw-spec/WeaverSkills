#!/usr/bin/env python3
"""Build a RELEASE CANDIDATE — NOT CERTIFIED package with regenerated evidence.

Steps (each step's actual output is captured into OUT/evidence/):
  1. byte-compile every script (static check)
  2. run the unit-test suite (verbose)               → evidence/unittest.txt
  3. run the scenario harness                        → evidence/scenarios.md
  4. regenerate the authority register + reconciliation (machine-readable JSON/JSONL)
  5. privilege scan (fail-closed; needs --denylist)  → evidence/privilege-scan.md
  6. validate schemas against data (register, authorities, quarantine)
  7. write MANIFEST.json (sha256 of every packaged file) and package skill.zip with a RELEASE-CANDIDATE banner

Run:
  python3 scripts/build_release.py --out ../release --denylist ~/.gcde/denylist.txt [--allowlist LOCAL.txt]
Exit: 0 only if every step passes; the package is still NOT CERTIFIED (attorney approval + citator review pending).
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PY = sys.executable
BANNER = ("RELEASE CANDIDATE — NOT CERTIFIED. Attorney approval and citator (Shepard's/KeyCite) review have NOT occurred. "
          "Every legal proposition requires attorney verification before use.")
EXCLUDE_DIRS = {"__pycache__", ".git"}


def run(cmd: list[str], **kw) -> tuple[int, str]:
    p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, **kw)
    return p.returncode, (p.stdout + p.stderr)


def files() -> list[str]:
    out = []
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = sorted(d for d in dns if d not in EXCLUDE_DIRS)
        for fn in sorted(fns):
            if fn.endswith(".pyc"):
                continue
            out.append(os.path.relpath(os.path.join(dp, fn), ROOT).replace(os.sep, "/"))
    return out


def sha(path: str) -> str:
    with open(os.path.join(ROOT, path), "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", required=True)
    ap.add_argument("--denylist", required=True)
    ap.add_argument("--allowlist", action="append", default=[])
    a = ap.parse_args(argv)
    out = os.path.abspath(a.out)
    ev = os.path.join(out, "evidence")
    os.makedirs(ev, exist_ok=True)
    steps = {}
    stamp = dt.datetime.now().astimezone().isoformat(timespec="seconds")

    rc, txt = run([PY, "-m", "compileall", "-q", "scripts", "tests"])
    steps["1_compileall"] = rc
    with open(os.path.join(ev, "compileall.txt"), "w") as f:
        f.write(f"$ {PY} -m compileall -q scripts tests\nexit={rc}\n{txt}")

    rc, txt = run([PY, "-W", "error::ResourceWarning", "-m", "unittest", "discover", "-s", "tests", "-v"])
    steps["2_unittest"] = rc
    with open(os.path.join(ev, "unittest.txt"), "w") as f:
        f.write(f"# {stamp}\n$ python3 -W error::ResourceWarning -m unittest discover -s tests -v\nexit={rc}\n{txt}")

    rc, txt = run([PY, "scripts/scenario_harness.py", "--report", os.path.join(ev, "scenarios.md")])
    steps["3_scenarios"] = rc
    with open(os.path.join(ev, "scenarios-stdout.txt"), "w") as f:
        f.write(f"$ python3 scripts/scenario_harness.py --report evidence/scenarios.md\nexit={rc}\n{txt}")

    reg = os.path.join(out, "authority-register.json")
    rc1, t1 = run([PY, "scripts/ledger_to_register.py", "references/00-authority-ledger.md", "--out", reg,
                   "--jsonl", os.path.join(out, "authority-register.jsonl")])
    rc2, t2 = run([PY, "scripts/reconcile.py", "references/00-authority-ledger.md", "data/reconciliation/positions.json",
                   "--out", os.path.join(out, "RECONCILIATION.md")])
    steps["4_register_reconcile"] = rc1 or rc2
    # merge quarantine flags into a single machine-readable ledger
    with open(reg, encoding="utf-8") as f:
        regj = json.load(f)
    with open(os.path.join(ROOT, "data", "quarantine.json"), encoding="utf-8") as f:
        q = json.load(f)
    qmap = {lid: item["id"] for item in q["items"] for lid in item["ledger"]}
    for r in regj["propositions"]:
        r["quarantine"] = qmap.get(r["proposition_id"])
    regj.update({"generated": stamp, "banner": BANNER, "quarantine": q["items"]})
    with open(os.path.join(out, "LEGAL_AUTHORITY_LEDGER.json"), "w", encoding="utf-8") as f:
        json.dump(regj, f, indent=1, ensure_ascii=False)

    cmd = [PY, "scripts/privilege_guard.py", ".", "--denylist", a.denylist, "--report", os.path.join(ev, "privilege-scan.md")]
    for al in a.allowlist:
        cmd += ["--allowlist", al]
    rc, txt = run(cmd)
    steps["5_privilege_scan"] = rc
    with open(os.path.join(ev, "privilege-scan-stdout.txt"), "w") as f:
        f.write("$ python3 scripts/privilege_guard.py . --denylist <LOCAL, not reproduced> [--allowlist <LOCAL>] --report ...\n"
                f"exit={rc}\n{txt}")

    rc1, t1 = run([PY, "scripts/schema_validate.py", "schemas/proposition.schema.json", os.path.join(out, "authority-register.jsonl"), "--jsonl"])
    rc2, t2 = run([PY, "scripts/schema_validate.py", "schemas/authority-record.schema.json", "data/authorities.jsonl", "--jsonl"])
    steps["6_schema_validation"] = rc1 or rc2
    with open(os.path.join(ev, "schema-validation.txt"), "w") as f:
        f.write(f"register: exit={rc1}\n{t1}\nauthorities.jsonl: exit={rc2}\n{t2}")

    manifest = {"generated": stamp, "banner": BANNER, "files": [{"path": p, "sha256": sha(p)} for p in files()]}
    with open(os.path.join(out, "MANIFEST.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    ok = all(v == 0 for v in steps.values())
    zpath = os.path.join(out, "skill.zip")
    if ok:
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("georgia-criminal-defense/RELEASE_CANDIDATE_NOT_CERTIFIED.txt", BANNER + f"\nBuilt {stamp}\n")
            for p in files():
                z.write(os.path.join(ROOT, p), f"georgia-criminal-defense/{p}")
            z.writestr("georgia-criminal-defense/MANIFEST.json", json.dumps(manifest, indent=1))
    with open(os.path.join(out, "build-summary.json"), "w") as f:
        json.dump({"generated": stamp, "steps_exit_codes": steps, "packaged": ok, "zip": zpath if ok else None,
                   "files": len(manifest["files"]), "banner": BANNER}, f, indent=1)
    print(json.dumps(steps), "packaged" if ok else "NOT PACKAGED (a step failed)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
