"""Tests for scripts/export_skills.py.

Most tests build a small synthetic repository in a temporary directory. One test
runs the real catalog through the package checks, so a skill that could not be
exported flat (name mismatch, symbolic link, missing SKILL.md) fails here.

Run: python3 -m unittest discover -s scripts -p "test_*.py"
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_skills as ex  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parent.parent


def write(path: Path, text: str = "x\n") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def make_repo(root: Path) -> list[dict]:
    """Two categories, three skills; one skill has evals, scripts and a bytecode cache."""
    entries = []
    for category, name, deps in [
        ("legal", "alpha", []),
        ("legal", "beta", ["alpha"]),
        ("web", "gamma", []),
    ]:
        package = root / "skills" / category / name
        write(package / "SKILL.md", f"---\nname: {name}\ndescription: Use when testing {name}.\n---\n\nBody.\n")
        write(package / "references" / "notes.md")
        write(package / "evals" / "cases.md")
        write(package / "scripts" / "run.py")
        write(package / "scripts" / "__pycache__" / "run.cpython-312.pyc")
        entries.append({
            "name": name, "category": category, "path": f"skills/{category}/{name}",
            "version": "0.1.0", "status": "structurally-checked",
            "dependencies": {"skills": deps},
        })
    write(root / "catalog.json", json.dumps({"catalog_version": 1, "skills": entries}))
    return entries


class ExportTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        base = Path(self._tmp.name).resolve()
        self.repo = base / "repo"
        self.out = base / "staging"
        self.entries = make_repo(self.repo)
        self.by_name = {e["name"]: e for e in self.entries}

    def run_export(self, names, **kwargs):
        with contextlib.redirect_stderr(io.StringIO()):
            return ex.export(self.repo, self.out, [self.by_name[n] for n in names], **kwargs)

    # -- what gets copied ---------------------------------------------------
    def test_exports_flat_without_evals_or_caches(self):
        self.run_export(["alpha"])
        target = self.out / "alpha"
        self.assertTrue((target / "SKILL.md").is_file())
        self.assertTrue((target / "references" / "notes.md").is_file())
        self.assertTrue((target / "scripts" / "run.py").is_file())
        self.assertFalse((target / "evals").exists())
        self.assertFalse((target / "scripts" / "__pycache__").exists())
        self.assertFalse(any(self.out.glob(".*.exporting")), "staging folder must not be left behind")

    def test_marker_records_what_was_exported(self):
        self.run_export(["alpha"])
        marker = json.loads((self.out / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(marker["skill"], "alpha")
        self.assertEqual(marker["version"], "0.1.0")
        self.assertEqual(marker["status"], "structurally-checked")
        self.assertFalse(marker["evals_included"])
        self.assertIn("source_tree_dirty", marker)

    def test_marker_without_git_says_unknown(self):
        # A checkout that is not a git repository must not claim a revision or a clean tree.
        with mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.out.parent)}):
            self.run_export(["alpha"])
        marker = json.loads((self.out / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertIsNone(marker["source_repo_revision"])
        self.assertIsNone(marker["source_tree_dirty"])

    def test_include_evals(self):
        self.run_export(["alpha"], include_evals=True)
        self.assertTrue((self.out / "alpha" / "evals" / "cases.md").is_file())

    def test_dry_run_writes_nothing(self):
        lines = self.run_export(["alpha", "gamma"], dry_run=True)
        self.assertEqual(len(lines), 2)
        self.assertTrue(all(line.startswith("would export") for line in lines))
        self.assertFalse(self.out.exists())

    # -- selection ----------------------------------------------------------
    def test_select_by_category_and_name(self):
        chosen = ex.select(list(self.entries), ["gamma"], ["legal"], False)
        self.assertEqual([e["name"] for e in chosen], ["alpha", "beta", "gamma"])

    def test_select_requires_a_choice(self):
        with self.assertRaisesRegex(ex.ExportError, "nothing selected"):
            ex.select(list(self.entries), [], [], False)

    def test_unknown_skill_suggests_close_match(self):
        with self.assertRaisesRegex(ex.ExportError, "did you mean alpha"):
            ex.select(list(self.entries), ["alpa"], [], False)

    def test_unknown_category(self):
        with self.assertRaisesRegex(ex.ExportError, "unknown category"):
            ex.select(list(self.entries), [], ["nope"], False)

    def test_all_selects_everything(self):
        self.assertEqual(len(ex.select(list(self.entries), [], [], True)), 3)

    def test_duplicate_names_rejected(self):
        with self.assertRaisesRegex(ex.ExportError, "duplicate"):
            ex.select(self.entries + [dict(self.entries[0])], ["alpha"], [], False)

    def test_missing_dependency_is_noted_not_fatal(self):
        buffer = io.StringIO()
        with contextlib.redirect_stderr(buffer):
            ex.export(self.repo, self.out, [self.by_name["beta"]])
        self.assertIn("beta lists skill dependencies not selected: alpha", buffer.getvalue())
        self.assertTrue((self.out / "beta" / "SKILL.md").is_file())

    # -- never overwrite ----------------------------------------------------
    def test_existing_folder_not_ours_is_left_alone(self):
        write(self.out / "alpha" / "SKILL.md", "someone else's file\n")
        with self.assertRaisesRegex(ex.ExportError, "already exists"):
            self.run_export(["alpha"])
        with self.assertRaisesRegex(ex.ExportError, "already exists"):
            self.run_export(["alpha"], replace=True)
        self.assertEqual((self.out / "alpha" / "SKILL.md").read_text(encoding="utf-8"), "someone else's file\n")

    def test_conflict_changes_nothing_for_other_skills(self):
        write(self.out / "beta" / "SKILL.md")
        with self.assertRaises(ex.ExportError):
            self.run_export(["alpha", "beta"])
        self.assertFalse((self.out / "alpha").exists())

    def test_replace_refreshes_our_own_export(self):
        self.run_export(["alpha"])
        write(self.out / "alpha" / "stale.txt")
        self.run_export(["alpha"], replace=True)
        self.assertFalse((self.out / "alpha" / "stale.txt").exists())
        self.assertTrue((self.out / "alpha" / ex.MARKER).is_file())

    def test_second_export_without_replace_fails(self):
        self.run_export(["alpha"])
        with self.assertRaisesRegex(ex.ExportError, "already exists"):
            self.run_export(["alpha"])

    # -- install guard ------------------------------------------------------
    def test_host_folder_needs_approval(self):
        for host in (".claude", ".agents"):
            out = Path(self._tmp.name).resolve() / "project" / host / "skills"
            with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
                ex.export(self.repo, out, [self.by_name["alpha"]])
            self.assertFalse(out.exists())

    def test_host_folder_allowed_when_approved(self):
        out = Path(self._tmp.name).resolve() / "project" / ".claude" / "skills"
        ex.export(self.repo, out, [self.by_name["alpha"]], approved_install=True)
        self.assertTrue((out / "alpha" / "SKILL.md").is_file())

    def test_documented_host_folders_are_recognized(self):
        # Project folders, the user-wide ~/.claude/skills and $HOME/.agents/skills (all matched by
        # their last two parts), and Codex's admin folder (a fixed path), per skills/LOADING.md.
        for path in ("/home/u/.claude/skills", "/home/u/proj/.agents/skills", "/etc/codex/skills"):
            with self.subTest(path=path):
                self.assertTrue(ex.is_host_dir(Path(path)))
        self.assertFalse(ex.is_host_dir(Path("/home/u/skill-staging")))

    def test_codex_admin_folder_needs_approval(self):
        # dry_run so that a regression of the guard cannot write into /etc.
        with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
            ex.export(self.repo, Path("/etc/codex/skills"), [self.by_name["alpha"]], dry_run=True)

    def test_out_inside_repository_refused(self):
        with self.assertRaisesRegex(ex.ExportError, "outside the repository"):
            ex.export(self.repo, self.repo / "dist", [self.by_name["alpha"]])
        self.assertFalse((self.repo / "dist").exists())

    # -- code that refers to evals/ -----------------------------------------
    def test_note_when_code_outside_evals_refers_to_evals(self):
        package = self.repo / "skills" / "legal" / "alpha"
        write(package / "tests" / "test_it.py", 'FIX = PACKAGE / "evals" / "fixtures"\n')
        buffer = io.StringIO()
        with contextlib.redirect_stderr(buffer):
            ex.export(self.repo, self.out, [self.by_name["alpha"]])
        self.assertIn("alpha: 1 code file(s) outside evals/ refer to evals/", buffer.getvalue())
        self.assertIn("tests/test_it.py", buffer.getvalue())
        self.assertIn("--include-evals", buffer.getvalue())

    def test_no_note_when_evals_are_included(self):
        package = self.repo / "skills" / "legal" / "alpha"
        write(package / "tests" / "test_it.py", 'FIX = PACKAGE / "evals" / "fixtures"\n')
        buffer = io.StringIO()
        with contextlib.redirect_stderr(buffer):
            ex.export(self.repo, self.out, [self.by_name["alpha"]], include_evals=True)
        self.assertNotIn("refer to evals/", buffer.getvalue())

    def test_documentation_and_lookalikes_do_not_trigger_the_note(self):
        package = self.repo / "skills" / "legal" / "alpha"
        write(package / "references" / "notes.md", "See evals/results.md for the run.\n")
        write(package / "scripts" / "run.py", "import promptfoo_evals\nURL = 'https://x/promptfoo-evals/run'\n")
        self.assertEqual(ex.code_referring_to_evals(package), [])
        write(package / "scripts" / "load.py", "path = 'evals/fixtures/a.pdf'\n")
        self.assertEqual(ex.code_referring_to_evals(package), ["scripts/load.py"])

    # -- package checks -----------------------------------------------------
    def test_frontmatter_name_mismatch_refused(self):
        write(self.repo / "skills" / "legal" / "alpha" / "SKILL.md", "---\nname: other\ndescription: d\n---\n")
        with self.assertRaisesRegex(ex.ExportError, "frontmatter name is 'other'"):
            self.run_export(["alpha"])

    def test_missing_frontmatter_refused(self):
        write(self.repo / "skills" / "legal" / "alpha" / "SKILL.md", "no frontmatter\n")
        with self.assertRaisesRegex(ex.ExportError, "frontmatter name is None"):
            self.run_export(["alpha"])

    def test_missing_skill_md_refused(self):
        (self.repo / "skills" / "legal" / "alpha" / "SKILL.md").unlink()
        with self.assertRaisesRegex(ex.ExportError, "SKILL.md is missing"):
            self.run_export(["alpha"])

    def test_symlink_in_package_refused(self):
        link = self.repo / "skills" / "legal" / "alpha" / "references" / "link.md"
        try:
            os.symlink("/etc/hostname", link)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links not available")
        with self.assertRaisesRegex(ex.ExportError, "symbolic links"):
            self.run_export(["alpha"])

    def test_folder_name_must_match_catalog_name(self):
        bad = dict(self.by_name["alpha"], path="skills/legal/beta")
        with self.assertRaisesRegex(ex.ExportError, "differs from the catalog name"):
            ex.export(self.repo, self.out, [bad])

    # -- command line -------------------------------------------------------
    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ex.main(["--repo-root", str(self.repo), *args])
        return code, out.getvalue(), err.getvalue()

    def test_cli_list(self):
        code, out, _ = self.cli("--list")
        self.assertEqual(code, 0)
        self.assertIn("alpha", out)
        self.assertIn("web", out)

    def test_cli_requires_out(self):
        code, _, err = self.cli("--skill", "alpha")
        self.assertEqual(code, 1)
        self.assertIn("--out is required", err)

    def test_cli_exports(self):
        code, out, _ = self.cli("--out", str(self.out), "--skill", "alpha", "--category", "web")
        self.assertEqual(code, 0)
        self.assertIn("exported alpha@0.1.0", out)
        self.assertTrue((self.out / "gamma" / "SKILL.md").is_file())

    def test_cli_error_exit_code(self):
        code, _, err = self.cli("--out", str(self.out), "--skill", "missing")
        self.assertEqual(code, 1)
        self.assertIn("unknown skill", err)

    def test_cli_bulk_selection_into_host_folder_refused_even_when_approved(self):
        host = Path(self._tmp.name).resolve() / "project" / ".claude" / "skills"
        for selection in (["--category", "legal"], ["--all"]):
            for approval in ([], ["--approved-install"]):
                with self.subTest(selection=selection, approval=approval):
                    code, _, err = self.cli("--out", str(host), *selection, *approval)
                    self.assertEqual(code, 1)
                    self.assertIn("one at a time", err)
                    self.assertFalse(host.exists())

    def test_cli_individual_install_into_host_folder_when_approved(self):
        host = Path(self._tmp.name).resolve() / "project" / ".agents" / "skills"
        code, _, err = self.cli("--out", str(host), "--skill", "alpha", "--skill", "beta", "--approved-install")
        self.assertEqual(code, 0, err)
        self.assertTrue((host / "alpha" / "SKILL.md").is_file())
        self.assertTrue((host / "beta" / "SKILL.md").is_file())

    def test_cli_bulk_selection_is_fine_for_staging(self):
        code, _, err = self.cli("--out", str(self.out), "--all")
        self.assertEqual(code, 0, err)
        self.assertEqual(sorted(p.name for p in self.out.iterdir()), ["alpha", "beta", "gamma"])


def run_git(root: Path, *args: str) -> str:
    env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
    done = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=test", "-c", "user.email=test@example.com",
         "-c", "commit.gpgsign=false", *args],
        capture_output=True, text=True, check=True, env=env,
    )
    return done.stdout.strip()


@unittest.skipUnless(shutil.which("git"), "git is not available")
class GitProvenanceTests(unittest.TestCase):
    """The marker records the source revision and whether the tree matched it."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        base = Path(self._tmp.name).resolve()
        self.repo = base / "repo"
        self.out = base / "staging"
        self.host = base / "project" / ".claude" / "skills"
        self.entries = make_repo(self.repo)
        self.by_name = {e["name"]: e for e in self.entries}
        run_git(self.repo, "init", "-q")
        run_git(self.repo, "add", "-A")
        run_git(self.repo, "commit", "-q", "-m", "initial")
        self.head = run_git(self.repo, "rev-parse", "HEAD")

    def export(self, out: Path, names=("alpha",), **kwargs):
        with contextlib.redirect_stderr(io.StringIO()):
            ex.export(self.repo, out, [self.by_name[n] for n in names], **kwargs)

    def marker(self, name="alpha") -> dict:
        return json.loads((self.out / name / ex.MARKER).read_text(encoding="utf-8"))

    def test_clean_tree_records_revision_and_clean(self):
        self.export(self.out)
        self.assertEqual(self.marker()["source_repo_revision"], self.head)
        self.assertIs(self.marker()["source_tree_dirty"], False)

    def test_modified_file_is_recorded_as_dirty(self):
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "edited\n")
        self.export(self.out)
        self.assertEqual(self.marker()["source_repo_revision"], self.head)
        self.assertIs(self.marker()["source_tree_dirty"], True)

    def test_untracked_file_is_recorded_as_dirty(self):
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "new.md")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], True)

    def test_change_to_another_skill_does_not_make_this_one_dirty(self):
        write(self.repo / "skills" / "web" / "gamma" / "references" / "notes.md", "edited\n")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], False)

    def test_catalog_change_is_recorded_as_dirty(self):
        catalog = self.repo / "catalog.json"
        catalog.write_text(catalog.read_text(encoding="utf-8") + "\n ", encoding="utf-8")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], True)

    def test_dirty_source_cannot_be_installed(self):
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "edited\n")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.export(self.host, approved_install=True)
        self.assertFalse(self.host.exists())

    def test_clean_source_can_be_installed(self):
        self.export(self.host, approved_install=True)
        marker = json.loads((self.host / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(marker["source_repo_revision"], self.head)
        self.assertIs(marker["source_tree_dirty"], False)

    def test_dry_run_install_also_refuses_a_dirty_source(self):
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "edited\n")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.export(self.host, approved_install=True, dry_run=True)


class RealCatalogTests(unittest.TestCase):
    def test_every_catalog_skill_can_be_exported_flat(self):
        catalog = ex.load_catalog(REAL_ROOT)
        self.assertGreater(len(catalog), 0)
        names = [entry["name"] for entry in catalog]
        self.assertEqual(len(names), len(set(names)), "flat export needs unique skill names")
        for entry in catalog:
            with self.subTest(skill=entry["name"]):
                ex.check_package(REAL_ROOT, entry)

    def test_real_dry_run_selects_without_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "staging"
            entries = ex.select(ex.load_catalog(REAL_ROOT), ["idea-assessment"], [], False)
            lines = ex.export(REAL_ROOT, out, entries, dry_run=True)
            self.assertEqual(len(lines), 1)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
