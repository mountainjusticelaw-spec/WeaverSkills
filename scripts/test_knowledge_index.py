"""Checks that knowledge/README.md indexes every lesson file and nothing else.

Asserts: every file in knowledge/lessons/ has exactly one index row; every index
row's lesson link resolves to an existing file; each row's status matches the
lesson file's Status field. Detects a lesson filed without its index line (the
institutional-learning skill requires both) and an index row left pointing at a
renamed or deleted file.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"
ROW = re.compile(r"^\| [^|]+ \| \[[^\]]+\]\((lessons/[^)]+\.md)\) \| [^|]+ \| ([a-z]+)[^|]*\|\s*$")
STATUS = re.compile(r"^- \*\*Status:\*\* ([a-z]+)", re.MULTILINE)


def index_rows() -> dict[str, list[str]]:
    rows: dict[str, list[str]] = {}
    in_index = False
    for line in (KNOWLEDGE / "README.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_index = line.strip() == "## Index"
            continue
        match = ROW.match(line) if in_index else None
        if match:
            rows.setdefault(match.group(1), []).append(match.group(2))
    return rows


class KnowledgeIndexTest(unittest.TestCase):
    def test_every_lesson_has_one_index_row(self) -> None:
        rows = index_rows()
        for path in sorted((KNOWLEDGE / "lessons").glob("*.md")):
            key = f"lessons/{path.name}"
            with self.subTest(lesson=key):
                self.assertEqual(len(rows.get(key, [])), 1, f"{key} needs exactly one row in knowledge/README.md")

    def test_every_index_row_points_to_a_file(self) -> None:
        for key in index_rows():
            with self.subTest(row=key):
                self.assertTrue((KNOWLEDGE / key).is_file(), f"index row points to missing {key}")

    def test_index_status_matches_lesson(self) -> None:
        for key, statuses in index_rows().items():
            path = KNOWLEDGE / key
            if not path.is_file():
                continue
            match = STATUS.search(path.read_text(encoding="utf-8"))
            with self.subTest(row=key):
                self.assertIsNotNone(match, f"{key} has no Status field")
                self.assertEqual(statuses[0], match.group(1), f"{key}: index status differs from the lesson")


if __name__ == "__main__":
    unittest.main()
