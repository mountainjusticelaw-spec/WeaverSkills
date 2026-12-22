#!/usr/bin/env python3
"""LOCAL, matter-specific privilege screen for this repository (run on the firm's own machine only).

Wraps skill/georgia-criminal-defense/scripts/privilege_guard.py with the firm's client denylist and screens:
  * the current working tree, and
  * the tip of EVERY branch (local and origin/*), each exported with `git archive` into a private temp dir,
so content that exists only on another branch or the protected release-candidate branch is also screened.

Safeguards (fail closed):
  * the denylist, the allowlist, and the report directory must be OUTSIDE this repository and must not be tracked;
  * the denylist must be readable and non-empty;
  * nothing is uploaded anywhere; findings are written only to --report-dir (outside the repo);
  * stdout shows counts per target only — never the matched client terms.

Usage:
  python3 docs/acceptance/2026-10-30/phase2c/local_privilege_screen.py \
      --denylist ~/firm-private/gcde-denylist.txt --report-dir ~/firm-private/gcde-screen-$(date +%F) \
      [--allowlist ~/firm-private/gcde-allowlist.txt]
Exit: 0 every target clean · 1 findings in any target · 2 usage/safety error.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tarfile
import tempfile

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
GUARD = os.path.join(REPO, "skill", "georgia-criminal-defense", "scripts", "privilege_guard.py")


def inside_repo(path: str) -> bool:
    p = os.path.realpath(path)
    return p == REPO or p.startswith(REPO + os.sep)


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True, check=True).stdout


def guard(root: str, denylist: str, allowlist: str | None, report: str) -> int:
    cmd = [sys.executable, GUARD, root, "--denylist", denylist, "--report", report]
    if allowlist:
        cmd += ["--allowlist", allowlist]
    return subprocess.run(cmd, capture_output=True, text=True).returncode


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--denylist", required=True)
    ap.add_argument("--allowlist")
    ap.add_argument("--report-dir", required=True)
    a = ap.parse_args()
    for label, path in (("denylist", a.denylist), ("allowlist", a.allowlist), ("report-dir", a.report_dir)):
        if path and inside_repo(path):
            print(f"REFUSED: --{label} must be outside the repository ({REPO}).", file=sys.stderr)
            return 2
    if not os.path.isfile(a.denylist) or not any(l.strip() and not l.startswith("#") for l in open(a.denylist, encoding="utf-8")):
        print("REFUSED: denylist missing or empty — a pattern-only scan is not matter-specific screening.", file=sys.stderr)
        return 2
    os.makedirs(a.report_dir, exist_ok=True)
    os.chmod(a.report_dir, 0o700)
    refs = ["WORKTREE"] + [r for r in git("for-each-ref", "--format=%(refname:short)", "refs/heads", "refs/remotes").split()
                           if not r.endswith("/HEAD")]
    worst = 0
    for ref in refs:
        safe = ref.replace("/", "__")
        report = os.path.join(a.report_dir, f"screen-{safe}.md")
        if ref == "WORKTREE":
            rc = guard(REPO, a.denylist, a.allowlist, report)
            sha = "working tree"
        else:
            sha = git("rev-parse", ref).strip()
            with tempfile.TemporaryDirectory(prefix="gcde-screen-") as tmp:
                os.chmod(tmp, 0o700)
                tar = os.path.join(tmp, "t.tar")
                subprocess.run(["git", "-C", REPO, "archive", "--format=tar", "-o", tar, sha], check=True)
                with tarfile.open(tar) as tf:
                    tf.extractall(os.path.join(tmp, "x"), filter="data")
                os.unlink(tar)
                rc = guard(os.path.join(tmp, "x"), a.denylist, a.allowlist, report)
        status = {0: "CLEAN", 1: "FINDINGS (see private report)", 3: "NOT SCREENED"}.get(rc, f"ERROR rc={rc}")
        print(f"{ref:55} {sha[:12]:12} {status}")
        worst = max(worst, 1 if rc else 0)
    print(f"Reports (contain matched terms — keep private): {os.path.realpath(a.report_dir)}")
    return worst


if __name__ == "__main__":
    sys.exit(main())
