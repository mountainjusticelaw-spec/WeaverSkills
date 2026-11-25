#!/usr/bin/env python3
"""Classify a Georgia Court of Appeals decision's precedential force under Court of Appeals Rule 33.2.

Fourth check of the candor gate ("Controls here"). Given facts you read off the opinion and
its docket, this script says whether the decision is binding precedent, physical precedent
only, or neither, and what a filing that cites it must do. It encodes only what was verified
on 2026-11-25 (via connector, not direct; see references/ai-mandates-and-sanctions.md):

  * For division or en banc decisions on or after August 1, 2020, a published opinion is
    binding where a majority of the participating judges fully concur in both rationale and
    judgment.
  * For decisions before August 1, 2020, a published division opinion is binding only where
    all three judges fully concurred. Any other published division opinion, and any portion
    with a judgment-only concurrence, a special concurrence that does not agree, or a
    dissent, is physical precedent only: persuasive, and marked as such when cited.
  * For decisions before August 1, 2020 where the Court sat en banc, an opinion (or portion of
    one) in which a majority of the participating judges fully concur is binding. The facts
    must say the Court sat en banc (en_banc true); the gate does not infer it from the vote count.
  * An unreported decision is neither physical nor binding precedent. A Rule 36 affirmance
    without opinion has no precedential value.

It does not decide anything about the Supreme Court of Georgia or federal courts (it reports
NOT_ENCODED), does not check later history, and does not read the opinion. Rule text changes:
confirm the rule version in force when you rely on this.

Usage:
    check_rule33_2_precedent.py --input FACTS.json
    check_rule33_2_precedent.py --court ga-app --decision-date 2018-05-02 --reported yes \\
        --votes full,full,dissent

FACTS.json fields:
    court            "ga-app" for the Court of Appeals of Georgia; anything else is NOT_ENCODED
    decision_date    YYYY-MM-DD
    reported         true if designated for publication (in the official reports), false if not
    en_banc          true if the Court sat en banc. Required before August 1, 2020 whenever the
                     vote list does not have exactly three entries; after that date it does not
                     change the test
    disposition      "opinion" (default) or "rule36"
    votes            one entry per participating judge: "full", "judgment-only",
                     "special-without-agreement", "special" (agreement not yet read), "dissent"
    portions         optional {"Division 2": ["full","judgment-only","full"], ...}; the proposition
                     cited comes from one portion

Standard library only (Python 3.10+). Exit status 0 on success, 2 on bad input.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

TOOL = {"name": "check_rule33_2_precedent", "version": "0.1.0"}
CUTOFF = date(2020, 8, 1)
VOTES = {"full", "judgment-only", "special-without-agreement", "special", "dissent"}
RULE_NOTE = ("Encodes Ct. App. R. 33.2 as read from the rules effective March 26, 2026, with the August 1, 2020 "
             "cutoff; later amendments and the opinion's own text were not checked.")


def classify_votes(votes: list[str], before_cutoff: bool, special_full: bool, en_banc: bool = False) -> str:
    """BINDING or PHYSICAL_PRECEDENT_ONLY for one set of votes.

    Before the cutoff a division needs all three judges; an en banc court needs a majority of
    the participating judges. After the cutoff both need a majority.
    """
    full = sum(1 for v in votes if v == "full" or (special_full and v == "special"))
    if before_cutoff and not en_banc:
        return "BINDING" if votes and full == len(votes) == 3 else "PHYSICAL_PRECEDENT_ONLY"
    return "BINDING" if votes and full * 2 > len(votes) else "PHYSICAL_PRECEDENT_ONLY"


def classify_set(votes: list[str], before_cutoff: bool, en_banc: bool = False) -> tuple[str, list[str]]:
    notes: list[str] = []
    strict = classify_votes(votes, before_cutoff, special_full=False, en_banc=en_banc)
    if "special" in votes:
        generous = classify_votes(votes, before_cutoff, special_full=True, en_banc=en_banc)
        if strict != generous:
            notes.append("Outcome depends on whether the special concurrence fully agrees with the rationale; read it.")
            return "DEPENDS_ON_SPECIAL_CONCURRENCE", notes
    return strict, notes


def use_instruction(result: str) -> str:
    return {
        "BINDING": "Cite as binding Court of Appeals precedent, subject to subsequent history and the Supreme Court of Georgia.",
        "PHYSICAL_PRECEDENT_ONLY": "Cite as persuasive only and mark it 'physical precedent only' in the citation; do not state it as binding or controlling.",
        "NOT_PRECEDENT": "Do not cite as precedent. An unreported decision is neither binding nor physical precedent; cite only for the limited purposes the rules allow, and have the attorney decide.",
        "NO_PRECEDENTIAL_VALUE": "A Rule 36 affirmance has no precedential value; do not cite it as authority for a proposition.",
        "DEPENDS_ON_SPECIAL_CONCURRENCE": "Read the special concurrence. Until it is read and recorded as fully agreeing or not, treat the decision as physical precedent only.",
        "NOT_ENCODED": "Rule 33.2 governs the Court of Appeals of Georgia. Precedential force of this court's decision is not encoded here; the attorney decides.",
        "CANNOT_CLASSIFY": "Missing inputs; supply them and run again.",
    }[result]


DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
DISPOSITIONS = {"opinion", "rule36"}


def cannot_classify(missing: list[str], facts) -> dict:
    return {"tool": TOOL, "classification": "CANNOT_CLASSIFY", "missing": missing, "use": use_instruction("CANNOT_CLASSIFY"),
            "notes": [RULE_NOTE], "inputs": facts}


def vote_list_ok(value) -> bool:
    return isinstance(value, list) and all(isinstance(v, str) for v in value)


def classify(facts: dict) -> dict:
    """Classify one decision. A fact of the wrong type is a missing fact: the result is CANNOT_CLASSIFY,
    never a guess about what a value such as reported="no" or votes="full" was meant to say."""
    if not isinstance(facts, dict):
        return cannot_classify(["facts (must be a JSON object)"], facts)
    missing: list[str] = []
    notes: list[str] = []
    court = facts.get("court")
    if court != "ga-app":
        result = "NOT_ENCODED" if court else "CANNOT_CLASSIFY"
        if not court:
            missing.append("court")
        return {"tool": TOOL, "classification": result, "missing": missing, "use": use_instruction(result), "notes": [RULE_NOTE], "inputs": facts}
    disposition = facts.get("disposition", "opinion")
    if not (isinstance(disposition, str) and disposition in DISPOSITIONS):
        missing.append("disposition (must be 'opinion' or 'rule36')")
    elif disposition == "rule36":
        return {"tool": TOOL, "classification": "NO_PRECEDENTIAL_VALUE", "missing": [], "use": use_instruction("NO_PRECEDENTIAL_VALUE"), "notes": [RULE_NOTE], "inputs": facts}
    reported = facts.get("reported")
    if reported is None:
        missing.append("reported")
    elif not isinstance(reported, bool):
        missing.append("reported (must be true or false)")
    elif reported is False and not missing:
        return {"tool": TOOL, "classification": "NOT_PRECEDENT", "missing": [], "use": use_instruction("NOT_PRECEDENT"),
                "notes": [RULE_NOTE, "An unreported decision can bind only in the same case (law of the case); that is not precedent for other cases."], "inputs": facts}
    raw_date = facts.get("decision_date")
    decided = None
    if raw_date is None or raw_date == "":
        missing.append("decision_date")
    elif not (isinstance(raw_date, str) and DATE_RE.match(raw_date)):
        missing.append("decision_date (not YYYY-MM-DD)")
    else:
        try:
            decided = date.fromisoformat(raw_date)
        except ValueError:
            missing.append("decision_date (not YYYY-MM-DD)")
    votes = facts.get("votes")
    portions = facts.get("portions")
    votes_given = votes is not None and votes != []
    portions_given = portions is not None and portions != {}
    if votes_given and not vote_list_ok(votes):
        missing.append("votes (must be a list of vote strings, one per participating judge)")
        votes_given = False
    if portions_given and not (isinstance(portions, dict) and all(isinstance(k, str) and vote_list_ok(v) for k, v in portions.items())):
        missing.append("portions (must be an object mapping a portion name to a list of vote strings)")
        portions_given = False
    if not votes_given and not portions_given and not any(m.startswith(("votes", "portions")) for m in missing):
        missing.append("votes (one entry per participating judge) or portions")
    groups = ([("votes", votes)] if votes_given else []) + (list(portions.items()) if portions_given else [])
    for label, group in groups:
        bad = [v for v in group if v not in VOTES]
        if bad:
            missing.append(f"{label}: unknown vote value(s) {bad}")
    en_banc = facts.get("en_banc")
    if en_banc is not None and not isinstance(en_banc, bool):
        missing.append("en_banc (must be true or false)")
        en_banc = False
    if decided is not None and decided < CUTOFF and en_banc is not True:
        odd = [f"{label} has {len(group)}" for label, group in groups if len(group) != 3]
        if odd:
            missing.append("en_banc (before August 1, 2020 a division has three judges and the Court en banc has more; "
                           + "; ".join(odd) + " vote entries. Say whether the Court sat en banc, or correct the votes)")
    if missing or decided is None:
        return cannot_classify(missing, facts)
    before = decided < CUTOFF
    notes.append(RULE_NOTE)
    notes.append("Decided before August 1, 2020: the pre-cutoff test applies." if before else "Decided on or after August 1, 2020: the majority test applies.")
    if before and en_banc:
        notes.append("Court sat en banc before August 1, 2020: an opinion, or portion of one, in which a majority of the participating judges fully concur is binding.")
    detail: dict = {}
    if votes_given:
        whole, extra = classify_set(votes, before, en_banc)
        notes.extend(extra)
        detail["whole_opinion"] = whole
    if portions_given:
        detail["portions"] = {}
        for label, group in portions.items():
            outcome, extra = classify_set(group, before, en_banc)
            detail["portions"][label] = outcome
            notes.extend(f"{label}: {n}" for n in extra)
        if not before:
            notes.append("Portion-by-portion treatment is written for pre-cutoff opinions; for later opinions it is applied by analogy and must be confirmed against the rule text.")
    if portions_given and not votes_given:
        classes = set(detail["portions"].values())
        result = classes.pop() if len(classes) == 1 else "PHYSICAL_PRECEDENT_ONLY"
        if len(detail["portions"]) > 1 and len(set(detail["portions"].values())) > 1:
            notes.append("Portions differ; the classification that applies is the one for the portion that supports the proposition cited.")
    else:
        result = detail["whole_opinion"]
        if portions_given and any(v != "BINDING" for v in detail["portions"].values()) and result == "BINDING":
            notes.append("The whole opinion is binding but at least one portion is not; use the portion that contains the proposition cited.")
    out = {"tool": TOOL, "classification": result, "detail": detail, "missing": [], "use": use_instruction(result), "notes": notes, "inputs": facts}
    if votes_given and "dissent" in votes:
        out["notes"].append("A dissent exists; read it before relying on the majority's reasoning.")
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--input", help="JSON facts file")
    parser.add_argument("--court")
    parser.add_argument("--decision-date")
    parser.add_argument("--reported", choices=["yes", "no"])
    parser.add_argument("--disposition", choices=["opinion", "rule36"])
    parser.add_argument("--en-banc", action="store_true", help="the Court sat en banc")
    parser.add_argument("--votes", help="comma-separated, one per participating judge")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    try:
        facts = json.loads(Path(args.input).read_text(encoding="utf-8")) if args.input else {}
    except (OSError, json.JSONDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if not isinstance(facts, dict):
        print("error: --input must hold a JSON object of facts", file=sys.stderr)
        return 2
    if args.court:
        facts["court"] = args.court
    if args.decision_date:
        facts["decision_date"] = args.decision_date
    if args.reported:
        facts["reported"] = args.reported == "yes"
    if args.disposition:
        facts["disposition"] = args.disposition
    if args.en_banc:
        facts["en_banc"] = True
    if args.votes:
        facts["votes"] = [v.strip() for v in args.votes.split(",") if v.strip()]
    payload = json.dumps(classify(facts), indent=2)
    if args.out:
        Path(args.out).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
