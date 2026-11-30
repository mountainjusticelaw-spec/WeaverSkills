"""Structural checks on the governing documents in foundation/ (RULES.md section 9.3).

Each test names the defect it detects:
- a governing document without its document control fields;
- CLAUDE.md and AGENTS.md naming different session-start or trigger documents;
- the session-start load growing past its byte budget;
- a rule register entry that is duplicated or points to a missing home document;
- a section name or number cited elsewhere in the repository disappearing from its home;
- a document version that CHANGELOG.md does not record;
- wording the owner excluded from the repository appearing in a governing document.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FOUNDATION = REPO / "foundation"

GOVERNING = [
    "FOUNDATION.md", "RULES.md", "AUTHORIZATION.md", "EVALUATION.md", "STANDARDS.md",
    "INTEGRATIONS.md", "OPERATING.md", "PROTOCOLS.md", "CONTROLS.md",
]
REFERENCE = ["CAPABILITIES.md", "GLOSSARY.md", "README.md", "QUICK-REFERENCE.md", "CHANGELOG.md"]
REQUIRED_FIELDS = [
    "Document ID", "Document type", "Version", "Classification", "Policy owner", "Approver",
    "Next scheduled review", "Adoption status",
]
SESSION_START = [
    "foundation/FOUNDATION.md", "foundation/AUTHORIZATION.md", "foundation/OPERATING.md",
    "foundation/QUICK-REFERENCE.md",
]
# CLAUDE.md plus every file it imports at session start, in bytes. Main held 39,982 bytes before the
# governing documents were restructured (decision 0030); loading every governing document held 81,778.
SESSION_START_BUDGET = 48_000


def control_table(text: str) -> dict[str, str]:
    """Return the field/value pairs of the first table, which is the document control table."""
    fields: dict[str, str] = {}
    for line in text.splitlines():
        match = re.match(r"^\| ([^|]+?) \| (.+?) \|$", line)
        if match:
            fields[match.group(1)] = match.group(2)
        elif fields:
            break
    return fields


def foundation_paths(text: str) -> list[str]:
    return re.findall(r"`(foundation/[A-Z][A-Z-]*\.md)`", text)


def trigger_paths(entry_text: str) -> list[str]:
    """The trigger documents: the bulleted list after the session-start block of an entry file."""
    block = entry_text.split("Every governing document binds")[1].split("\n## ")[0]
    return re.findall(r"(?m)^- `(foundation/[A-Z][A-Z-]*\.md)`", block)


class DocumentControl(unittest.TestCase):
    def test_every_governing_document_has_its_control_fields(self) -> None:
        for name in GOVERNING + REFERENCE:
            fields = control_table((FOUNDATION / name).read_text(encoding="utf-8"))
            for field in REQUIRED_FIELDS:
                self.assertIn(field, fields, f"{name} lacks document control field {field!r}")
            self.assertRegex(fields["Document ID"], r"^WS-(CHR|GOV|POL|STD|PRC|CAT|REF)-\d{3}$", name)
            self.assertRegex(fields["Version"], r"^\d+\.\d+\.\d+$", name)
        for name in GOVERNING:
            fields = control_table((FOUNDATION / name).read_text(encoding="utf-8"))
            self.assertIn("Review cycle", fields, f"{name} lacks a review cycle")

    def test_document_ids_are_unique(self) -> None:
        ids = [control_table((FOUNDATION / n).read_text(encoding="utf-8"))["Document ID"] for n in GOVERNING + REFERENCE]
        self.assertEqual(len(ids), len(set(ids)), ids)

    def test_register_lists_every_document(self) -> None:
        register = (FOUNDATION / "README.md").read_text(encoding="utf-8")
        for name in GOVERNING + REFERENCE:
            self.assertIn(name, register, f"the register does not list {name}")


class ChangeHistory(unittest.TestCase):
    def test_changelog_current_versions_match_documents(self) -> None:
        changelog = (FOUNDATION / "CHANGELOG.md").read_text(encoding="utf-8")
        table = changelog.split("## Current versions")[1].split("\n## ")[0]
        listed = dict(re.findall(r"^\| \[([A-Z][A-Z-]*\.md)\]\([^)]*\) \| (\d+\.\d+\.\d+) \|", table, flags=re.MULTILINE))
        for name in GOVERNING + REFERENCE:
            version = control_table((FOUNDATION / name).read_text(encoding="utf-8"))["Version"]
            self.assertIn(name, listed, f"CHANGELOG.md has no current version for {name}")
            self.assertEqual(listed[name], version, f"{name} is {version} but CHANGELOG.md says {listed[name]}")


class EntryFiles(unittest.TestCase):
    def setUp(self) -> None:
        self.claude = (REPO / "CLAUDE.md").read_text(encoding="utf-8")
        self.agents = (REPO / "AGENTS.md").read_text(encoding="utf-8")

    def test_both_entry_files_name_the_same_session_start_documents(self) -> None:
        claude_imports = re.findall(r"^@(\S+)$", self.claude, flags=re.MULTILINE)
        agents_head = self.agents.split("Every governing document binds")[0]
        self.assertEqual(claude_imports, SESSION_START)
        self.assertEqual(foundation_paths(agents_head), SESSION_START)

    def test_both_entry_files_name_the_same_trigger_documents(self) -> None:
        claude_triggers = trigger_paths(self.claude)
        agents_triggers = trigger_paths(self.agents)
        self.assertTrue(claude_triggers, "CLAUDE.md names no trigger documents")
        self.assertEqual(claude_triggers, agents_triggers)

    def test_every_foundation_document_is_session_start_or_trigger(self) -> None:
        named = set(re.findall(r"^@(\S+)$", self.claude, flags=re.MULTILINE))
        named |= set(trigger_paths(self.claude))
        for name in GOVERNING + REFERENCE:
            self.assertIn(f"foundation/{name}", named, f"CLAUDE.md never loads foundation/{name}")

    def test_trigger_table_in_operating_names_every_trigger_document(self) -> None:
        operating = (FOUNDATION / "OPERATING.md").read_text(encoding="utf-8")
        section = operating.split("### 1.1")[1].split("\n## ")[0]
        for path in trigger_paths(self.claude):
            name = path.split("/")[1]
            self.assertIn(f"[{name}]({name})", section, f"OPERATING.md section 1.1 has no trigger for {name}")

    def test_session_start_load_is_within_budget(self) -> None:
        total = len(self.claude.encode("utf-8"))
        for path in re.findall(r"^@(\S+)$", self.claude, flags=re.MULTILINE):
            total += len((REPO / path).read_bytes())
        self.assertLessEqual(total, SESSION_START_BUDGET, f"session-start load is {total} bytes")


class RuleRegister(unittest.TestCase):
    def setUp(self) -> None:
        text = (FOUNDATION / "CONTROLS.md").read_text(encoding="utf-8")
        self.rows = re.findall(r"^\| ([A-Z]{2,3}-\d{2}) \| [^|]+ \| ([^|]+) \|", text, flags=re.MULTILINE)

    def test_rule_ids_are_unique(self) -> None:
        ids = [rule_id for rule_id, _ in self.rows]
        self.assertGreater(len(ids), 40)
        self.assertEqual(len(ids), len(set(ids)), "duplicate rule ID in CONTROLS.md")

    def test_every_rule_points_to_an_existing_home(self) -> None:
        for rule_id, home in self.rows:
            files = re.findall(r"([A-Z][A-Z-]*\.md)", home)
            self.assertTrue(files, f"{rule_id} names no home document")
            for name in files:
                self.assertTrue((FOUNDATION / name).is_file(), f"{rule_id} points to missing {name}")

    def test_control_ranges_in_documents_exist_in_the_register(self) -> None:
        ids = {rule_id for rule_id, _ in self.rows}
        for name in GOVERNING:
            controls = control_table((FOUNDATION / name).read_text(encoding="utf-8")).get("Controls", "")
            for rule_id in re.findall(r"\b[A-Z]{2,3}-\d{2}\b", controls):
                self.assertIn(rule_id, ids, f"{name} cites {rule_id}, which CONTROLS.md does not list")


class StableReferences(unittest.TestCase):
    """Section names and numbers cited across the repository (RULES.md section 9.3)."""

    def text(self, name: str) -> str:
        return (FOUNDATION / name).read_text(encoding="utf-8")

    def test_authorization_anchors(self) -> None:
        text = self.text("AUTHORIZATION.md")
        for heading in ["Tier 1", "Tier 2", "Unlisted actions", "Information classes", "Risk classes"]:
            self.assertRegex(text, rf"(?m)^## \d+\. {heading}", heading)
        tier2 = text.split("Tier 2 — Explicit owner approval required")[1].split("\n## ")[0]
        self.assertEqual(re.findall(r"(?m)^(\d)\. ", tier2), [str(n) for n in range(1, 10)], "Tier 2 items 1 to 9")
        for letter in "abcdef":
            self.assertIn(f"({letter})", text, f"risk-class control ({letter})")

    def test_operating_section_numbers(self) -> None:
        titles = [
            "Starting a session", "Sizing the work", "Engagements", "Tasks", "Branches, commits, and pull requests",
            "Handoffs and resumption", "Working across Claude and ChatGPT/Codex", "Using multiple agents",
            "Evidence labels", "Finishing and reporting", "Learning as we go",
        ]
        text = self.text("OPERATING.md")
        for number, title in enumerate(titles, 1):
            self.assertRegex(text, rf"(?m)^## {number}\. {re.escape(title)}$", f"OPERATING.md section {number}")

    def test_foundation_section_names(self) -> None:
        text = self.text("FOUNDATION.md")
        for name in [
            "Identity and Purpose", "Workflow and Execution", "Assessment of Existing Work",
            "Engineering and Verification", "Handoff Contract", "Skill Research, Engineering & Improvement Division",
            "Repositories, Storage, and Connections", "Staging", "Releases", "Dropbox location",
            "Credentials and confidential material", "Client Service and Communication",
        ]:
            self.assertRegex(text, rf"(?m)^#{{2,3}} [\d.]+ {re.escape(name)}$", name)
        for phrase in ["Preserve sound existing work", "Avoid rigid test percentages"]:
            self.assertIn(phrase, text)

    def test_integrations_and_evaluation_section_names(self) -> None:
        integrations = self.text("INTEGRATIONS.md")
        for name in ["GitHub", "Releases", "Dropbox", "Supabase", "Credentials"]:
            self.assertRegex(integrations, rf"(?m)^#{{2,3}} [\d.]+ {name}$", name)
        evaluation = self.text("EVALUATION.md")
        for name in ["Status ladder", "The evaluation bar", "Re-evaluation"]:
            self.assertRegex(evaluation, rf"(?m)^## \d+\. {name}$", name)


class CitedSections(unittest.TestCase):
    """Every "<DOC>.md section N", "sections N and M", "sections N to M" and "§N, §M" citation in the governing
    documents, entry files and root README, including backtick-wrapped links, names an existing foundation document
    and resolves to a heading in it; detects a renumbered or renamed section, or a misspelled document, left cited."""

    CITATION = re.compile(
        r"\b([A-Z][A-Z-]*)\.md`?(?:\]\([^)]*\))?(?: \"[^\"]+\")? (?:sections?|§)\s?"
        r"(\d+(?:\.\d+)?(?:(?:\s*,\s*|\s+and\s+|\s+to\s+)§?\d+(?:\.\d+)?)*)")

    def sources(self) -> list[Path]:
        return sorted(FOUNDATION.glob("*.md")) + [REPO / "CLAUDE.md", REPO / "AGENTS.md", REPO / "README.md"]

    def test_section_citations_resolve(self) -> None:
        checked = 0
        for source in self.sources():
            text = source.read_text(encoding="utf-8")
            for doc, numbers in self.CITATION.findall(text):
                target = FOUNDATION / f"{doc}.md"
                self.assertTrue(target.is_file(), f"{source.name} cites {doc}.md, which is not in foundation/")
                target_text = target.read_text(encoding="utf-8")
                for number in re.findall(r"\d+(?:\.\d+)?", numbers):
                    heading = rf"(?m)^#{{2,3}} {re.escape(number)}\.? "
                    self.assertRegex(target_text, heading,
                                     f"{source.name} cites {doc}.md section {number}, which has no such heading")
                    checked += 1
        self.assertGreater(checked, 150, "too few section citations found; the pattern may have broken")

    def test_protocol_citations_resolve(self) -> None:
        protocols = (FOUNDATION / "PROTOCOLS.md").read_text(encoding="utf-8")
        defined = set(re.findall(r"(?m)^## (P-\d{2}) ", protocols))
        self.assertEqual(defined, {f"P-0{n}" for n in range(1, 7)})
        for source in self.sources():
            for cited in re.findall(r"\bP-\d{2}\b", source.read_text(encoding="utf-8")):
                self.assertIn(cited, defined, f"{source.name} cites {cited}, which PROTOCOLS.md does not define")


class ExcludedWording(unittest.TestCase):
    def test_governing_documents_omit_excluded_wording(self) -> None:
        excluded = re.compile(r"fortune\s*500|enterprise-grade|best practice", re.IGNORECASE)
        for path in list(FOUNDATION.glob("*.md")) + [REPO / "CLAUDE.md", REPO / "AGENTS.md"]:
            match = excluded.search(path.read_text(encoding="utf-8"))
            self.assertIsNone(match, f"{path.name} contains {match.group(0) if match else ''!r}")


if __name__ == "__main__":
    unittest.main()
