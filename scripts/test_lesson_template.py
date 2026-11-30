"""Drift check: the institutional-learning skill carries a portable copy of the
repository lesson template. Its sections and fields must match
knowledge/_TEMPLATE.md so a lesson written outside the repository can be filed
inside it unchanged.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REPO_TEMPLATE = REPO / "knowledge" / "_TEMPLATE.md"
PORTABLE_TEMPLATE = (
    REPO / "skills" / "operations" / "institutional-learning" / "references" / "lesson-template.md"
)


def structure(path: Path) -> tuple[list[str], list[str]]:
    """Return the ordered section headings and the ordered bold field labels."""
    text = path.read_text(encoding="utf-8")
    headings = re.findall(r"^#{1,6} (.+?)\s*$", text, flags=re.MULTILINE)
    fields = re.findall(r"^- \*\*([A-Za-z][^:*\n]*?):\*\*", text, flags=re.MULTILINE)
    return headings, fields


class LessonTemplateDrift(unittest.TestCase):
    def test_both_templates_exist(self) -> None:
        self.assertTrue(REPO_TEMPLATE.is_file(), REPO_TEMPLATE)
        self.assertTrue(PORTABLE_TEMPLATE.is_file(), PORTABLE_TEMPLATE)

    def test_sections_match(self) -> None:
        self.assertEqual(structure(REPO_TEMPLATE)[0], structure(PORTABLE_TEMPLATE)[0])

    def test_fields_match(self) -> None:
        repo_fields = structure(REPO_TEMPLATE)[1]
        self.assertTrue(repo_fields, "no fields parsed from the repository template")
        self.assertEqual(repo_fields, structure(PORTABLE_TEMPLATE)[1])

    def test_both_list_all_six_evidence_labels(self) -> None:
        labels = ("Verified", "Source-reported", "Assumption", "Estimate", "Judgment", "Open question")
        for path in (REPO_TEMPLATE, PORTABLE_TEMPLATE):
            text = path.read_text(encoding="utf-8")
            for label in labels:
                self.assertIn(label, text, f"{path.name} lacks {label}")

    def test_parser_sees_known_structure(self) -> None:
        # Asserts the parser returns known headings and fields; detects a parser that matches nothing, which
        # would make the drift comparison pass with no content compared.
        headings, fields = structure(REPO_TEMPLATE)
        self.assertIn("Limits and contrary evidence", headings)
        self.assertEqual(fields, ["Date", "Scope", "Status", "Source"])


if __name__ == "__main__":
    unittest.main()
