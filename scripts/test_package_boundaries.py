"""Regression test: imported packages keep their spending, disclosure, and
authority boundaries when copied out of this repository on their own.

Each package is copied to an empty temporary directory (no WeaverSkills root
files present). The test checks that the boundary text is in the copy, that no
working file relies on repository governance files, and that every relative
Markdown link resolves inside the copy.

Run: python3 -m unittest discover -s scripts -p "test_*.py"
"""
from __future__ import annotations

import re
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {
    "ai-engineering/promptfoo-evals": {
        "SKILL.md": [
            "## Spending and data boundary",
            "applies wherever the skill is used, whether or not other project instructions are present",
            "is not authorization to spend or to send data",
            "approved budget already covers",
            "specifically authorized this spend",
            "explicit authorization naming the data and the destination",
            "`--no-share` is not a data boundary",
            "Without that authorization, stay local",
            "PROMPTFOO_DISABLE_TELEMETRY=1",
        ],
        "references/eval-patterns.md": [
            "make paid calls",
            "An available API key is not authorization",
            "standing budget and data approval",
        ],
    },
    "integrations/mcp-builder": {
        "SKILL.md": [
            "spending and data boundary; applies wherever this skill is used",
            "Having an API key available is not authorization",
            "stop before running the harness",
        ],
        "reference/evaluation.md": ["Before running the harness", "An available API key is not authorization"],
    },
    "security/security-audit": {
        "SKILL.md": [
            "apply wherever this skill is used, whether or not other project instructions are present",
            "unavailable unless the person who authorized this audit has supplied",
        ],
    },
    "reliability/incident-response": {
        "SKILL.md": ["A connected tool or credential is not that approval", "disclosure outside your organization"],
    },
    "security/security-and-hardening": {
        "SKILL.md": [
            "approval already given counts",
            "spending money or enabling billable services",
            "sending data to a new external destination",
        ],
    },
}
GOVERNANCE = re.compile(r"AUTHORIZATION\.md|FOUNDATION\.md|OPERATING\.md|EVALUATION\.md|"
                        r"(?<![\w-])(?:RULES|STANDARDS|PROTOCOLS|CONTROLS|QUICK-REFERENCE)\.md|\bfoundation/(?![a-z])|decisions/\d|"
                        r"\bTier [12]\b|WeaverSkills (decision|record|rule|policy)|the firm's")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s#]+)")
FIRM_RECORDS = {"UPSTREAM.json", "INSPECTION.md", "CHANGES.md"}


def flat(text: str) -> str:
    return " ".join(text.split())


class IsolatedPackageBoundaryTests(unittest.TestCase):
    def test_boundaries_survive_isolated_copy(self):
        for package, files in REQUIRED.items():
            with self.subTest(package=package), tempfile.TemporaryDirectory() as tmp:
                copy = Path(tmp) / Path(package).name
                shutil.copytree(ROOT / "skills" / package, copy)
                for rel, phrases in files.items():
                    text = flat((copy / rel).read_text(encoding="utf-8"))
                    for phrase in phrases:
                        self.assertIn(flat(phrase), text, f"{package}/{rel} lost boundary text")
                for path in sorted(copy.rglob("*")):
                    rel = path.relative_to(copy).as_posix()
                    if not path.is_file() or rel in FIRM_RECORDS or rel.startswith("evals/"):
                        continue
                    try:
                        text = path.read_text(encoding="utf-8")
                    except UnicodeDecodeError:
                        continue
                    for line_no, line in enumerate(text.splitlines(), start=1):
                        self.assertIsNone(GOVERNANCE.search(line), f"{package}/{rel}:{line_no} relies on root governance")
                    for target in LINK.findall(re.sub(r"```.*?```", "", text, flags=re.DOTALL)):
                        if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                            continue
                        resolved = (path.parent / target).resolve()
                        self.assertTrue(resolved.is_relative_to(copy.resolve()) and resolved.exists(),
                                        f"{package}/{rel}: link '{target}' does not resolve inside the copy")


if __name__ == "__main__":
    unittest.main()
