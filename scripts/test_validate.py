"""Tests for scripts/validate.py.

Run: python3 -m unittest discover -s scripts -p "test_*.py"
"""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import upstream  # noqa: E402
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

    def write_upstream_manifest(self, **overrides) -> dict:
        (self.skill / "LICENSE").write_text("MIT License\n", encoding="utf-8")
        files = {}
        for local in ("SKILL.md", "references/guide.md", "LICENSE"):  # upstream.py hashes the license too
            data = (self.skill / local).read_bytes()
            files[local] = {"upstream_path": f"skills/demo-skill/{local}", "sha256": hashlib.sha256(data).hexdigest()}
        manifest = {"schema": 1, "repository": "https://example.com", "revision": "abc123",
                    "license_file": "LICENSE", "files": files}
        manifest.update(overrides)
        (self.skill / "UPSTREAM.json").write_text(json.dumps(manifest), encoding="utf-8")
        return manifest

    UPSTREAM = {"type": "upstream", "url": "https://example.com", "revision": "abc123", "license": "MIT"}

    def test_inspected_upstream_requires_inspection_record(self):
        self.write_upstream_manifest()
        self.write_catalog([entry(status="inspected", source=self.UPSTREAM)])
        self.assert_error("requires INSPECTION.md")
        (self.skill / "INSPECTION.md").write_text("Read SKILL.md and scripts.\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_upstream_requires_manifest_and_license(self):
        self.write_catalog([entry(status="retrieved", source=self.UPSTREAM)])
        self.assert_error("requires UPSTREAM.json")
        self.write_upstream_manifest()
        (self.skill / "LICENSE").unlink()
        self.assert_error("license file 'LICENSE' is missing")

    def test_upstream_revision_must_match_catalog(self):
        self.write_upstream_manifest(revision="def456")
        self.write_catalog([entry(status="retrieved", source=self.UPSTREAM)])
        self.assert_error("revision does not match")

    def test_undeclared_upstream_modification_fails(self):
        self.write_upstream_manifest()
        self.write_catalog([entry(status="retrieved", source=self.UPSTREAM)])
        self.assertEqual(self.errors(), [])
        (self.skill / "references" / "guide.md").write_text("Edited.\n", encoding="utf-8")
        self.assert_error("source.modified is not true: ['references/guide.md']")

    def test_declared_modification_requires_changes_naming_each_file(self):
        self.write_upstream_manifest()
        (self.skill / "references" / "guide.md").write_text("Edited.\n", encoding="utf-8")
        self.write_catalog([entry(status="retrieved", source=dict(self.UPSTREAM, modified=True))])
        self.assert_error("source.modified requires CHANGES.md")
        (self.skill / "CHANGES.md").write_text("Changed SKILL.md wording.\n", encoding="utf-8")
        self.assert_error("does not mention changed files ['references/guide.md']")
        (self.skill / "CHANGES.md").write_text("references/guide.md: clarified.\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_declared_modification_with_no_change_fails(self):
        self.write_upstream_manifest()
        self.write_catalog([entry(status="retrieved", source=dict(self.UPSTREAM, modified=True))])
        self.assert_error("every file matches upstream")

    def test_unlisted_file_in_upstream_package_counts_as_change(self):
        self.write_upstream_manifest()
        self.write_catalog([entry(status="retrieved", source=self.UPSTREAM)])
        (self.skill / "helper.sh").write_text("#!/bin/sh\necho added\n", encoding="utf-8")
        self.assert_error("source.modified is not true: ['helper.sh']")
        # Firm-added records are exempt; anything else under evals/ is not.
        (self.skill / "helper.sh").unlink()
        (self.skill / "INSPECTION.md").write_text("Read everything.\n", encoding="utf-8")
        (self.skill / "evals").mkdir()
        (self.skill / "evals" / "cases.md").write_text("cases\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])
        (self.skill / "evals" / "run.sh").write_text("echo x\n", encoding="utf-8")
        self.assert_error("source.modified is not true: ['evals/run.sh']")

    def test_reserved_word_in_name_fails(self):
        md = SKILL_MD.replace("demo-skill", "claude-helper")
        target = self.root / "skills" / "general" / "claude-helper"
        target.mkdir(parents=True)
        (target / "SKILL.md").write_text(md.replace("See [guide](references/guide.md).", ""), encoding="utf-8")
        self.write_catalog([entry(), entry(name="claude-helper", path="skills/general/claude-helper")])
        self.assert_error("reserved word(s) ['claude']")

    def test_additional_secret_formats_detected(self):
        samples = {
            "Google API key": "AIza" + "S" * 35,
            "Stripe live key": "sk_" + "live_" + "5" * 24,
            "Supabase secret key": "sb_" + "secret_" + "Q" * 32,
            "OpenAI-style API key": "sk-" + "proj-" + "ab_cd-" + "E" * 60,
        }
        for label, value in samples.items():
            with self.subTest(label=label):
                (self.root / "cfg.txt").write_text(f"K={value}\n", encoding="utf-8")
                self.assert_error(f"possible {label}")

    def test_gitignored_secret_file_is_not_scanned_in_a_git_repo(self):
        key = "sk-" + "ant-" + "b" * 30
        (self.root / ".gitignore").write_text(".env\n", encoding="utf-8")
        (self.root / ".env").write_text(f"ANTHROPIC_API_KEY={key}\n", encoding="utf-8")
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.assertEqual(self.errors(), [])
        # An untracked, non-ignored file would be committed by `git add .`, so it is scanned.
        (self.root / "notes.txt").write_text(f"{key}\n", encoding="utf-8")
        self.assert_error("notes.txt:1: possible Anthropic API key")

    def test_evidence_paths_must_exist(self):
        self.write_catalog([entry(evidence=["skills/general/demo-skill/INSPECTION.md"])])
        self.assert_error("evidence path")

    def test_block_scalar_description_is_parsed(self):
        folded = SKILL_MD.replace("description: Use when demonstrating the validator.",
                                  "description: >\n  Use when demonstrating\n  the validator.")
        (self.skill / "SKILL.md").write_text(folded, encoding="utf-8")
        self.assertEqual(self.errors(), [])
        front = validate.parse_frontmatter(folded)
        self.assertEqual(front["description"], "Use when demonstrating the validator.")
        bad = folded.replace("the validator.", "the <validator>.")
        (self.skill / "SKILL.md").write_text(bad, encoding="utf-8")
        self.assert_error("angle brackets")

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


class UpstreamToolTests(unittest.TestCase):
    """End-to-end: retrieve from a throwaway git repository, validate, then diff."""

    def test_retrieve_validate_and_diff(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            clone = tmp / "upstream"
            pkg = clone / "skills" / "demo-skill"
            (pkg / "references").mkdir(parents=True)
            (pkg / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
            (pkg / "references" / "guide.md").write_text("Guide.\n", encoding="utf-8")
            (clone / "LICENSE").write_text("MIT License\n", encoding="utf-8")
            (clone / "CHECKLIST.md").write_text("Checklist.\n", encoding="utf-8")
            run = lambda *a: subprocess.run(["git", "-C", str(clone), *a], check=True, capture_output=True)
            subprocess.run(["git", "init", "-q", str(clone)], check=True)
            run("add", "-A")
            run("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init")
            sha = run("rev-parse", "HEAD").stdout.decode().strip()

            root = tmp / "repo"
            dest = root / "skills" / "general" / "demo-skill"
            code = upstream.main(["upstream.py", "retrieve", "--clone", str(clone), "--repo", "https://example.com",
                                  "--revision", sha[:7], "--path", "skills/demo-skill", "--dest", str(dest),
                                  "--license-from", "LICENSE", "--extra", "CHECKLIST.md=references/checklist.md",
                                  "--date", "2026-10-31"])
            self.assertEqual(code, 0)
            manifest = json.loads((dest / "UPSTREAM.json").read_text())
            self.assertEqual(manifest["revision"], sha)  # short hash resolved to full SHA
            self.assertEqual(manifest["license_file"], "LICENSE")
            self.assertEqual(manifest["files"]["references/checklist.md"]["upstream_path"], "CHECKLIST.md")

            source = {"type": "upstream", "url": "https://example.com", "revision": sha, "license": "MIT"}
            catalog = {"catalog_version": 1, "skills": [entry(status="retrieved", source=source)]}
            (root / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")
            self.assertEqual(validate.validate(root), [])

            (dest / "SKILL.md").write_text(SKILL_MD.replace("# Demo", "# Demo (adapted)"), encoding="utf-8")
            import contextlib, io
            buffer = io.StringIO()
            with contextlib.redirect_stdout(buffer):
                upstream.main(["upstream.py", "diff", "--clone", str(clone), "--dest", str(dest)])
            self.assertIn("+# Demo (adapted)", buffer.getvalue())
            self.assertIn("-# Demo", buffer.getvalue())


if __name__ == "__main__":
    unittest.main()
