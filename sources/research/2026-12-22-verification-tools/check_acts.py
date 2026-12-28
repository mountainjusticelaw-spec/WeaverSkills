"""List Georgia acts of one year and the O.C.G.A. sections cited in the skills that they amend.

Usage:
  python3 -I check_acts.py fetch DATA_DIR [--session 1033] [--year 2026]
  python3 -I check_acts.py check DATA_DIR SKILLS_DIR [--json OUT.json]

fetch reads the Georgia General Assembly's public web service (no key; it
answers only over plain HTTP, so nothing secret may be sent through it), keeps
the general acts the Governor signed in YEAR and not vetoed, downloads each
act's text (the "as passed" PDF on legis.ga.gov) and converts it with
pdftotext. Everything goes under DATA_DIR, which should be outside the
repository: the files are public law but large, and they are downloaded data.
Already downloaded files are reused, so a second run fetches only what is new.

check opens no network connection and writes nothing unless --json is given.
For every section number in SKILLS_DIR's Markdown files it
looks for acts that name the section in their instructions, print it as the
heading of enacted or revised text, or include it in a "X through Y" range. For
each such section it lists the skills that cite it and whether each skill names
the act anywhere (bill number such as "HB 1185" or "H.B. 1185", or "Act 460").

Covers: sections an act names or heads; ranges an act names. Does not cover:
an act that rewrites a whole chapter or article without naming its sections; "-60 to -62" shorthand beyond its
two ends; what an act changed. pdftotext loses strike-through and underline, so
the act text cannot show which words were struck. A listed section is a
candidate for review, not a finding that the skill is wrong: read the enrolled
act before changing a skill. Acts whose caption says the act revises and
corrects the Code (the annual Code revision act) are marked "Code revision";
their changes are usually style and cross-references.
"""
import argparse, json, pathlib, re, subprocess, sys, time, urllib.request
from collections import defaultdict

SERVICE = "http://webservices.legis.ga.gov/GGAServices/{}/Service.svc"
NS_SVC = "http://www.legis.ga.gov/2009/01/01/services/"
ACTION = "http://www.legis.ga.gov/2009/01/01/services/LegislationSearch/{}"
CITE = r"(\d{1,2}[A-Z]?-\d{1,2}[A-Z]?-\d{1,4}(?:\.\d{1,3})?)"
CITE_RE = re.compile(r"(?<![\d.\w-])" + CITE + r"(?![\d-])")
SHORT_RE = re.compile(r"\s*(?:,|\band\b|\bor\b|&|\bthrough\b|\bto\b)\s*-(\d{1,4}(?:\.\d{1,3})?)(?![\d-])")
SKIP = {"evals", "tests"}  # test fixtures hold invented section numbers
ENACTING = "BE IT ENACTED BY THE GENERAL ASSEMBLY OF GEORGIA"
AMENDING = re.compile(r"\b(?:is (?:further )?amended|by (?:revising|adding|repealing|striking|redesignating))\b")


# ---------- fetch ----------

def soap(service, action, body):
    envelope = ('<?xml version="1.0" encoding="utf-8"?><s:Envelope '
                'xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"><s:Body>'
                f'<{action} xmlns="{NS_SVC}">{body}</{action}></s:Body></s:Envelope>')
    req = urllib.request.Request(SERVICE.format(service), data=envelope.encode(), headers={
        "Content-Type": "text/xml; charset=utf-8", "SOAPAction": f'"{ACTION.format(action)}"'})
    for attempt in range(3):
        try:
            return urllib.request.urlopen(req, timeout=120).read().decode("utf-8", "replace")
        except OSError as err:
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def tag(xml, name):
    m = re.search(rf"<a:{name}>([^<]*)</a:{name}>", xml)
    return m.group(1).strip() if m else ""


def parse_detail(xml):
    """Return the fields fetch needs from one GetLegislationDetail answer."""
    history = re.findall(r"<a:StatusListing><a:Code>([^<]*)</a:Code><a:Date>([^<]*)</a:Date>"
                         r"<a:Description>([^<]*)</a:Description>", xml)
    latest = re.search(r"<a:LatestVersion>.*?<a:Url>([^<]*)</a:Url>", xml, re.S)
    return {"bill": f'{tag(xml, "DocumentType")} {tag(xml, "Number")}{tag(xml, "Suffix")}',
            "caption": tag(xml, "Caption"), "type": tag(xml, "LegislationType"),
            "url": latest.group(1) if latest else "", "history": history}


def signed_act(rec, year):
    """(act number, signed date, effective date) for a general act signed in year, else None."""
    signed = [h for h in rec["history"] if h[0] == "Signed Gov"]
    if rec["type"] != "GEN" or not signed or not signed[0][1].startswith(str(year)):
        return None
    if signed[0][2].lower().startswith("veto"):
        return None
    eff = [h[1][:10] for h in rec["history"] if h[0] == "EFF"]
    return signed[0][2].replace("Act ", "").strip(), signed[0][1][:10], eff[0] if eff else ""


def fetch(data, session, year):
    data.mkdir(parents=True, exist_ok=True)
    (data / "detail").mkdir(exist_ok=True)
    (data / "text").mkdir(exist_ok=True)
    listing = soap("Legislation", "GetLegislationForSession", f"<SessionId>{session}</SessionId>")
    items = [(d, i) for d, i in re.findall(r"<a:Description>([^<]*)</a:Description><a:Id>(\d+)</a:Id>", listing)
             if re.match(r"(HB|SB) ", d)]
    acts, failed = [], []
    for desc, lid in items:
        cache = data / "detail" / f"{lid}.xml"
        if not (cache.exists() and cache.stat().st_size > 500):
            try:
                cache.write_text(soap("Legislation", "GetLegislationDetail",
                                      f"<LegislationId>{lid}</LegislationId>"), encoding="utf-8")
            except OSError as err:
                failed.append((desc, str(err)))
                continue
        rec = parse_detail(cache.read_text(encoding="utf-8"))
        info = signed_act(rec, year)
        if not info:
            continue
        name = rec["bill"].replace(" ", "")
        pdf, txt = data / "text" / f"{name}.pdf", data / "text" / f"{name}.txt"
        if not rec["url"].startswith("https://www.legis.ga.gov/"):
            failed.append((rec["bill"], "unexpected document URL")); continue
        if not txt.exists():
            try:
                pdf.write_bytes(urllib.request.urlopen(rec["url"], timeout=120).read())
                subprocess.run(["pdftotext", "-layout", str(pdf), str(txt)], check=True)
            except (OSError, subprocess.CalledProcessError) as err:
                failed.append((rec["bill"], str(err))); continue
        acts.append({"bill": rec["bill"], "act": info[0], "signed": info[1], "effective": info[2],
                     "caption": rec["caption"], "url": rec["url"], "text": txt.name})
    (data / "acts.json").write_text(json.dumps(acts, indent=1), encoding="utf-8")
    print(f"{len(items)} bills in session {session}; {len(acts)} general acts signed in {year}; "
          f"{len(failed)} failures")
    for f in failed:
        print("FAILED", *f, file=sys.stderr)
    return 1 if failed else 0


# ---------- parse acts ----------

def clean(text):
    """Join pdftotext lines, dropping page headers, footers and line numbers."""
    out = []
    for line in text.splitlines():
        s = line.strip()
        if (re.match(r"^(H|S)\. ?B\. \d+$", s) or re.match(r"^- ?\d+ ?-", s)
                or re.match(r"^\d{2}\s+LC \d", s) or re.match(r"^[HS]B \d+/\w+\*?$", s) or "AS PASSED" in s):
            continue
        out.append(re.sub(r"^\d{1,4}\s+", "", s))
    return " ".join(out).replace("“", '"').replace("”", '"')


def act_sections(text):
    """Sections an act names in its instructions, heads in quoted text, or covers by a named range."""
    body = clean(text).split(ENACTING, 1)[-1]
    named, heads, ranges = set(), set(), []
    # Instruction words followed by section numbers, read up to the next quotation mark. This
    # holds even where an unbalanced quotation mark upsets the inside/outside split below.
    for m in AMENDING.finditer(body):
        named |= set(CITE_RE.findall(body[m.end():m.end() + 300].split('"', 1)[0]))
    for block in re.split(r"\bSECTION \d+(?:-\d+)?[A-Z]?\.", body):
        parts = block.split('"')
        outside, inside = " ".join(parts[0::2]), parts[1::2]
        ranges += re.findall(CITE + r",? (?:through|to) " + CITE, outside)
        named |= set(CITE_RE.findall(outside))
        for quoted in inside:
            m = re.match(r"\s*" + CITE + r"\.\s", quoted)
            if m:
                heads.add(m.group(1))
            for m2 in re.finditer(r"(?:\s{2,}|\.\s)" + CITE + r"\.\s+(?=[A-Z(])", quoted):
                heads.add(m2.group(1))
    return named, heads, ranges


# ---------- skill citations ----------

def order(cite):
    return [int(re.match(r"\d+", p).group()) for p in re.split(r"[-.]", cite)]


def line_cites(line):
    """Section numbers on one line, expanding ', -4' and 'and -4' after a full citation.

    Every line counts, with or without "§": a number that is not a section (a date, say) matters
    only if an act happens to amend a section with that number, and a title never starts with 0.
    """
    found = set()
    for m in CITE_RE.finditer(line):
        cite = m.group(1)
        if cite.startswith("0") or "-0" in cite:
            continue
        found.add(cite)
        prefix = cite.rsplit("-", 1)[0]
        pos = m.end()
        while True:
            s = SHORT_RE.match(line, pos)
            if not s:
                break
            found.add(f"{prefix}-{s.group(1)}")
            pos = s.end()
    return found


def skill_cites(root):
    """{section: {skill: [file:line, ...]}} for every Markdown file under root."""
    root = pathlib.Path(root)
    out = defaultdict(lambda: defaultdict(list))
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(root)
        if SKIP & set(rel.parts):
            continue
        skill = rel.parts[0]
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for cite in line_cites(line):
                out[cite][skill].append(f"{rel}:{n}")
    return out


def act_names(act):
    num = re.sub(r"\D", "", act["bill"])
    kind = act["bill"][0]  # H or S
    return [rf"\b{kind}\.?\s?B\.?\s?{num}\b", rf"\b{'House' if kind == 'H' else 'Senate'} Bill {num}\b",
            rf"\bAct {re.escape(act['act'])}\b"]


def skill_text(root, skill):
    return "\n".join(p.read_text(encoding="utf-8", errors="replace")
                     for p in sorted((pathlib.Path(root) / skill).rglob("*.md")))


# ---------- check ----------

def check(data, skills, out_json=None):
    acts = json.loads((data / "acts.json").read_text(encoding="utf-8"))
    cited = skill_cites(skills)
    hits = defaultdict(list)
    for act in acts:
        named, heads, ranges = act_sections((data / "text" / act["text"]).read_text(errors="replace"))
        act["code_revision"] = bool(re.search(r"correct errors or omissions|Code revision", act["caption"], re.I))
        for cite in cited:
            how = None
            if cite in named:
                how = "named"
            elif cite in heads:
                how = "text heading"
            else:
                for a, b in ranges:
                    if a.split("-")[:2] == cite.split("-")[:2] and order(a) <= order(cite) <= order(b):
                        how = f"range {a} through {b}"; break
            if how:
                hits[cite].append((act, how))
    texts, rows = {}, []
    for cite in sorted(hits, key=order):
        for skill, where in sorted(cited[cite].items()):
            if skill not in texts:
                texts[skill] = skill_text(skills, skill)
            for act, how in hits[cite]:
                names = any(re.search(p, texts[skill]) for p in act_names(act))
                rows.append({"section": cite, "skill": skill, "lines": where, "bill": act["bill"],
                             "act": act["act"], "effective": act["effective"], "how": how,
                             "code_revision": act["code_revision"], "skill_names_act": names})
    sections = sorted({r["section"] for r in rows}, key=order)
    unnamed = [r for r in rows if not r["skill_names_act"] and not r["code_revision"]]
    print(f"{len(acts)} acts; {len(cited)} sections cited in {skills}; {len(sections)} of them amended by an act; "
          f"{len(unnamed)} skill-section-act rows where the skill does not name a substantive act")
    print("\n| Section | Act | Effective | How | Skill | Names the act | First line |\n|---|---|---|---|---|---|---|")
    for r in rows:
        label = f'{r["bill"]} (Act {r["act"]}){" Code revision" if r["code_revision"] else ""}'
        print(f'| § {r["section"]} | {label} | {r["effective"]} | {r["how"]} | {r["skill"]} | '
              f'{"yes" if r["skill_names_act"] else "no"} | {r["lines"][0]} |')
    if out_json:
        pathlib.Path(out_json).write_text(json.dumps(rows, indent=1), encoding="utf-8")
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch")
    f.add_argument("data", type=pathlib.Path)
    f.add_argument("--session", default="1033", help="1033 = 2025-2026 regular session")
    f.add_argument("--year", default="2026")
    c = sub.add_parser("check")
    c.add_argument("data", type=pathlib.Path)
    c.add_argument("skills", type=pathlib.Path)
    c.add_argument("--json")
    a = ap.parse_args(argv)
    if a.cmd == "fetch":
        return fetch(a.data, a.session, a.year)
    check(a.data, a.skills, a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
