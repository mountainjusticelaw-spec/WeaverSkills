"""Unit and planted-defect tests for governance controls in scripts/validate.py.

Verifies that:
  1. The live repository's foundation/, CLAUDE.md, and AGENTS.md satisfy every
     governance control, version-synchronization, and context-budget rule.
  2. Each planted defect (missing normative file, altered canonical section,
     missing or reordered control attribute, mismatched or duplicate Control ID,
     unversioned foundation edit, CLAUDE.md/AGENTS.md startup drift, missing
     trigger reference, context-budget overflow, and bare RULES/STANDARDS/PROTOCOLS
     dependency in an imported skill) is caught by validate.py, while unrelated
     names such as CODING_STANDARDS.md are not false-flagged.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

REPO = Path(__file__).resolve().parent.parent


class GovernanceControlTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        shutil.copytree(REPO / "foundation", self.root / "foundation")
        shutil.copy2(REPO / "CLAUDE.md", self.root / "CLAUDE.md")
        shutil.copy2(REPO / "AGENTS.md", self.root / "AGENTS.md")
        # Satisfy CLAUDE.md/AGENTS.md/foundation relative links in the minimal copy when validate() runs.
        self.stub_skills = [
            {
                "name": "engagement-handoff",
                "category": "operations",
                "path": "skills/operations/engagement-handoff",
                "version": "0.1.0",
                "status": "drafted",
                "risk": "low",
                "engagement": "firm-wide",
                "source": {"type": "original"},
                "updated": "2026-11-29",
            },
            {
                "name": "institutional-learning",
                "category": "operations",
                "path": "skills/operations/institutional-learning",
                "version": "0.1.0",
                "status": "drafted",
                "risk": "low",
                "engagement": "firm-wide",
                "source": {"type": "original"},
                "updated": "2026-11-29",
            },
        ]
        for stub in ("STATUS.md", "BACKLOG.md", "catalog.json", ".github/workflows/validate.yml"):
            target = self.root / stub
            target.parent.mkdir(parents=True, exist_ok=True)
            if stub == "catalog.json":
                target.write_text(json.dumps({"catalog_version": 1, "skills": self.stub_skills}), encoding="utf-8")
            else:
                target.write_text("# Stub\n", encoding="utf-8")
        for dir_stub in (
            "decisions/0002-operating-conventions.md",
            "decisions/0003-owner-decisions-versus-incorporation.md",
            "decisions/0004-merge-to-main-is-incorporation.md",
            "decisions/0005-dropbox-ai-skills-folder-is-storage.md",
            "decisions/0015-baseline-and-risk-classes.md",
            "decisions/0019-weaver-it-urgent-containment-confirmation.md",
            "decisions/0027-weaver-it-owner-decisions-after-pr74-audits.md",
            "decisions/0028-evaluation-model-metadata-by-session-reference.md",
            "decisions/0029-governance-control-framework.md",
            "decisions/_TEMPLATE.md",
            "handoffs/_TEMPLATE.md",
            "engagements/README.md",
            "engagements/_TEMPLATE/README.md",
            "knowledge/README.md",
            "knowledge/lessons/2026-11-01-dropbox-text-upload-decodes-unicode-escapes.md",
            "knowledge/records/2026-10-31-integration-checks.md",
            "knowledge/records/2026-11-01-dropbox-package-storage.md",
            "sources/README.md",
            "skills/VERIFICATION.md",
            "skills/operations/engagement-handoff/SKILL.md",
            "skills/operations/institutional-learning/SKILL.md",
        ):
            p = self.root / dir_stub
            p.parent.mkdir(parents=True, exist_ok=True)
            if p.parent.name == "decisions" and p.name[0].isdigit():
                p.write_text(f"# {p.name[:4]} — Stub\n", encoding="utf-8")
            elif p.name == "SKILL.md":
                p.write_text(f"---\nname: {p.parent.name}\ndescription: Stub skill.\n---\n\n# Stub\n", encoding="utf-8")
            else:
                p.write_text("# Stub\n", encoding="utf-8")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def governance_errors(self) -> list[str]:
        errors: list[str] = []
        validate.check_governance_controls(self.root, errors)
        return errors

    def test_live_repository_governance_controls_pass(self) -> None:
        errors: list[str] = []
        validate.check_governance_controls(REPO, errors)
        self.assertEqual(errors, [])
        self.assertEqual(validate.validate(self.root), [])

    def test_missing_normative_document_is_caught(self) -> None:
        (self.root / "foundation" / "PROTOCOLS.md").unlink()
        errors = self.governance_errors()
        self.assertTrue(any("foundation/PROTOCOLS.md: missing normative control standard" in e for e in errors), errors)

    def test_altered_canonical_section_order_is_caught(self) -> None:
        rules = self.root / "foundation" / "RULES.md"
        rules.write_text(rules.read_text(encoding="utf-8").replace("## 9. Limitations", "## 9. Scope Notes"), encoding="utf-8")
        errors = self.governance_errors()
        self.assertTrue(any("canonical '##' sections must be" in e for e in errors), errors)

    def test_omitted_control_attribute_is_caught(self) -> None:
        standards = self.root / "foundation" / "STANDARDS.md"
        text = standards.read_text(encoding="utf-8")
        mutated = text.replace("- **Exception Path:**", "- **Waiver Note:**", 1)
        standards.write_text(mutated, encoding="utf-8")
        errors = self.governance_errors()
        self.assertTrue(any("attributes must be" in e for e in errors), errors)

    def test_duplicate_control_id_across_files_is_caught(self) -> None:
        protocols = self.root / "foundation" / "PROTOCOLS.md"
        text = protocols.read_text(encoding="utf-8")
        # Duplicate PRO-GOV-001 on the second protocol block.
        mutated = text.replace("PRO-DOC-002", "PRO-GOV-001")
        protocols.write_text(mutated, encoding="utf-8")
        errors = self.governance_errors()
        self.assertTrue(any("duplicate Control ID 'PRO-GOV-001'" in e for e in errors), errors)

    def test_wrong_control_id_prefix_is_caught(self) -> None:
        rules = self.root / "foundation" / "RULES.md"
        text = rules.read_text(encoding="utf-8")
        rules.write_text(text.replace("GOV-RULE-001", "STD-RULE-001"), encoding="utf-8")
        errors = self.governance_errors()
        self.assertTrue(any("must start with 'GOV-'" in e for e in errors), errors)

    def test_unversioned_foundation_header_drift_is_caught(self) -> None:
        operating = self.root / "foundation" / "OPERATING.md"
        operating.write_text(
            operating.read_text(encoding="utf-8").replace("Version 1.2.0.", "Version 1.9.0.", 1),
            encoding="utf-8",
        )
        errors = self.governance_errors()
        self.assertTrue(any("foundation/OPERATING.md: header says 1.9.0" in e for e in errors), errors)

    def test_entry_point_startup_asymmetry_is_caught(self) -> None:
        claude = self.root / "CLAUDE.md"
        claude.write_text(
            claude.read_text(encoding="utf-8").replace("@foundation/OPERATING.md\n", "@foundation/OPERATING.md\n@foundation/RULES.md\n"),
            encoding="utf-8",
        )
        errors = self.governance_errors()
        self.assertTrue(any("CLAUDE.md and AGENTS.md must list the same ordered every-session foundation files" in e for e in errors), errors)

    def test_missing_trigger_reference_in_agents_md_is_caught(self) -> None:
        agents = self.root / "AGENTS.md"
        agents.write_text(agents.read_text(encoding="utf-8").replace("foundation/PROTOCOLS.md", "foundation/GLOSSARY.md"), encoding="utf-8")
        errors = self.governance_errors()
        self.assertTrue(any("AGENTS.md: must reference 'foundation/PROTOCOLS.md'" in e for e in errors), errors)

    def test_startup_context_budget_overflow_is_caught(self) -> None:
        foundation_doc = self.root / "foundation" / "FOUNDATION.md"
        foundation_doc.write_text(foundation_doc.read_text(encoding="utf-8") + ("x" * 20000), encoding="utf-8")
        errors = self.governance_errors()
        self.assertTrue(any("every-session context is" in e for e in errors), errors)

    def test_portable_boundary_catches_new_governance_files_without_false_positives(self) -> None:
        skill = self.root / "skills" / "general" / "imported-demo"
        skill.mkdir(parents=True)
        (skill / "LICENSE").write_text("MIT\n", encoding="utf-8")
        (skill / "INSPECTION.md").write_text("Inspected.\n", encoding="utf-8")

        def write_pkg(body_line: str) -> list[str]:
            skill_text = f"---\nname: imported-demo\ndescription: Demo imported skill.\n---\n\n# Demo\n{body_line}\n"
            (skill / "SKILL.md").write_text(skill_text, encoding="utf-8")
            files = {}
            for name in ("SKILL.md", "LICENSE"):
                data = (skill / name).read_bytes()
                files[name] = {"upstream_path": name, "sha256": hashlib.sha256(data).hexdigest()}
            (skill / "UPSTREAM.json").write_text(
                json.dumps({"schema": 1, "repository": "https://example.com", "revision": "abc", "license_file": "LICENSE", "files": files}),
                encoding="utf-8",
            )
            (self.root / "catalog.json").write_text(
                json.dumps({
                    "catalog_version": 1,
                    "skills": [
                        *self.stub_skills,
                        {
                            "name": "imported-demo",
                            "category": "general",
                            "path": "skills/general/imported-demo",
                            "version": "0.1.0",
                            "status": "structurally-checked",
                            "risk": "low",
                            "engagement": "firm-wide",
                            "source": {"type": "upstream", "url": "https://example.com", "revision": "abc", "license": "MIT"},
                            "updated": "2026-11-29",
                        },
                    ],
                }),
                encoding="utf-8",
            )
            return validate.validate(self.root)

        # Unrelated project filenames like CODING_STANDARDS.md must pass cleanly.
        self.assertEqual(write_pkg("Read `CODING_STANDARDS.md` when reviewing a repository."), [])
        # Bare repository governance filenames must be caught.
        for gov_name in ("RULES.md", "STANDARDS.md", "PROTOCOLS.md"):
            with self.subTest(gov_name=gov_name):
                errs = write_pkg(f"Follow {gov_name} for exceptions.")
                self.assertTrue(any(f"relies on repository governance '{gov_name}'" in e for e in errs), errs)


if __name__ == "__main__":
    unittest.main()
