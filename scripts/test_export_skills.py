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
        self.assertEqual([p.name for p in self.out.iterdir()], ["alpha"], "nothing else may sit in the output folder")
        self.assertFalse(list(self.out.parent.glob(".weaverskills-export-*")), "working folder must not be left behind")

    def test_marker_records_what_was_exported(self):
        self.run_export(["alpha"])
        marker = json.loads((self.out / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(marker["skill"], "alpha")
        self.assertEqual(marker["version"], "0.1.0")
        self.assertEqual(marker["status"], "structurally-checked")
        self.assertFalse(marker["evals_included"])
        self.assertIn("source_tree_dirty", marker)
        self.assertEqual(marker["content_sha256"], ex.tree_digest(self.out / "alpha"))
        self.assertIsNone(marker["approval_ref"])
        self.assertIsNone(marker["project"])

    def test_working_copy_is_outside_the_output_folder(self):
        # A host must never see half a skill, so the copy is built beside the output folder, not in it.
        seen = []
        real = shutil.copytree

        def spy(src, dst, *args, **kwargs):
            seen.append(Path(dst))
            return real(src, dst, *args, **kwargs)

        with mock.patch.object(ex.shutil, "copytree", spy):
            self.run_export(["alpha"])
        self.assertTrue(seen, "copytree was not called")
        self.assertNotIn(self.out, seen[0].parents)  # seen[0] is the top-level copy; later calls are its subfolders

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

    def test_replace_refreshes_our_own_unchanged_export(self):
        self.run_export(["alpha"])
        before = json.loads((self.out / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        source = self.repo / "skills" / "legal" / "alpha"
        write(source / "references" / "notes.md", "new text\n")
        (source / "scripts" / "run.py").unlink()
        self.run_export(["alpha"], replace=True)
        self.assertEqual((self.out / "alpha" / "references" / "notes.md").read_text(encoding="utf-8"), "new text\n")
        self.assertFalse((self.out / "alpha" / "scripts" / "run.py").exists())
        after = json.loads((self.out / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertNotEqual(before["content_sha256"], after["content_sha256"])
        self.assertEqual(after["content_sha256"], ex.tree_digest(self.out / "alpha"))
        self.assertEqual([p.name for p in self.out.iterdir()], ["alpha"])
        self.assertFalse(list(self.out.parent.glob(".weaverskills-export-*")))

    def test_replace_refuses_a_folder_changed_since_export(self):
        self.run_export(["alpha"])
        for label, change in (
            ("added file", lambda: write(self.out / "alpha" / "mine.txt", "mine\n")),
            ("edited file", lambda: write(self.out / "alpha" / "references" / "notes.md", "edited by hand\n")),
            ("deleted file", lambda: (self.out / "alpha" / "scripts" / "run.py").unlink()),
            ("added folder", lambda: (self.out / "alpha" / "empty").mkdir()),
        ):
            with self.subTest(change=label):
                change()
                with self.assertRaisesRegex(ex.ExportError, "has changed since it was exported"):
                    self.run_export(["alpha"], replace=True)
                self.assertTrue((self.out / "alpha" / "SKILL.md").is_file())
                # Put the folder back so the next change is judged against the original export.
                shutil.rmtree(self.out / "alpha")
                self.run_export(["alpha"])

    def add_junk(self, target: Path) -> None:
        """What Finder, Python or pytest leave behind in a skill folder: none of it is written by the copier."""
        write(target / ".DS_Store", "finder\n")
        write(target / "scripts" / "__pycache__" / "other.cpython-312.pyc", "bytecode\n")
        write(target / "scripts" / "stray.pyc", "bytecode\n")
        write(target / ".pytest_cache" / "README.md", "cache\n")
        write(target / "references" / ".DS_Store", "finder\n")

    def test_digest_ignores_what_the_copier_skips(self):
        self.run_export(["alpha"])
        target = self.out / "alpha"
        before = ex.tree_digest(target)
        self.add_junk(target)
        self.assertEqual(ex.tree_digest(target), before)
        # A real edit is still seen, junk or no junk.
        write(target / "references" / "notes.md", "edited by hand\n")
        self.assertNotEqual(ex.tree_digest(target), before)

    def test_replace_is_not_blocked_by_junk_added_after_export(self):
        self.run_export(["alpha"])
        target = self.out / "alpha"
        self.add_junk(target)
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "new text\n")
        self.run_export(["alpha"], replace=True)
        self.assertEqual((target / "references" / "notes.md").read_text(encoding="utf-8"), "new text\n")
        self.assertFalse((target / ".DS_Store").exists())
        self.assertFalse((target / "scripts" / "stray.pyc").exists())
        self.assertEqual(json.loads((target / ex.MARKER).read_text(encoding="utf-8"))["content_sha256"], ex.tree_digest(target))

    def test_junk_does_not_hide_a_real_edit_from_replace(self):
        self.run_export(["alpha"])
        target = self.out / "alpha"
        self.add_junk(target)
        write(target / "mine.txt", "mine\n")
        with self.assertRaisesRegex(ex.ExportError, "has changed since it was exported"):
            self.run_export(["alpha"], replace=True)
        self.assertTrue((target / "mine.txt").is_file())

    def test_a_symbolic_link_in_a_junk_folder_still_blocks_replace(self):
        self.run_export(["alpha"])
        target = self.out / "alpha"
        (target / "__pycache__").mkdir()
        try:
            os.symlink(self.repo / "catalog.json", target / "__pycache__" / "link")
        except OSError:
            self.skipTest("symbolic links are not available here")
        self.assertIsNone(ex.tree_digest(target))
        with self.assertRaisesRegex(ex.ExportError, "has changed since it was exported"):
            self.run_export(["alpha"], replace=True)

    def test_replace_refuses_a_forged_or_foreign_marker(self):
        write(self.out / "alpha" / "SKILL.md", "precious\n")
        write(self.out / "alpha" / ex.MARKER, "{}\n")
        write(self.out / "beta" / "SKILL.md", "precious\n")
        write(self.out / "beta" / ex.MARKER, "not json\n")
        write(self.out / "gamma" / "SKILL.md", "precious\n")
        write(self.out / "gamma" / ex.MARKER, json.dumps({"tool": ex.TOOL, "skill": "alpha", "content_sha256": "0" * 64}))
        for name in ("alpha", "beta", "gamma"):
            with self.subTest(skill=name):
                with self.assertRaisesRegex(ex.ExportError, "did not write for"):
                    self.run_export([name], replace=True)
                self.assertEqual((self.out / name / "SKILL.md").read_text(encoding="utf-8"), "precious\n")

    def test_replace_refuses_an_export_from_an_older_tool(self):
        self.run_export(["alpha"])
        marker_path = self.out / "alpha" / ex.MARKER
        marker = json.loads(marker_path.read_text(encoding="utf-8"))
        del marker["content_sha256"]
        marker_path.write_text(json.dumps(marker), encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "older version"):
            self.run_export(["alpha"], replace=True)

    def test_dry_run_replace_checks_for_changes_too(self):
        self.run_export(["alpha"])
        write(self.out / "alpha" / "mine.txt")
        with self.assertRaisesRegex(ex.ExportError, "has changed since it was exported"):
            self.run_export(["alpha"], replace=True, dry_run=True)

    def test_failed_swap_restores_the_previous_copy(self):
        self.run_export(["alpha"])
        old_digest = ex.tree_digest(self.out / "alpha")
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "new text\n")
        real_rename = Path.rename

        def flaky(path, destination):
            if path.parent.name.startswith(".weaverskills-export-") and path.name == "alpha":
                raise OSError("disk full")
            return real_rename(path, destination)

        with mock.patch.object(Path, "rename", flaky):
            with self.assertRaisesRegex(ex.ExportError, "Any previous copy was left in place"):
                self.run_export(["alpha"], replace=True)
        self.assertEqual(ex.tree_digest(self.out / "alpha"), old_digest)
        self.assertTrue((self.out / "alpha" / ex.MARKER).is_file())
        self.assertEqual([p.name for p in self.out.iterdir()], ["alpha"])
        self.assertFalse(list(self.out.parent.glob(".weaverskills-export-*")))

    def test_failed_copy_leaves_previous_copy_and_no_debris(self):
        self.run_export(["alpha"])
        old_digest = ex.tree_digest(self.out / "alpha")
        with mock.patch.object(ex.shutil, "copytree", side_effect=OSError("no space left")):
            with self.assertRaisesRegex(ex.ExportError, "could not export alpha"):
                self.run_export(["alpha"], replace=True)
        self.assertEqual(ex.tree_digest(self.out / "alpha"), old_digest)
        self.assertFalse(list(self.out.parent.glob(".weaverskills-export-*")))

    def test_symlinked_target_is_refused(self):
        elsewhere = self.out.parent / "elsewhere"
        elsewhere.mkdir()
        self.out.mkdir()
        try:
            os.symlink(elsewhere, self.out / "alpha")
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links not available")
        for replace in (False, True):
            with self.assertRaisesRegex(ex.ExportError, "symbolic link"):
                self.run_export(["alpha"], replace=replace)
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_second_export_without_replace_fails(self):
        self.run_export(["alpha"])
        with self.assertRaisesRegex(ex.ExportError, "already exists"):
            self.run_export(["alpha"])

    # -- install guard ------------------------------------------------------
    def test_host_folder_needs_approval(self):
        for host in (".claude/skills", ".agents/skills", ".Claude/Skills", ".CLAUDE/skills", ".claude/plugins/p/skills",
                     ".codex/skills", ".agents/anything", ".cursor/skills", ".Cursor/Skills"):
            with self.subTest(host=host):
                out = Path(self._tmp.name).resolve() / "project" / host
                with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
                    ex.export(self.repo, out, [self.by_name["alpha"]])
                self.assertFalse(out.exists())

    def test_host_folder_needs_both_the_record_and_the_project(self):
        out = Path(self._tmp.name).resolve() / "project" / ".claude" / "skills"
        for kwargs in ({"approval_ref": "decisions/0001-x.md"}, {"project": "office"}):
            with self.subTest(kwargs=kwargs):
                with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
                    ex.export(self.repo, out, [self.by_name["alpha"]], **kwargs)
                self.assertFalse(out.exists())

    def test_bulk_selection_into_host_folder_refused_by_export_itself(self):
        out = Path(self._tmp.name).resolve() / "project" / ".claude" / "skills"
        with self.assertRaisesRegex(ex.ExportError, "one at a time"):
            ex.export(self.repo, out, list(self.entries), bulk=True,
                      approval_ref="decisions/0001-x.md", project="office")
        self.assertFalse(out.exists())

    def test_approval_flags_are_for_host_folders_only(self):
        with self.assertRaisesRegex(ex.ExportError, "apply only when --out is a host skills folder"):
            self.run_export(["alpha"], approval_ref="decisions/0001-x.md", project="office")
        self.assertFalse(self.out.exists())

    def test_host_install_needs_a_git_checkout(self):
        out = Path(self._tmp.name).resolve() / "project" / ".claude" / "skills"
        with mock.patch.dict(os.environ, {"GIT_CEILING_DIRECTORIES": str(self.out.parent)}):
            with self.assertRaisesRegex(ex.ExportError, "cannot read the source checkout's git state"):
                ex.export(self.repo, out, [self.by_name["alpha"]],
                          approval_ref="decisions/0001-x.md", project="office")
        self.assertFalse(out.exists())

    def test_documented_host_folders_are_recognized(self):
        # Project folders, the user-wide ~/.claude/skills and $HOME/.agents/skills, plugin skill folders,
        # other case spellings, Cursor's project and user-wide folders, and Codex's admin folder (a fixed
        # path), per skills/LOADING.md.
        for path in ("/home/u/.claude/skills", "/home/u/proj/.agents/skills", "/etc/codex/skills",
                     "/home/u/.Claude/Skills", "/home/u/.claude/plugins/x/skills", "/home/u/.codex/skills",
                     "/home/u/proj/.AGENTS/skills", "/etc/codex/skills/sub", "/ETC/Codex/Skills",
                     "/home/u/.cursor/skills", "/home/u/proj/.cursor/skills", "/home/u/proj/.CURSOR/skills"):
            with self.subTest(path=path):
                self.assertTrue(ex.is_host_dir(Path(path)))
        for path in ("/home/u/skill-staging", "/home/u/claude-skills", "/home/u/my.claude/skills",
                     "/home/u/skills", "/etc/codexes/skills", "/home/u/cursor/skills", "/home/u/my.cursor/skills"):
            with self.subTest(path=path):
                self.assertFalse(ex.is_host_dir(Path(path)))

    def test_symlink_to_a_host_folder_is_still_a_host_folder(self):
        base = Path(self._tmp.name).resolve()
        real = base / "project" / ".claude" / "skills"
        real.mkdir(parents=True)
        link = base / "innocent-name"
        try:
            os.symlink(real, link)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links not available")
        self.assertTrue(ex.is_host_dir(link))
        with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
            ex.export(self.repo, link, [self.by_name["alpha"]])
        self.assertEqual(list(real.iterdir()), [])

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

    def test_non_utf8_skill_md_is_an_export_error_not_a_traceback(self):
        (self.repo / "skills" / "legal" / "alpha" / "SKILL.md").write_bytes(b"---\nname: alpha\n---\n\xff\xfe\x80")
        with self.assertRaisesRegex(ex.ExportError, "cannot read .* as UTF-8"):
            self.run_export(["alpha"])

    def test_package_folder_that_is_a_symlink_is_refused(self):
        outside = self.repo.parent / "outside"
        write(outside / "SKILL.md", "---\nname: alpha\n---\n")
        package = self.repo / "skills" / "legal" / "alpha"
        shutil.rmtree(package)
        try:
            os.symlink(outside, package)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links not available")
        with self.assertRaisesRegex(ex.ExportError, "symbolic link"):
            self.run_export(["alpha"])

    # -- a malformed catalog stops with a message, never a traceback ----------
    def write_catalog(self, skills) -> None:
        write(self.repo / "catalog.json", json.dumps({"catalog_version": 1, "skills": skills}))

    def test_malformed_catalog_entries_are_refused_with_a_message(self):
        good = dict(self.by_name["alpha"])
        no_path = {k: v for k, v in good.items() if k != "path"}
        cases = {
            "missing path": ([no_path], "needs a non-empty text value for 'path'"),
            "missing name": ([{k: v for k, v in good.items() if k != "name"}], "needs a non-empty text value for 'name'"),
            "non-text name": ([dict(good, name=7)], "needs a non-empty text value for 'name'"),
            "entry is a string": (["alpha"], "is not an object"),
            "entry is null": ([None], "is not an object"),
            "name not a slug": ([dict(good, name="Alpha Beta", path="skills/legal/Alpha Beta")], "not a lowercase hyphenated slug"),
            "category not a slug": ([dict(good, category="Legal")], "not a lowercase hyphenated slug"),
            "absolute path": ([dict(good, path="/etc/alpha")], "path must be"),
            "parent traversal": ([dict(good, path="skills/../../alpha")], "path must be"),
            "path in another category": ([dict(good, path="skills/web/alpha")], "path must be"),
            "folder differs from name": ([dict(good, path="skills/legal/beta")], "differs from the catalog name"),
            "version is a number": ([dict(good, version=1)], "'version' must be text"),
            "dependencies is a list": ([dict(good, dependencies=["beta"])], "'dependencies' must be an object"),
            "dependency skills is text": ([dict(good, dependencies={"skills": "beta"})], "dependencies.skills must be a list"),
            "dependency skill not text": ([dict(good, dependencies={"skills": [3]})], "dependencies.skills must be a list"),
        }
        for label, (skills, expected) in cases.items():
            with self.subTest(case=label):
                self.write_catalog(skills)
                for argv in (["--list"], ["--out", str(self.out), "--skill", "alpha"]):
                    code, _, err = self.cli(*argv)
                    self.assertEqual(code, 1, err)
                    self.assertIn("error:", err)
                    self.assertIn(expected, err)
                    self.assertNotIn("Traceback", err)
                self.assertFalse(self.out.exists())

    def test_malformed_catalog_top_level_is_refused(self):
        for label, text in (("list", "[]"), ("no skills key", "{}"), ("skills is an object", '{"skills": {}}'),
                            ("not json", "{"), ("not utf-8", None)):
            with self.subTest(case=label):
                path = self.repo / "catalog.json"
                if text is None:
                    path.write_bytes(b"\xff\xfe\x00")
                else:
                    path.write_text(text, encoding="utf-8")
                code, _, err = self.cli("--list")
                self.assertEqual(code, 1, err)
                self.assertIn("error:", err)
                self.assertNotIn("Traceback", err)

    def test_cli_non_utf8_skill_md_exits_1(self):
        (self.repo / "skills" / "legal" / "alpha" / "SKILL.md").write_bytes(b"\xff\xfe\x80")
        code, _, err = self.cli("--out", str(self.out), "--skill", "alpha")
        self.assertEqual(code, 1)
        self.assertIn("cannot read", err)
        self.assertNotIn("Traceback", err)

    def test_catalog_with_null_dependencies_is_fine(self):
        self.write_catalog([dict(self.by_name["alpha"], dependencies=None)])
        code, _, err = self.cli("--out", str(self.out), "--skill", "alpha")
        self.assertEqual(code, 0, err)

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

    def test_cli_bulk_selection_into_host_folder_refused_even_with_a_record(self):
        host = Path(self._tmp.name).resolve() / "project" / ".claude" / "skills"
        for selection in (["--category", "legal"], ["--all"]):
            for approval in ([], ["--approval-ref", "decisions/0001-x.md", "--project", "office"]):
                with self.subTest(selection=selection, approval=approval):
                    code, _, err = self.cli("--out", str(host), *selection, *approval)
                    self.assertEqual(code, 1)
                    self.assertIn("one at a time", err)
                    self.assertFalse(host.exists())

    def test_cli_host_install_without_a_record_exits_1(self):
        host = Path(self._tmp.name).resolve() / "project" / ".agents" / "skills"
        for flags in ([], ["--approval-ref", "decisions/0001-x.md"], ["--project", "office"]):
            with self.subTest(flags=flags):
                code, _, err = self.cli("--out", str(host), "--skill", "alpha", *flags)
                self.assertEqual(code, 1)
                self.assertIn("Tier 2", err)
                self.assertNotIn("Traceback", err)
                self.assertFalse(host.exists())

    def test_cli_old_approved_install_flag_is_gone(self):
        host = Path(self._tmp.name).resolve() / "project" / ".agents" / "skills"
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            ex.main(["--repo-root", str(self.repo), "--out", str(host), "--skill", "alpha", "--approved-install"])
        self.assertFalse(host.exists())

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

    PROJECT = "Test Office"
    APPROVAL = "decisions/0001-install-alpha-and-beta.md"

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        base = Path(self._tmp.name).resolve()
        self.repo = base / "repo"
        self.out = base / "staging"
        self.host = base / "project" / ".claude" / "skills"
        self.entries = make_repo(self.repo)
        self.by_name = {e["name"]: e for e in self.entries}
        record = ("# {n} — {t}\n\n- **Status:** {s}\n- **Date:** 2026-11-25\n"
                  "- **Install approval:** project={project}; skills={skills}\n\n"
                  "The owner approved installing {skills} in {project}.\n")
        for number, title, status, skills, project in (
            ("0001", "install alpha and beta", "accepted", "alpha, beta", self.PROJECT),
            ("0002", "proposed install", "proposed", "alpha", self.PROJECT),
            ("0003", "install gamma only", "accepted. Not yet copied", "gamma", self.PROJECT),
            ("0004", "install alpha elsewhere", "accepted", "alpha", "Some Other Project"),
            ("0005", "install alphabet", "accepted", "alphabet-soup", self.PROJECT),
        ):
            write(self.repo / "decisions" / f"{number}-{title.replace(' ', '-')}.md",
                  record.format(n=number, t=title, s=status, skills=skills, project=project))
        # Accepted records that mention alpha and the project without approving an install of it.
        write(self.repo / "decisions" / "0008-storage-only.md",
              f"# 0008\n\n- **Status:** accepted\n\nStoring alpha for {self.PROJECT} is allowed. "
              "This does not authorize installing it.\n")
        write(self.repo / "decisions" / "0009-mentions-alpha-in-prose.md",
              f"# 0009\n\n- **Status:** accepted\n- **Install approval:** project={self.PROJECT}; skills=beta\n\n"
              f"Earlier, alpha was installed in {self.PROJECT}.\n")
        run_git(self.repo, "init", "-q")
        run_git(self.repo, "add", "-A")
        run_git(self.repo, "commit", "-q", "-m", "initial")
        self.head = run_git(self.repo, "rev-parse", "HEAD")
        # What the merged `main` looks like to this checkout.
        run_git(self.repo, "update-ref", "refs/remotes/origin/main", self.head)

    def export(self, out: Path, names=("alpha",), **kwargs):
        with contextlib.redirect_stderr(io.StringIO()):
            return ex.export(self.repo, out, [self.by_name[n] for n in names], **kwargs)

    def install(self, names=("alpha",), **kwargs):
        kwargs.setdefault("approval_ref", self.APPROVAL)
        kwargs.setdefault("project", self.PROJECT)
        return self.export(self.host, names, **kwargs)

    def marker(self, name="alpha") -> dict:
        return json.loads((self.out / name / ex.MARKER).read_text(encoding="utf-8"))

    def commit_all(self, message="change") -> str:
        run_git(self.repo, "add", "-A")
        run_git(self.repo, "commit", "-q", "-m", message)
        return run_git(self.repo, "rev-parse", "HEAD")

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = ex.main(["--repo-root", str(self.repo), *args])
        return code, out.getvalue(), err.getvalue()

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
            self.install()
        self.assertFalse(self.host.exists())

    def test_clean_source_with_a_merged_record_can_be_installed(self):
        self.install()
        marker = json.loads((self.host / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(marker["source_repo_revision"], self.head)
        self.assertIs(marker["source_tree_dirty"], False)
        self.assertEqual(marker["approval_ref"], self.APPROVAL)
        self.assertEqual(marker["project"], self.PROJECT)
        self.assertEqual(marker["approval_record_blob"], run_git(self.repo, "rev-parse", f"HEAD:{self.APPROVAL}"))
        self.assertTrue((self.host / "alpha" / "SKILL.md").is_file())
        self.assertEqual([p.name for p in self.host.iterdir()], ["alpha"], "the host folder holds only the skill")

    def test_two_skills_named_in_the_record_can_be_installed_one_by_one(self):
        code, out, err = self.cli("--out", str(self.host), "--skill", "alpha", "--skill", "beta",
                                  "--approval-ref", self.APPROVAL, "--project", self.PROJECT)
        self.assertEqual(code, 0, err)
        self.assertTrue((self.host / "alpha" / "SKILL.md").is_file())
        self.assertTrue((self.host / "beta" / "SKILL.md").is_file())

    def test_dry_run_install_also_refuses_a_dirty_source(self):
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "edited\n")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.install(dry_run=True)

    def test_install_without_a_record_is_refused(self):
        with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
            self.export(self.host)
        with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
            self.export(self.host, project=self.PROJECT)
        self.assertFalse(self.host.exists())

    def test_install_with_a_record_that_does_not_exist_is_refused(self):
        with self.assertRaisesRegex(ex.ExportError, "does not exist"):
            self.install(approval_ref="decisions/0099-nothing-here.md")
        self.assertFalse(self.host.exists())

    def test_install_with_a_malformed_record_path_is_refused(self):
        for ref in ("../README.md", "README.md", "decisions/_TEMPLATE.md", "decisions/x.md",
                    "/etc/passwd", "decisions/../README.md", "decisions/0001-install-alpha-and-beta.md/../../x.md"):
            with self.subTest(ref=ref):
                with self.assertRaisesRegex(ex.ExportError, "must look like decisions/NNNN-topic.md"):
                    self.install(approval_ref=ref)
        self.assertFalse(self.host.exists())

    def test_install_needs_an_accepted_record(self):
        with self.assertRaisesRegex(ex.ExportError, "not an accepted decision"):
            self.install(approval_ref="decisions/0002-proposed-install.md")
        self.assertFalse(self.host.exists())

    def test_status_that_starts_with_accepted_counts(self):
        self.install(("gamma",), approval_ref="decisions/0003-install-gamma-only.md")
        self.assertTrue((self.host / "gamma" / "SKILL.md").is_file())

    def test_record_must_name_the_skill_being_installed(self):
        with self.assertRaisesRegex(ex.ExportError, "does not name skill 'alpha'"):
            self.install(approval_ref="decisions/0003-install-gamma-only.md")
        # 'alpha' inside 'alphabet-soup' is not a mention of the skill.
        with self.assertRaisesRegex(ex.ExportError, "does not name skill 'alpha'"):
            self.install(approval_ref="decisions/0005-install-alphabet.md")
        # A record for one skill does not cover a second one.
        with self.assertRaisesRegex(ex.ExportError, "does not name skill 'gamma'"):
            self.install(("alpha", "gamma"))
        self.assertFalse(self.host.exists())

    def test_record_must_name_the_project(self):
        with self.assertRaisesRegex(ex.ExportError, "does not name the project"):
            self.install(approval_ref="decisions/0004-install-alpha-elsewhere.md")
        with self.assertRaisesRegex(ex.ExportError, "does not name the project"):
            self.install(project="Another Office")
        self.assertFalse(self.host.exists())

    def test_record_without_an_install_approval_line_is_refused(self):
        # Names alpha and the project in prose, as an unrelated accepted decision might.
        with self.assertRaisesRegex(ex.ExportError, "has no install approval line"):
            self.install(approval_ref="decisions/0008-storage-only.md")
        self.assertFalse(self.host.exists())

    def test_skill_named_only_in_prose_is_not_approved(self):
        with self.assertRaisesRegex(ex.ExportError, "does not name skill 'alpha' on its install approval line"):
            self.install(approval_ref="decisions/0009-mentions-alpha-in-prose.md")
        self.assertFalse(self.host.exists())
        self.install(("beta",), approval_ref="decisions/0009-mentions-alpha-in-prose.md")  # the line's own skill
        self.assertTrue((self.host / "beta" / "SKILL.md").is_file())

    def test_project_must_equal_the_recorded_name_not_a_fragment(self):
        for fragment in ("Test", "Office", "est Off", "e"):
            with self.subTest(project=fragment):
                with self.assertRaisesRegex(ex.ExportError, "does not name the project"):
                    self.install(project=fragment)
        self.assertFalse(self.host.exists())
        self.install(project=self.PROJECT.upper())  # only the case may differ
        self.assertTrue((self.host / "alpha" / "SKILL.md").is_file())

    def test_install_approval_line_is_parsed_exactly(self):
        text = ("- **Install approval:** project=Office A; skills=x, y\n"
                "- **Install approval:** project=Office B;skills = z\n"          # `skills =` is not the key
                "- **Install approval:**project=Office C; skills=q\n"
                "Install approval: project=Office D; skills=r\n"              # not a list item
                "- **Install approval:** (project=<name>; skills=<a>, <b>)\n")  # placeholder text
        self.assertEqual(ex.approved_installs(text), [("Office A", {"x", "y"}), ("Office C", {"q"})])

    def test_decision_template_placeholder_is_not_an_approval(self):
        template = (REAL_ROOT / "decisions" / "_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertEqual(ex.approved_installs(template), [])

    def test_record_that_is_not_on_main_is_refused(self):
        write(self.repo / "decisions" / "0006-unmerged.md",
              f"# 0006\n\n- **Status:** accepted\n- **Install approval:** project={self.PROJECT}; skills=alpha\n")
        self.commit_all("record on a working branch only")
        with self.assertRaisesRegex(ex.ExportError, "is not on origin/main"):
            self.install(approval_ref="decisions/0006-unmerged.md")
        self.assertFalse(self.host.exists())

    def test_install_without_any_main_ref_is_refused(self):
        run_git(self.repo, "update-ref", "-d", "refs/remotes/origin/main")
        with self.assertRaisesRegex(ex.ExportError, "is not on origin/main"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_record_edited_after_it_was_merged_is_refused(self):
        record = self.repo / self.APPROVAL
        record.write_text(record.read_text(encoding="utf-8") + "\nEdited after the merge.\n", encoding="utf-8")
        self.commit_all("edit the record on this branch only")
        with self.assertRaisesRegex(ex.ExportError, "differs from its copy on origin/main"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_uncommitted_record_edit_is_refused(self):
        record = self.repo / self.APPROVAL
        record.write_text(record.read_text(encoding="utf-8") + "\nUncommitted.\n", encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_install_with_a_symlinked_record_is_refused(self):
        record = self.repo / "decisions" / "0007-link.md"
        try:
            os.symlink(self.repo / self.APPROVAL, record)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links not available")
        self.commit_all("add link")
        run_git(self.repo, "update-ref", "refs/remotes/origin/main", "HEAD")
        with self.assertRaisesRegex(ex.ExportError, "does not exist"):
            self.install(approval_ref="decisions/0007-link.md")

    def test_every_host_spelling_needs_the_record_even_in_a_git_checkout(self):
        base = Path(self._tmp.name).resolve()
        for host in (".Claude/Skills", ".claude/plugins/p/skills", ".codex/skills", ".cursor/skills", ".Cursor/Skills"):
            with self.subTest(host=host):
                with self.assertRaisesRegex(ex.ExportError, "Tier 2"):
                    self.export(base / "project" / host)
                self.assertFalse((base / "project" / host).exists())

    def test_bulk_install_into_a_host_folder_is_refused_with_a_record(self):
        for selection in (["--category", "legal"], ["--all"]):
            with self.subTest(selection=selection):
                code, _, err = self.cli("--out", str(self.host), *selection,
                                        "--approval-ref", self.APPROVAL, "--project", self.PROJECT)
                self.assertEqual(code, 1)
                self.assertIn("one at a time", err)
                self.assertFalse(self.host.exists())

    def test_install_replace_refreshes_only_an_unchanged_install(self):
        self.install()
        write(self.host / "alpha" / "mine.txt")
        with self.assertRaisesRegex(ex.ExportError, "has changed since it was exported"):
            self.install(replace=True)
        self.assertTrue((self.host / "alpha" / "mine.txt").is_file())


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
