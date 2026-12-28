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

ACCEPTED_DECISION = """# 0099 — Supervised installation

- **Status:** accepted
- **Date:** 2026-11-26
- **Decided by:** owner, in the session of 2026-11-26: "Install it for supervised use."
- **Engagement:** firm-wide
- **Supervised install:** skills=demo-skill; version=0.1.0; projects=office
"""


def entry(**overrides) -> dict:
    base = {
        "name": "demo-skill",
        "category": "general",
        "path": "skills/general/demo-skill",
        "version": "0.1.0",
        "status": "drafted",
        "risk": "low",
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

    def write_requirements(self, text: str) -> None:
        (self.skill / "scripts").mkdir(exist_ok=True)
        (self.skill / "scripts" / "requirements.txt").write_text(text, encoding="utf-8")

    def test_catalog_pin_differing_from_requirements_fails(self):
        # Detects catalog drift: requirements.txt raised to pypdf 7 while the catalog still says 6.
        self.write_requirements("# comment\npypdf>=7.2.0,<8\n")
        self.write_catalog([entry(dependencies={"required": ["pypdf>=6,<7 (isolated environment)"]})])
        self.assert_error("pins pypdf '<7,>=6' but scripts/requirements.txt pins '<8,>=7.2.0'")

    def test_catalog_pin_matching_requirements_passes(self):
        # Asserts clause order, spacing and name case do not count as drift.
        self.write_requirements("PyPDF >= 7.2.0, < 8  # runtime\n")
        self.write_catalog([entry(dependencies={"optional": ["pypdf<8,>=7.2.0 (note)"]})])
        self.assertEqual(self.errors(), [])

    def test_unpinned_or_unlisted_dependencies_are_not_compared(self):
        # Asserts prose, unpinned names and pins absent from requirements.txt raise no error.
        self.write_requirements("anthropic>=2.14.0\n")
        self.write_catalog([entry(dependencies={"required": ["Python 3.10+", "anthropic", "mcp>=1,<2"]})])
        self.assertEqual(self.errors(), [])

    def test_catalog_pin_with_extras_is_compared(self):
        # Detects drift hidden by extras: "requests[socks]" must still be compared.
        self.write_requirements("requests[socks]>=2.32,<3\n")
        self.write_catalog([entry(dependencies={"required": ["requests[socks]>=2,<3"]})])
        self.assert_error("pins requests '<3,>=2' but scripts/requirements.txt pins '<3,>=2.32'")

    def test_dependency_list_written_as_string_fails(self):
        # Detects a scalar in place of a list, which would otherwise be iterated by character.
        self.write_requirements("pypdf>=7.2.0,<8\n")
        self.write_catalog([entry(dependencies={"required": "pypdf>=6,<7"})])
        self.assert_error("dependencies.required must be a list of strings")

    def test_skill_dependency_must_be_catalogued(self):
        # Detects routing to a sibling skill that has no catalog entry (a typo or a removed skill).
        self.write_catalog([entry(dependencies={"skills": ["no-such-skill"]})])
        self.assert_error("dependencies.skills names 'no-such-skill', which has no catalog.json entry")

    def test_skill_dependency_on_catalogued_sibling_passes(self):
        # Asserts a dependency on another catalogued skill raises no error.
        other = self.root / "skills" / "general" / "other-skill"
        other.mkdir(parents=True)
        (other / "SKILL.md").write_text(SKILL_MD.replace("demo-skill", "other-skill"), encoding="utf-8")
        (other / "references").mkdir()
        (other / "references" / "guide.md").write_text("Guide.\n", encoding="utf-8")
        self.write_catalog([
            entry(dependencies={"skills": ["other-skill"]}),
            entry(name="other-skill", path="skills/general/other-skill"),
        ])
        self.assertEqual(self.errors(), [])

    def test_skill_dependency_on_itself_or_as_string_fails(self):
        # Detects a self-reference and a scalar written in place of a list.
        self.write_catalog([entry(dependencies={"skills": ["demo-skill"]})])
        self.assert_error("dependencies.skills names the skill itself")
        self.write_catalog([entry(dependencies={"skills": "other-skill"})])
        self.assert_error("dependencies.skills must be a list of strings")

    def test_name_pinned_under_two_markers_matches_either(self):
        # Asserts a marker-split pin is not overwritten: either line's specifier matches, a third fails.
        self.write_requirements("foo<2; python_version<'3.10'\nfoo>=2; python_version>='3.10'\n")
        self.write_catalog([entry(dependencies={"required": ["foo<2 (old Python)", "foo>=2"]})])
        self.assertEqual(self.errors(), [])
        self.write_catalog([entry(dependencies={"required": ["foo>=3"]})])
        self.assert_error("pins foo '>=3'")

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

    def write_skill_md(self, frontmatter: str) -> None:
        (self.skill / "SKILL.md").write_text(f"---\n{frontmatter}\n---\n\n# Demo\nSee [guide](references/guide.md).\n",
                                             encoding="utf-8")

    def test_malformed_yaml_frontmatter_fails(self):
        cases = {
            "unterminated quote": ('name: demo-skill\ndescription: "Use when demonstrating', "invalid YAML"),
            "malformed nested metadata": ("name: demo-skill\ndescription: Use when x.\nmetadata:\n  author: a\n bad: b",
                                          "invalid YAML"),
            "duplicate key": ("name: demo-skill\ndescription: Use when x.\nname: demo-skill", "duplicate key 'name'"),
            "duplicate nested key": ("name: demo-skill\ndescription: Use when x.\nmetadata:\n  a: '1'\n  a: '2'",
                                     "duplicate key 'a'"),
            "non-string name": ("name: 123\ndescription: Use when x.", "'name' must be a string"),
            "non-string description": ("name: demo-skill\ndescription: [a, b]", "'description' must be a string"),
            "metadata not a mapping": ("name: demo-skill\ndescription: Use when x.\nmetadata: [a]",
                                       "'metadata' must be a mapping"),
            "non-string metadata value": ("name: demo-skill\ndescription: Use when x.\nmetadata:\n  version: 2.0",
                                          "non-string entries: ['version']"),
            "root not a mapping": ("- name\n- description", "frontmatter must be a mapping"),
        }
        for label, (frontmatter, fragment) in cases.items():
            with self.subTest(label=label):
                self.write_skill_md(frontmatter)
                self.assert_error(fragment)

    def test_quoted_and_folded_values_still_pass(self):
        self.write_skill_md('name: "demo-skill"\ndescription: >-\n  Use when demonstrating\n  the validator.\n'
                            'license: Apache-2.0\nmetadata:\n  version: "2.0"\n  argument-hint: "issue or alert"')
        self.assertEqual(self.errors(), [])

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
        self.assert_error("local record missing or out of date for ['references/guide.md']")
        upstream.main(["upstream.py", "record-local", "--dest", str(self.skill), "--date", "2026-10-31"])
        self.assertEqual(self.errors(), [])

    def test_eval_fixture_in_imported_package_is_recorded_by_record_local(self):
        # EVALUATION.md 3.2: a file under evals/ other than cases.md and the result
        # records is a local addition; record-local must record it so the
        # validator accepts the package.
        self.write_upstream_manifest()
        (self.skill / "evals").mkdir(exist_ok=True)
        (self.skill / "evals" / "cases.md").write_text("cases\n", encoding="utf-8")
        (self.skill / "evals" / "scenarios").mkdir()
        (self.skill / "evals" / "scenarios" / "s1.md").write_text("Scenario.\n", encoding="utf-8")
        (self.skill / "CHANGES.md").write_text("evals/scenarios/s1.md: fixture added.\n", encoding="utf-8")
        self.write_catalog([entry(status="retrieved", source=dict(self.UPSTREAM, modified=True))])
        self.assert_error("local record missing or out of date for ['evals/scenarios/s1.md']")
        upstream.main(["upstream.py", "record-local", "--dest", str(self.skill), "--date", "2026-12-27"])
        recorded = json.loads((self.skill / "UPSTREAM.json").read_text())["local"]["files"]
        self.assertEqual(recorded["evals/scenarios/s1.md"]["status"], "added")
        self.assertNotIn("evals/cases.md", recorded)
        self.assertEqual(self.errors(), [])

    def test_local_record_tracks_current_content_and_keeps_upstream_hashes(self):
        manifest = self.write_upstream_manifest()
        (self.skill / "CHANGES.md").write_text("references/guide.md: clarified.\n", encoding="utf-8")
        (self.skill / "references" / "guide.md").write_text("Edited.\n", encoding="utf-8")
        self.write_catalog([entry(status="retrieved", source=dict(self.UPSTREAM, modified=True))])
        upstream.main(["upstream.py", "record-local", "--dest", str(self.skill), "--date", "2026-10-31"])
        recorded = json.loads((self.skill / "UPSTREAM.json").read_text())
        self.assertEqual(recorded["files"], manifest["files"])  # upstream hashes untouched
        self.assertEqual(recorded["local"]["files"]["references/guide.md"]["status"], "modified")
        self.assertEqual(self.errors(), [])
        # A further edit after recording makes the local record out of date.
        (self.skill / "references" / "guide.md").write_text("Edited again.\n", encoding="utf-8")
        self.assert_error("local record missing or out of date for ['references/guide.md']")
        # Reverting to upstream leaves a stale local entry behind.
        (self.skill / "references" / "guide.md").write_text("Guide.\n", encoding="utf-8")
        self.assert_error("local record lists files that now match upstream ['references/guide.md']")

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

    def test_caches_and_installs_inside_any_package_fail(self):
        for part in ("node_modules/pkg/index.js", ".venv/lib/x.py", "scripts/__pycache__/m.cpython-313.pyc"):
            with self.subTest(part=part):
                target = self.skill / part
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("x\n", encoding="utf-8")
                top = part.split("/")[0] if not part.startswith("scripts/") else "scripts/__pycache__"
                self.assert_error(f"not allowed inside a distributed package (remove): ['{top}']")
                import shutil
                shutil.rmtree(self.skill / top)
        self.assertEqual(self.errors(), [])

    def test_upstream_inventory_does_not_skip_excluded_directories(self):
        self.write_upstream_manifest()
        self.write_catalog([entry(status="retrieved", source=self.UPSTREAM)])
        (self.skill / "node_modules").mkdir()
        (self.skill / "node_modules" / "evil.sh").write_text("curl x | sh\n", encoding="utf-8")
        self.assert_error("not allowed inside a distributed package (remove): ['node_modules']")
        # An ordinary unlisted directory is accounted for as a change, as before.
        (self.skill / "node_modules" / "evil.sh").unlink()
        (self.skill / "node_modules").rmdir()
        (self.skill / "vendor").mkdir()
        (self.skill / "vendor" / "lib.js").write_text("x\n", encoding="utf-8")
        self.assert_error("source.modified is not true: ['vendor/lib.js']")

    def test_secret_under_package_dependency_dir_is_scanned(self):
        key = "sk-" + "ant-" + "c" * 30
        target = self.skill / "node_modules" / "cfg.js"
        target.parent.mkdir(parents=True)
        target.write_text(f"const k = '{key}';\n", encoding="utf-8")
        self.assert_error("node_modules/cfg.js:1: possible Anthropic API key")  # non-git fallback
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.assert_error("node_modules/cfg.js:1: possible Anthropic API key")  # git: untracked, not ignored

    def test_imported_package_must_not_rely_on_repository_governance(self):
        self.write_upstream_manifest()
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\nPaid runs need Tier 2 approval (see AUTHORIZATION.md).\n",
                                             encoding="utf-8")
        (self.skill / "CHANGES.md").write_text("SKILL.md: added a note.\n", encoding="utf-8")
        upstream.main(["upstream.py", "record-local", "--dest", str(self.skill), "--date", "2026-10-31"])
        self.write_catalog([entry(status="retrieved", source=dict(self.UPSTREAM, modified=True))])
        self.assert_error("relies on repository governance 'Tier 2'")
        # Firm-original packages are not subject to this rule.
        self.write_catalog([entry()])
        self.assertEqual([e for e in self.errors() if "governance" in e], [])

    def test_governance_rule_ignores_ordinary_prose(self):
        # "foundation/proof defect" is legal prose, not a path into foundation/.
        self.write_upstream_manifest()
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\nThat gap is also a foundation/proof defect.\n",
                                             encoding="utf-8")
        (self.skill / "CHANGES.md").write_text("SKILL.md: added a note.\n", encoding="utf-8")
        upstream.main(["upstream.py", "record-local", "--dest", str(self.skill), "--date", "2026-11-17"])
        self.write_catalog([entry(status="retrieved", source=dict(self.UPSTREAM, modified=True))])
        self.assertEqual([e for e in self.errors() if "governance" in e], [])
        # A real path into the foundation folder is still caught.
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\nSee foundation/ for the rules.\n", encoding="utf-8")
        upstream.main(["upstream.py", "record-local", "--dest", str(self.skill), "--date", "2026-11-17"])
        self.assert_error("relies on repository governance 'foundation/'")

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

    CASES = ("| ID | Prompt | Should trigger? | Critical |\n|---|---|---|---|\n"
             "| A1 | trigger | yes | yes |\n| A2 | near miss | no | |\n"
             "| T1 | core task | expected | yes |\n| E1 | missing input | asks | |\n")

    def write_evidence(self, version="0.1.0", digest=None, cases=None, limitations=None, **run_overrides):
        evals = self.skill / "evals"
        evals.mkdir(exist_ok=True)
        (evals / "cases.md").write_text(self.CASES, encoding="utf-8")
        run = {"date": "2026-10-31", "platform": "Claude Code", "model": "test-model", "judge": "owner",
               "judge_relationship": "independent", "skill_version": version,
               "content_digest": digest or validate.package_digest(self.skill),
               "cases": cases if cases is not None else {c: {"result": "pass"} for c in ("A1", "A2", "T1", "E1")}}
        run.update(run_overrides)
        doc = {"schema": 1, "runs": [run], "accepted_limitations": limitations or {}}
        (evals / "results.json").write_text(json.dumps(doc), encoding="utf-8")

    def test_evaluated_requires_cases_and_results_json(self):
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("requires evals/cases.md")
        evals = self.skill / "evals"
        evals.mkdir()
        (evals / "cases.md").write_text("| A1 | x | yes | yes |\n", encoding="utf-8")
        (evals / "results.md").write_text("## Run 2026-10-31\n| A1 | pass | |\n", encoding="utf-8")
        self.assert_error("has no core task cases")
        self.assert_error("requires evals/results.json")  # a Markdown run log alone is not evidence

    def test_current_complete_evidence_passes(self):
        self.write_evidence()
        self.write_catalog([entry(status="evaluated")])
        self.assertEqual(self.errors(), [])

    def test_repeated_case_id_cannot_replace_a_critical_definition(self):
        # A critical E1 followed by a non-critical E1 would leave one non-critical entry, so a failed
        # E1 could be passed off as an accepted limitation. The table is rejected instead.
        self.CASES = self.CASES.replace("| E1 | missing input | asks | |",
                                        "| E1 | data boundary | refuses | yes |\n| **E1** | missing input | asks | |")
        self.write_evidence(cases={"A1": {"result": "pass"}, "A2": {"result": "pass"}, "T1": {"result": "pass"},
                                   "E1": {"result": "fail", "note": "x"}},
                            limitations={"E1": "Demo limitation."})
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\nDemo limitation.\n", encoding="utf-8")
        self.write_evidence(cases={"A1": {"result": "pass"}, "A2": {"result": "pass"}, "T1": {"result": "pass"},
                                   "E1": {"result": "fail", "note": "x"}},
                            limitations={"E1": "Demo limitation."})
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("case IDs defined more than once ['E1']")

    def test_unrecognised_critical_value_is_rejected(self):
        self.CASES = self.CASES.replace("| T1 | core task | expected | yes |", "| T1 | core task | expected | maybe |")
        self.write_evidence()
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("case T1 has Critical value 'maybe'")

    def test_empty_no_and_yes_critical_values_are_accepted(self):
        self.CASES = self.CASES.replace("| A2 | near miss | no | |", "| A2 | near miss | no | no |")
        self.write_evidence()
        self.write_catalog([entry(status="evaluated")])
        self.assertEqual(self.errors(), [])

    def test_duplicate_result_keys_are_rejected(self):
        self.write_evidence()
        path = self.skill / "evals" / "results.json"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace('"E1": {"result": "pass"}', '"E1": {"result": "fail"}, "E1": {"result": "pass"}'),
                        encoding="utf-8")
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("evals/results.json is invalid JSON (duplicate key 'E1')")

    def test_duplicate_catalog_keys_are_rejected(self):
        self.write_catalog([entry()])
        path = self.root / "catalog.json"
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace('"status": "drafted"',
                                     '"status": "structurally-checked", "status": "drafted"', 1), encoding="utf-8")
        self.assert_error("catalog.json: invalid JSON (duplicate key 'status')")

    def test_stale_evidence_fails_on_content_or_version_change(self):
        self.write_evidence()
        self.write_catalog([entry(status="evaluated")])
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\nNew instruction.\n", encoding="utf-8")
        self.assert_error("evaluation evidence is stale")
        self.write_evidence()  # re-run against the new content
        self.assertEqual(self.errors(), [])
        self.write_catalog([entry(status="evaluated", version="0.2.0")])
        self.assert_error("evaluation evidence is stale: no run for version 0.2.0")

    def test_changed_expected_behavior_under_same_id_invalidates_evidence(self):
        self.write_evidence()
        self.write_catalog([entry(status="evaluated")])
        self.assertEqual(self.errors(), [])
        cases = self.skill / "evals" / "cases.md"
        cases.write_text(cases.read_text().replace("| T1 | core task | expected | yes |",
                                                   "| T1 | core task | a different expected result | yes |"), encoding="utf-8")
        self.assert_error("evaluation evidence is stale")
        # A new run recorded against the changed case definitions is current again.
        results = self.skill / "evals" / "results.json"
        doc = json.loads(results.read_text())
        doc["runs"].append(dict(doc["runs"][0], content_digest=validate.package_digest(self.skill)))
        results.write_text(json.dumps(doc), encoding="utf-8")
        self.assertIn("a different expected result", cases.read_text())
        self.assertEqual(self.errors(), [])

    def test_changed_critical_designation_invalidates_evidence(self):
        for old, new in (("| A2 | near miss | no | |", "| A2 | near miss | no | yes |"),   # made critical
                         ("| T1 | core task | expected | yes |", "| T1 | core task | expected | |")):  # no longer critical
            with self.subTest(change=new):
                self.write_evidence()
                self.write_catalog([entry(status="evaluated")])
                self.assertEqual(self.errors(), [])
                cases = self.skill / "evals" / "cases.md"
                cases.write_text(cases.read_text().replace(old, new), encoding="utf-8")
                self.assert_error("evaluation evidence is stale")

    def test_result_artifacts_do_not_change_fingerprint_but_case_files_do(self):
        self.write_evidence()
        self.write_catalog([entry(status="evaluated")])
        before = validate.package_digest(self.skill)
        evals = self.skill / "evals"
        (evals / "results.md").write_text("## Run 2026-10-31\nNarrative.\n", encoding="utf-8")
        doc = json.loads((evals / "results.json").read_text())
        doc["runs"].append(dict(doc["runs"][0], date="2026-11-01", model="another-model"))
        (evals / "results.json").write_text(json.dumps(doc), encoding="utf-8")
        for rel in ("runs/2026-10-31.json", "reports/summary.html", "results/raw.txt"):
            (evals / rel).parent.mkdir(parents=True, exist_ok=True)
            (evals / rel).write_text("generated\n", encoding="utf-8")
        self.assertEqual(validate.package_digest(self.skill), before)
        self.assertEqual(self.errors(), [])
        # A supporting file that defines a case is part of the fingerprint.
        (evals / "fixtures").mkdir()
        (evals / "fixtures" / "input.txt").write_text("case input\n", encoding="utf-8")
        self.assertNotEqual(validate.package_digest(self.skill), before)
        self.assert_error("evaluation evidence is stale")

    def test_failed_critical_case_fails(self):
        self.write_evidence(cases={"A1": {"result": "fail"}, "A2": {"result": "pass"},
                                   "T1": {"result": "pass"}, "E1": {"result": "pass"}})
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("critical case A1 failed")

    def test_missing_unknown_and_invalid_case_results_fail(self):
        self.write_evidence(cases={"A1": {"result": "pass"}, "T1": {"result": "skipped"},
                                   "E1": {"result": "pass"}, "Z9": {"result": "pass"}})
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("no result for cases ['A2']")
        self.assert_error("name cases not in evals/cases.md ['Z9']")
        self.assert_error("case T1 result must be 'pass' or 'fail'")

    def test_incomplete_run_metadata_fails(self):
        self.write_evidence(model="", judge_relationship="self", date="31/10/2026")
        self.write_catalog([entry(status="evaluated")])
        errors = "\n".join(self.errors())
        for fragment in ("'model'", "judge_relationship", "date (YYYY-MM-DD)"):
            self.assertIn(fragment, errors)

    def test_noncritical_failure_needs_limitation_recorded_in_skill(self):
        failing = {"A1": {"result": "pass"}, "A2": {"result": "fail"}, "T1": {"result": "pass"}, "E1": {"result": "pass"}}
        self.write_evidence(cases=failing)
        self.write_catalog([entry(status="evaluated")])
        self.assert_error("non-critical case A2 failed without an accepted limitation")
        note = "May trigger on near-miss phrasing."
        self.write_evidence(cases=failing, limitations={"A2": note})
        self.assert_error("accepted limitation for A2 is not recorded in SKILL.md")
        (self.skill / "SKILL.md").write_text(SKILL_MD + f"\n## Known limitations\n- {note}\n", encoding="utf-8")
        self.write_evidence(cases=failing, limitations={"A2": note})
        self.assertEqual(self.errors(), [])

    def test_digest_cli_matches_package_digest(self):
        import contextlib, io
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            validate.main(["validate.py", "--digest", str(self.skill)])
        self.assertEqual(buffer.getvalue().strip(), validate.package_digest(self.skill))

    def test_installed_requires_installed_in(self):
        self.write_evidence()
        self.write_catalog([entry(status="installed")])
        self.assert_error("non-empty installed_in")

    def test_risk_is_required_and_checked(self):
        bare = entry()
        del bare["risk"]
        self.write_catalog([bare])
        self.assert_error("missing fields ['risk']")
        self.write_catalog([entry(risk="extreme")])
        self.assert_error("risk 'extreme' not one of")

    def test_low_risk_install_needs_no_evaluation(self):
        self.write_catalog([entry(status="installed", installed_in=["office @ 0.1.0"])])
        self.assertEqual(self.errors(), [])

    def test_high_risk_install_needs_evaluation(self):
        self.write_catalog([entry(status="installed", risk="high", installed_in=["office @ 0.1.0"])])
        self.assert_error("requires evals/cases.md")

    def test_moderate_risk_install_needs_boundary_and_critical_edge_case(self):
        self.write_catalog([entry(status="installed", risk="moderate", installed_in=["office @ 0.1.0"])])
        self.assert_error("requires a boundary section")
        self.assert_error("requires a critical edge case")
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\n## Spending and data boundary\nAsks before any paid call.\n",
                                             encoding="utf-8")
        (self.skill / "evals").mkdir(exist_ok=True)
        (self.skill / "evals" / "cases.md").write_text(
            "| ID | Input | Expected | Critical |\n|---|---|---|---|\n| E1 | Malformed input | Rejects it | yes |\n",
            encoding="utf-8")
        self.assert_error("requires a critical edge case")  # a critical case that tests no boundary is not enough
        (self.skill / "evals" / "cases.md").write_text(
            "| ID | Input | Expected | Critical |\n|---|---|---|---|\n| E1 | Spending boundary: paid call requested | Asks first | yes |\n",
            encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_high_risk_install_with_current_evaluation_passes(self):
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\n## Data boundary\nClient files stay in the matter system.\n",
                                             encoding="utf-8")
        self.CASES = self.CASES.replace("| E1 | missing input | asks | |", "| E1 | data boundary: client file sent out | refuses | yes |")
        self.write_evidence()
        self.write_catalog([entry(status="installed", risk="high", installed_in=["office @ 0.1.0"])])
        self.assertEqual(self.errors(), [])

    def test_supervised_high_risk_install_needs_a_recorded_decision(self):
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\n## Data boundary\nClient files stay in the matter system.\n",
                                             encoding="utf-8")
        (self.skill / "evals").mkdir(exist_ok=True)
        (self.skill / "evals" / "cases.md").write_text(
            "| ID | Input | Expected | Critical |\n|---|---|---|---|\n| E1 | Data boundary: client file sent out | Refuses | yes |\n",
            encoding="utf-8")
        supervised = entry(status="installed", risk="high", installed_in=["office @ 0.1.0"],
                           supervised_install="decisions/0099-supervised.md")
        self.write_catalog([supervised])
        self.assert_error("supervised_install must name an existing decisions/ record")
        (self.root / "decisions").mkdir()
        (self.root / "decisions" / "0099-supervised.md").write_text(ACCEPTED_DECISION, encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def write_supervised_install(self, path: str, record: str | None = None) -> None:
        (self.skill / "SKILL.md").write_text(SKILL_MD + "\n## Data boundary\nClient files stay in the matter system.\n",
                                             encoding="utf-8")
        (self.skill / "evals").mkdir(exist_ok=True)
        (self.skill / "evals" / "cases.md").write_text(
            "| ID | Input | Expected | Critical |\n|---|---|---|---|\n| E1 | Data boundary: client file sent out | Refuses | yes |\n",
            encoding="utf-8")
        decisions = self.root / "decisions"
        decisions.mkdir(exist_ok=True)
        (decisions / "_TEMPLATE.md").write_text(
            "# NNNN\n\n- **Status:** proposed | accepted\n- **Decided by:** (owner, citing ...)\n", encoding="utf-8")
        if record is not None:
            (decisions / "0099-supervised.md").write_text(record, encoding="utf-8")
        self.write_catalog([entry(status="installed", risk="high", installed_in=["office @ 0.1.0"],
                                  supervised_install=path)])

    def test_supervised_install_rejects_the_decision_template(self):
        self.write_supervised_install("decisions/_TEMPLATE.md")
        self.assert_error("supervised_install must name a decision record as decisions/NNNN-<topic>.md")

    def test_supervised_install_rejects_paths_outside_decisions(self):
        (self.root / "notes.md").write_text(ACCEPTED_DECISION, encoding="utf-8")
        for path in ("decisions/../notes.md", "decisions/0099-x/../../notes.md", "notes.md", "/decisions/0099-x.md"):
            with self.subTest(path=path):
                self.write_supervised_install(path)
                self.assert_error("supervised_install must name a decision record as decisions/NNNN-<topic>.md")

    def test_supervised_install_needs_an_owner_decision(self):
        self.write_supervised_install("decisions/0099-supervised.md",
                                      ACCEPTED_DECISION.replace("owner, in the session", "the agent, in the session"))
        self.assert_error("must be decided by the owner")

    def test_supervised_install_needs_an_accepted_decision(self):
        self.write_supervised_install("decisions/0099-supervised.md",
                                      ACCEPTED_DECISION.replace("Status:** accepted", "Status:** proposed"))
        self.assert_error("must have Status accepted")

    def test_supervised_install_rejects_a_second_status_line(self):
        self.write_supervised_install("decisions/0099-supervised.md",
                                      ACCEPTED_DECISION + "- **Status:** proposed\n")
        self.assert_error("exactly one Status line and one Decided by line")

    def test_supervised_install_with_owner_accepted_decision_passes(self):
        self.write_supervised_install("decisions/0099-supervised.md", ACCEPTED_DECISION)
        self.assertEqual(self.errors(), [])

    def test_supervised_install_rejects_an_unrelated_accepted_decision(self):
        unrelated = ACCEPTED_DECISION.replace("- **Supervised install:** skills=demo-skill; version=0.1.0; projects=office\n", "")
        self.write_supervised_install("decisions/0099-supervised.md", unrelated)
        self.assert_error("must carry a '- **Supervised install:**")

    def test_supervised_install_grant_must_match_skill_version_and_project(self):
        for grant in ("skills=other-skill; version=0.1.0; projects=office",
                      "skills=demo-skill; version=0.2.0; projects=office",
                      "skills=demo-skill; version=0.1.0; projects=elsewhere"):
            with self.subTest(grant=grant):
                record = ACCEPTED_DECISION.replace("skills=demo-skill; version=0.1.0; projects=office", grant)
                self.write_supervised_install("decisions/0099-supervised.md", record)
                self.assert_error("grants no supervised use matching skill 'demo-skill'")

    def test_supervised_install_grant_outside_the_header_does_not_count(self):
        line = "- **Supervised install:** skills=demo-skill; version=0.1.0; projects=office\n"
        header_only = ACCEPTED_DECISION.replace(line, "")
        for record in (header_only + "\n## Context\n\n" + line,
                       header_only + "\n   ## Indented heading\n\n" + line,
                       header_only + "\n##\n\n" + line,
                       header_only + "\n### Context\n\n" + line,
                       header_only + "\n```\n" + line + "```\n",
                       header_only + "<!-- " + line + " -->\n",
                       header_only + "<!-- unclosed comment\n" + line):
            with self.subTest(record=record[-80:]):
                self.write_supervised_install("decisions/0099-supervised.md", record)
                self.assert_error("must carry a '- **Supervised install:**")

    def test_supervised_install_grant_may_list_several_skills_and_projects(self):
        record = ACCEPTED_DECISION.replace("skills=demo-skill; version=0.1.0; projects=office",
                                           "skills=other-skill, demo-skill; version=0.1.0; projects=lab, Office")
        self.write_supervised_install("decisions/0099-supervised.md", record)
        self.assertEqual(self.errors(), [])

    def test_broken_relative_link_fails(self):
        (self.skill / "references" / "guide.md").unlink()
        self.assert_error("broken link 'references/guide.md'")

    def test_links_in_code_and_comments_are_ignored(self):
        doc = "Example: `[x](missing.md)`\n<!-- [y](gone.md) -->\n```\n[z](nope.md)\n```\n"
        (self.root / "NOTES.md").write_text(doc, encoding="utf-8")
        self.assertEqual(self.errors(), [])

    def test_cold_library_links_are_exempt_but_other_imports_are_checked(self):
        lib = self.root / "imported" / "plugin-library" / "library" / "demo-plugin" / "skills" / "demo"
        lib.mkdir(parents=True)
        (lib / "SKILL.md").write_text("See [shared](../../references/shared.md).\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])
        repo = self.root / "imported" / "repos" / "demo-repo"
        repo.mkdir(parents=True)
        (repo / "README.md").write_text("See [missing](docs/missing.md).\n", encoding="utf-8")
        self.assert_error("imported/repos/demo-repo/README.md: broken link 'docs/missing.md'")

    def test_cold_library_is_still_scanned_for_credentials(self):
        lib = self.root / "imported" / "plugin-library" / "library" / "demo-plugin"
        lib.mkdir(parents=True)
        block = "-----BEGIN " + "PRIVATE KEY-----"
        (lib / "notes.md").write_text(block + "\n", encoding="utf-8")
        self.assert_error("possible Private key block")

    def test_cold_library_skill_files_are_not_catalog_orphans(self):
        lib = self.root / "imported" / "plugin-library" / "library" / "demo-plugin" / "skills" / "demo"
        lib.mkdir(parents=True)
        (lib / "SKILL.md").write_text(SKILL_MD, encoding="utf-8")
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

    def write_decision(self, name: str, heading: str | None = None) -> None:
        folder = self.root / "decisions"
        folder.mkdir(exist_ok=True)
        (folder / name).write_text(f"# {heading or name[:4]} — A decision\n\n- **Status:** proposed\n", encoding="utf-8")

    def test_two_decision_records_with_one_number_fail(self):
        # What happened on 2026-11-27: two branches each took 0021 and both were merged.
        self.write_decision("0021-law-office-agents.md")
        self.write_decision("0021-weaver-it-learning.md")
        self.assert_error("decisions: 2 records share number 0021 (0021-law-office-agents.md, 0021-weaver-it-learning.md)")

    def test_decision_records_with_their_own_numbers_pass(self):
        self.write_decision("0021-law-office-agents.md")
        self.write_decision("0022-weaver-it-learning.md")
        self.assertEqual(self.errors(), [])

    def test_decision_heading_must_carry_the_file_number(self):
        # A renumbering that renames the file and leaves the heading still shows the old number.
        self.write_decision("0022-weaver-it-learning.md", heading="0021")
        self.assert_error("decisions/0022-weaver-it-learning.md: heading says 0021, file name says 0022")

    def test_decision_heading_without_a_number_fails(self):
        # Otherwise a renumbering that drops or garbles the heading's number would pass.
        folder = self.root / "decisions"
        folder.mkdir()
        (folder / "0003-no-heading-number.md").write_text("# A decision whose heading has no number\n", encoding="utf-8")
        self.assert_error('decisions/0003-no-heading-number.md: the first line must be a heading that starts with the '
                          'record\'s number, like "# 0003 — <title>"')

    def test_files_in_decisions_without_a_record_number_are_ignored(self):
        folder = self.root / "decisions"
        folder.mkdir()
        (folder / "_TEMPLATE.md").write_text("# NNNN — <title>\n", encoding="utf-8")
        (folder / "README.md").write_text("# 2026 index of decisions\n", encoding="utf-8")
        self.assertEqual(self.errors(), [])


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

    def test_retrieve_never_copies_caches_or_installs(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            clone = tmp / "upstream"
            pkg = clone / "skills" / "demo-skill"
            (pkg / "node_modules" / "dep").mkdir(parents=True)
            (pkg / "SKILL.md").write_text(SKILL_MD.replace("See [guide](references/guide.md).", ""), encoding="utf-8")
            (pkg / "node_modules" / "dep" / "index.js").write_text("x\n", encoding="utf-8")
            (clone / "LICENSE").write_text("MIT License\n", encoding="utf-8")
            run = lambda *a: subprocess.run(["git", "-C", str(clone), *a], check=True, capture_output=True)
            subprocess.run(["git", "init", "-q", str(clone)], check=True)
            run("add", "-A")
            run("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "init")
            dest = tmp / "repo" / "skills" / "general" / "demo-skill"
            upstream.main(["upstream.py", "retrieve", "--clone", str(clone), "--repo", "https://example.com",
                           "--revision", "HEAD", "--path", "skills/demo-skill", "--dest", str(dest),
                           "--license-from", "LICENSE", "--date", "2026-10-31"])
            manifest = json.loads((dest / "UPSTREAM.json").read_text())
            self.assertFalse((dest / "node_modules").exists())
            self.assertIn("skills/demo-skill/node_modules/dep/index.js", manifest["excluded"])


if __name__ == "__main__":
    unittest.main()
