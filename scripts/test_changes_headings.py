"""A firm-original package's CHANGES.md names the version the catalog records.

The 2026-12-10 audit left four packages with an "Unreleased" heading while the
catalog moved their versions, so the record no longer said which version a
change shipped in (daily review 2026-12-18). Upstream packages keep an
adaptation table instead of version headings and are not checked here, and
firm-original packages without a CHANGES.md (most of them) are skipped.
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADING = re.compile(r"^## +(\S+)", re.M)


def original_entries():
    data = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    entries = data["skills"] if isinstance(data, dict) else data
    for entry in entries:
        if entry.get("source", {}).get("type") != "original":
            continue
        changes = ROOT / entry["path"] / "CHANGES.md"
        if changes.exists():
            yield entry, changes


class ChangesHeadingTest(unittest.TestCase):
    def test_no_unreleased_heading_in_an_original_package(self):
        for entry, changes in original_entries():
            with self.subTest(skill=entry["name"]):
                headings = HEADING.findall(changes.read_text(encoding="utf-8"))
                self.assertNotIn("Unreleased", headings,
                                 "set the version heading when the change is committed")

    def test_first_version_heading_matches_the_catalog(self):
        for entry, changes in original_entries():
            headings = HEADING.findall(changes.read_text(encoding="utf-8"))
            if not headings:
                continue
            with self.subTest(skill=entry["name"]):
                self.assertEqual(headings[0], entry["version"])


if __name__ == "__main__":
    unittest.main()
