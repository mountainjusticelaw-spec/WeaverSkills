"""Drift check: the engagement-handoff skill carries a portable copy of the
repository handoff template. Its sections and fields must match
handoffs/_TEMPLATE.md so a handoff written outside the repository reads the
same as one written inside it.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
REPO_TEMPLATE = REPO / "handoffs" / "_TEMPLATE.md"
PORTABLE_TEMPLATE = (
    REPO / "skills" / "operations" / "engagement-handoff" / "references" / "handoff-template.md"
)


def structure(path: Path) -> tuple[list[str], list[str]]:
    """Return the ordered section headings and the ordered bold or dash field labels."""
    text = path.read_text(encoding="utf-8")
    headings = re.findall(r"^#{1,6} (.+?)\s*$", text, flags=re.MULTILINE)
    fields = re.findall(r"^- (?:\*\*)?([A-Za-z][^:*\n]*?):(?:\*\*)?", text, flags=re.MULTILINE)
    return headings, fields


class HandoffTemplateDrift(unittest.TestCase):
    def test_both_templates_exist(self) -> None:
        self.assertTrue(REPO_TEMPLATE.is_file(), REPO_TEMPLATE)
        self.assertTrue(PORTABLE_TEMPLATE.is_file(), PORTABLE_TEMPLATE)

    def test_sections_match(self) -> None:
        repo_headings, _ = structure(REPO_TEMPLATE)
        portable_headings, _ = structure(PORTABLE_TEMPLATE)
        self.assertEqual(repo_headings, portable_headings)

    def test_fields_match(self) -> None:
        _, repo_fields = structure(REPO_TEMPLATE)
        _, portable_fields = structure(PORTABLE_TEMPLATE)
        self.assertTrue(repo_fields, "no fields parsed from the repository template")
        self.assertEqual(repo_fields, portable_fields)

    def test_structure_parser_sees_a_difference(self) -> None:
        # Asserts the parser returns known headings and fields; detects a parser that matches nothing, which
        # would make the drift comparison pass with no content compared.
        headings, fields = structure(REPO_TEMPLATE)
        self.assertIn("Applicable authorization", headings)
        self.assertIn("Revision (commit SHA)", fields)


if __name__ == "__main__":
    unittest.main()
