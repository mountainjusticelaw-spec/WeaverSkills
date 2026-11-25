#!/usr/bin/env python3
"""Pre-export privilege / secret gate for the GitHub package (stdlib only). FAILS CLOSED.

Blocks export (exit 1) when any file contains:
  * a term from a LOCAL denylist (client names, matter numbers) — the denylist is never committed;
    pass --denylist or env GCDE_DENYLIST. Without a denylist the gate exits 3 (not screened) unless
    --allow-no-denylist is given, in which case the run is reported as NOT CLIENT-SCREENED;
  * trial-court docket shapes (superior/state court CR/CV numbers, county-prefixed numbers, R-series
    numbers — see PATTERNS["docket"]) unless the exact string is allowlisted (public opinions only);
  * SSNs (dashed or spaced), phone numbers (separated or bare 10-digit), e-mail addresses;
  * credentials (GitHub, OpenAI/Anthropic-style sk-, Stripe, Slack, AWS, Google, private keys);
  * upper-case privilege banners (attorney-client / work-product / privileged-and-confidential headers);
    lower/mixed-case doctrinal prose about privilege is not a banner.
Every file is scanned — no self-exemption. Binary/office files (.docx .pdf .xlsx .zip images …) cannot be
text-screened here and are BLOCKED unless their exact relative path is allowlisted with prefix "binary:".

Run:
  python3 scripts/privilege_guard.py ROOT --denylist ~/.gcde/denylist.txt [--allowlist LOCAL.txt] [--report out.md]
Exit: 0 clean · 1 findings (export blocked) · 2 usage error · 3 no denylist (not screened)
"""
from __future__ import annotations

import argparse
import os
import re
import sys

PATTERNS = {
    "docket": re.compile(
        r"\b(?:\d{4}SU(?:CR|CV)\d{3,}|SU(?:CR|CV)\d{6,}|\d{2,4}-?CR-?\d{2,6}|\d{2}CVE\d{3,}|SUV\d{6,}"
        r"|\d{4}R\d{2,6}|\d{2}[A-Z]{3}\d{5}|\d{2,4}-?(?:TR|DR|JV|SC|MC|CV)-?\d{3,7})\b"),
    "ssn": re.compile(r"\b\d{3}[- ]\d{2}[- ]\d{4}\b"),
    "phone": re.compile(r"(?<![\w.])(?:\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}|\d{10})(?![\w.])"),
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b"),
    "secret": re.compile(
        r"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9-]{20,}|sk_(?:live|test)_[A-Za-z0-9]{16,}"
        r"|rk_(?:live|test)_[A-Za-z0-9]{16,}|xox[baprs]-[A-Za-z0-9-]{10,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{30,}"
        r"|-----BEGIN [A-Z ]*PRIVATE KEY-----)"),
    "privilege_banner": re.compile(r"ATTORNEY[- ]CLIENT\s+PRIVILEGED|ATTORNEY\s+WORK\s+PRODUCT|PRIVILEGED\s+(?:AND|&)\s+CONFIDENTIAL"),
}
BINARY_EXT = {".docx", ".doc", ".pdf", ".xlsx", ".xls", ".pptx", ".zip", ".png", ".jpg", ".jpeg", ".gif", ".heic",
              ".mp4", ".mov", ".m4a", ".wav", ".msg", ".eml", ".sqlite", ".db"}
SKIP_DIRS = {".git", "__pycache__", "node_modules"}


def read_list(path: str | None) -> list[str]:
    if not path or not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]


def scan(root: str, denylist: list[str], allowlist: list[str]) -> list[tuple[str, int, str, str]]:
    findings = []
    deny = [(t, re.compile(r"(?<![\w])" + re.escape(t) + r"(?![\w])", re.I)) for t in denylist]
    allow = set(allowlist)
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if os.path.splitext(fn)[1].lower() in BINARY_EXT:
                if f"binary:{rel}" not in allow:
                    findings.append((rel, 0, "binary_unscreened", fn))
                continue
            with open(p, "rb") as fh:
                raw = fh.read()
            if b"\x00" in raw[:4096]:
                if f"binary:{rel}" not in allow:
                    findings.append((rel, 0, "binary_unscreened", fn))
                continue
            for i, line in enumerate(raw.decode("utf-8", errors="replace").splitlines(), 1):
                for term, rx in deny:
                    if rx.search(line):
                        scrubbed = line
                        for phrase in allow:  # a denylisted word is excused only inside an exact allowlisted citation
                            scrubbed = scrubbed.replace(phrase, "")
                        if rx.search(scrubbed):
                            findings.append((rel, i, "denylist", term))
                for kind, rx in PATTERNS.items():
                    for m in rx.finditer(line):
                        if m.group(0) not in allow:
                            findings.append((rel, i, kind, m.group(0)))
    return findings


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("root")
    ap.add_argument("--denylist", default=os.environ.get("GCDE_DENYLIST"))
    ap.add_argument("--allowlist", action="append", default=[],
                    help="repeatable; the repo allowlist docs/governance/privilege-allowlist.txt is always included. "
                         "Client-derived exceptions belong in a LOCAL allowlist outside the repo (or env GCDE_ALLOWLIST_LOCAL)")
    ap.add_argument("--allow-no-denylist", action="store_true", help="run pattern checks only; reported as NOT CLIENT-SCREENED")
    ap.add_argument("--report", help="write a markdown scan report")
    a = ap.parse_args(argv)
    if not os.path.isdir(a.root):
        print("root not a directory", file=sys.stderr)
        return 2
    deny = read_list(a.denylist)
    if not deny and not a.allow_no_denylist:
        print("NOT SCREENED: no denylist supplied (fail-closed). Pass --denylist or --allow-no-denylist.", file=sys.stderr)
        return 3
    allow_paths = [os.path.join(a.root, "docs", "governance", "privilege-allowlist.txt"), *a.allowlist]
    if os.environ.get("GCDE_ALLOWLIST_LOCAL"):
        allow_paths.append(os.environ["GCDE_ALLOWLIST_LOCAL"])
    allow = [x for pth in allow_paths for x in read_list(pth)]
    f = scan(a.root, deny, allow)
    screened = "client-screened" if deny else "NOT CLIENT-SCREENED (pattern checks only)"
    for rel, ln, kind, val in f:
        shown = val if kind not in {"denylist", "secret", "ssn"} else "<redacted>"
        print(f"BLOCK {rel}:{ln} [{kind}] {shown}")
    print(f"{len(f)} finding(s) — {'EXPORT BLOCKED' if f else 'clean'} — {screened}")
    if a.report:
        nfiles = sum(len(fs) for d, _, fs in os.walk(a.root) if not any(s in d.split(os.sep) for s in SKIP_DIRS))
        with open(a.report, "w", encoding="utf-8") as rep:
            rep.write("# Privilege & Confidentiality Scan Report\n\n")
            rep.write(f"- Root: `{os.path.basename(os.path.abspath(a.root))}` ({nfiles} files scanned, no self-exemption)\n")
            rep.write(f"- Mode: {screened}; denylist terms: {len(deny)} (contents never reproduced)\n")
            rep.write(f"- Allowlist files: {len(allow_paths)}; entries: {len(allow)} (local entries not reproduced)\n")
            rep.write(f"- Pattern classes: {', '.join(PATTERNS)}, binary_unscreened\n")
            rep.write(f"- Findings: **{len(f)}** — {'EXPORT BLOCKED' if f else 'clean'}\n\n")
            for rel, ln, kind, _ in f:
                rep.write(f"- {rel}:{ln} [{kind}]\n")
    return 1 if f else 0


if __name__ == "__main__":
    sys.exit(main())
