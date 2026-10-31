"""Tests for scripts/validate.py.

Run: python3 -m unittest discover -s scripts -p "test_*.py"
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate  # noqa: E402

SKILL_MD = """---
name: demo-skill
description: Use when demonstrating the validator.
---

# Demo
See [guide](references/guide.md).
"""


def entry(**overrides) -> dict:
    base = {
        "name": "demo-skill",
        "category": "general",
        "path": "skills/general/demo-skill",
        "version": "0.1.0",
        "status": "drafted",
        "engagement": "firm-wide",
        "source": {"type": "original"},
        "updated": "2026-10-31",
    }
    base.update(overrides)
    return base


class ValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.skill = self.root / "skills" / "general" / "demo-skill"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
        (self.skill / "references" / "guide.md").write_text("Guide.\n", encoding="utf-8")
        self.write_catalog([entry()])

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write_catalog(self, skills: list[dict]) -> None:
        catalog = {"catalog_version": 1, "skills": skills}
        (self.root / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")

    def errors(self) -> list[str]:
        return validate.validate(self.root)

    def assert_error(self, fragment: str) -> None:
        errors = self.errors()
        self.assertTrue(any(fragment in e for e in errors), f"expected '{fragment}' in {errors}")

    def test_valid_repository_passes(self):
        self.assertEqual(self.errors(), [])

    def test_empty_catalog_passes(self):
        (self.skill / "SKILL.md").unlink()
        self.write_catalog([])
        self.assertEqual(self.errors(), [])

    def test_orphan_skill_folder_fails(self):
        self.write_catalog([])
        self.assert_error("has no catalog.json entry")

    def test_catalog_entry_without_folder_fails(self):
        self.write_catalog([entry(), entry(name="ghost-skill", path="skills/general/ghost-skill")])
        self.assert_error("ghost-skill/SKILL.md not found")

    def test_name_mismatch_fails(self):
        (self.skill / "SKILL.md").write_text(SKILL_MD.replace("name: demo-skill", "name: other"), encoding="utf-8")
        self.assert_error("must equal 'demo-skill'")

    def test_missing_frontmatter_fails(self):
        (self.skill / "SKILL.md").write_text("# No frontmatter\n", encoding="utf-8")
        self.assert_error("lacks '---' delimited frontmatter")

    def test_angle_brackets_in_description_fail(self):
        bad = SKILL_MD.replace("demonstrating the validator", "a <tag>")
        (self.skill / "SKILL.md").write_text(bad, encoding="utf-8")
        self.assert_error("angle brackets")

    def test_unknown_frontmatter_field_fails(self):
        bad = SKILL_MD.replace("description:", "version: 1\ndescription:")
        (self.skill / "SKILL.md").write_text(bad, encoding="utf-8")
        self.assert_error("outside the Agent Skills spec: ['version']")

    def test_spec_optional_fields_and_nested_metadata_pass(self):
        good = SKILL_MD.replace(
            "description:",
            "license: Apache-2.0\ncompatibility: Requires git\nmetadata:\n  author: firm\n  tier: one\ndescription:",
        )
        (self.skill / "SKILL.md").write_text(good, encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_overlong_name_fails(self):
        long_name = "a" * 65
        skill = self.root / "skills" / "general" / long_name
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text(SKILL_MD.replace("demo-skill", long_name).replace(
            "See [guide](references/guide.md).", ""), encoding="utf-8")
        self.write_catalog([entry(), entry(name=long_name, path=f"skills/general/{long_name}")])
        self.assert_error("name is 65 chars (max 64)")

    def test_bad_status_and_version_fail(self):
        self.write_catalog([entry(status="done", version="1.0")])
        errors = self.errors()
        self.assertTrue(any("not semver" in e for e in errors), errors)
        self.assertTrue(any("status 'done'" in e for e in errors), errors)

    def test_upstream_requires_provenance(self):
        self.write_catalog([entry(source={"type": "upstream", "url": "https://example.com"})])
        self.assert_error("requires source.revision")
        self.assert_error("requires source.license")

    def test_inspected_upstream_requires_inspection_record(self):
        source = {"type": "upstream", "url": "https://example.com", "revision": "abc123", "license": "MIT"}
        self.write_catalog([entry(status="inspected", source=source)])
        self.assert_error("requires INSPECTION.md")
        (self.skill / "INSPECTION.md").write_text("Read SKILL.md and scripts.\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_evaluated_requires_recorded_run(self):
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("requires evals/cases.md")
        evals = self.skill / "evals"
        evals.mkdir()
        (evals / "cases.md").write_text("| A1 | x | yes | yes |\n", encoding="utf-8")
        (evals / "results.md").write_text("<!--\n## Run 2026-01-01\n-->\n", encoding="utf-8")
        self.assert_error("no recorded '## Run' section")
        (evals / "results.md").write_text("## Run 2026-10-31\n| A1 | pass | |\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_installed_requires_installed_in(self):
        evals = self.skill / "evals"
        evals.mkdir()
        (evals / "cases.md").write_text("cases\n", encoding="utf-8")
        (evals / "results.md").write_text("## Run 2026-10-31\n", encoding="utf-8")
        self.write_catalog([entry(status="installed")])
        self.assert_error("non-empty installed_in")

    def test_broken_relative_link_fails(self):
        (self.skill / "references" / "guide.md").unlink()
        self.assert_error("broken link 'references/guide.md'")

    def test_links_in_code_and_comments_are_ignored(self):
        doc = "Example: `[x](missing.md)`\n<!-- [y](gone.md) -->\n```\n[z](nope.md)\n```\n"
        (self.root / "NOTES.md").write_text(doc, encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_claude_md_import_must_resolve(self):
        (self.root / "CLAUDE.md").write_text("@foundation/FOUNDATION.md\n", encoding="utf-8")
        self.assert_error("broken link 'foundation/FOUNDATION.md'")

    def test_secret_detected(self):
        fake_key = "sk-" + "ant-" + "a" * 30  # built at runtime so this file is not itself flagged
        (self.root / "config.txt").write_text(f"KEY={fake_key}\n", encoding="utf-8")
        self.assert_error("possible Anthropic API key")

    def test_private_key_detected(self):
        block = "-----BEGIN " + "PRIVATE KEY-----"
        (self.root / "id.txt").write_text(block + "\n", encoding="utf-8")
        self.assert_error("possible Private key block")

    def test_wrong_depth_skill_fails(self):
        stray = self.root / "skills" / "stray"
        stray.mkdir()
        (stray / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
        self.assert_error("skills must be at skills/<category>/<skill>/SKILL.md")


if __name__ == "__main__":
    unittest.main()
