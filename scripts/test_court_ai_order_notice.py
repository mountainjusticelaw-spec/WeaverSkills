"""Every Georgia legal skill is classed for the court AI-order notice (decision 0049).

The notice is one text, repeated in each skill that drafts, checks or packages a paper
for filing, because a skill can be installed alone. These tests keep the copies the same
and make a new legal skill choose a class. They do not check any court's order.
"""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEGAL = ROOT / "skills" / "legal"
HEADING = "Court orders on AI use"

# Drafts, checks or packages a paper for filing.
CARRIES = {
    "ga-civil-litigation", "ga-domestic-relations", "ga-draft-declaration", "ga-draft-motion",
    "ga-draft-note", "ga-draft-order", "ga-estates-trusts", "ga-fact-check", "ga-file-packet",
    "ga-first-30-days", "ga-personal-injury", "ga-pro-se", "ga-quality-check", "ga-real-property",
    "ga-schedule-hearing", "ga-statewide-format", "ga-submit-order", "georgia-criminal-defense-elite",
}
# Had its own, stricter rule before the notice.
OWN_RULE = {"elite-georgia-civil-litigation-strategist", "ga-proposed-order-candor-gate"}
# Sends the reader to a skill in CARRIES for the paper itself.
HANDS_OFF = {
    "ga-cobb", "ga-consumer-debt", "ga-county-courts", "ga-deadlines", "ga-discovery",
    "ga-family-court", "ga-family-law", "ga-fulton", "ga-gwinnett", "ga-hearings", "ga-magistrate",
    "ga-post-judgment", "ga-state-court",
}
# Produces no paper for filing: dates, statute text, research rules, an internal register.
NO_FILING = {
    "ga-criminal-deadline-sentinel", "ga-law-references", "ga-research-standards",
    "ga-statute-authority-ledger", "georgia-obligation-register-draft",
}
CHECKLISTS = {"ga-draft-motion", "ga-draft-note", "ga-draft-order", "ga-file-packet", "ga-quality-check"}


def notice(name):
    path = LEGAL / name / "SKILL.md"
    if name == "georgia-criminal-defense-elite":
        path = LEGAL / name / "references" / "court-ai-orders.md"
    match = re.search(rf"^#+ {HEADING}\n\n(.*?)(?=^#+ |\Z)", path.read_text(encoding="utf-8"), re.S | re.M)
    return match.group(1).strip() if match else None


class CourtAiOrderNotice(unittest.TestCase):
    def test_every_legal_skill_is_in_exactly_one_class(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        legal = sorted(s["name"] for s in catalog["skills"] if s["path"].startswith("skills/legal/"))
        classed = sorted([*CARRIES, *OWN_RULE, *HANDS_OFF, *NO_FILING])
        self.assertEqual(classed, legal, "class a new legal skill here; see decision 0049")

    def test_the_notice_is_present_and_identical(self):
        texts = {name: notice(name) for name in CARRIES}
        self.assertEqual([n for n, t in texts.items() if not t], [])
        self.assertEqual(len(set(texts.values())), 1)

    def test_checklists_name_the_check(self):
        for name in CHECKLISTS:
            self.assertIn(f"{HEADING} checked", (LEGAL / name / "SKILL.md").read_text(encoding="utf-8"), name)

    def test_criminal_skill_points_to_its_copy(self):
        text = (LEGAL / "georgia-criminal-defense-elite" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("(references/court-ai-orders.md)", text)

    def test_hand_off_skills_name_a_skill_that_carries_it(self):
        for name in HANDS_OFF:
            text = (LEGAL / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertTrue(any(f"`{c}`" in text for c in CARRIES), name)

    def test_the_court_list_the_notice_names_exists(self):
        self.assertIn("references/circuit-ai-orders.md", notice("ga-draft-motion"))
        self.assertTrue((LEGAL / "ga-proposed-order-candor-gate" / "references" / "circuit-ai-orders.md").is_file())


if __name__ == "__main__":
    unittest.main()
