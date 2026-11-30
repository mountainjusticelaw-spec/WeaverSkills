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
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

try:
    import pwd
except ImportError:  # Windows has no password database
    pwd = None

sys.path.insert(0, str(Path(__file__).resolve().parent))
import export_skills as ex  # noqa: E402

REAL_ROOT = Path(__file__).resolve().parent.parent
REAL_CANONICAL_REMOTE = ex.CANONICAL_REMOTE  # the GitProvenance tests replace it with a local bare repository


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
        # Asserts that copytree's destination is outside the output folder; detects staging inside `out`, where a
        # host scanning `out` could load a partly copied skill.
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

    def prepare_replace(self) -> str:
        """Export alpha, change its source, and return the digest of the copy a refresh would replace."""
        self.run_export(["alpha"])
        old_digest = ex.tree_digest(self.out / "alpha")
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "new text\n")
        return old_digest

    @staticmethod
    def renames_failing(on_staging, on_previous=None):
        """A Path.rename stand-in that fails the move of the new copy into place, and optionally the restore."""
        real_rename = Path.rename

        def rename(path, destination):
            if path.parent.name.startswith(".weaverskills-export-"):
                if path.name == "alpha" and on_staging is not None:
                    raise on_staging
                if path.name == "previous" and on_previous is not None:
                    raise on_previous
            return real_rename(path, destination)

        return rename

    def test_interrupt_during_the_swap_puts_the_previous_copy_back(self):
        old_digest = self.prepare_replace()
        with mock.patch.object(Path, "rename", self.renames_failing(KeyboardInterrupt())):
            with self.assertRaises(KeyboardInterrupt):
                self.run_export(["alpha"], replace=True)
        self.assertEqual(ex.tree_digest(self.out / "alpha"), old_digest, "Ctrl-C must not delete the only copy")
        self.assertFalse(list(self.out.parent.glob(".weaverskills-export-*")))

    def test_swap_that_cannot_restore_keeps_the_previous_copy_and_says_where(self):
        old_digest = self.prepare_replace()
        with mock.patch.object(Path, "rename", self.renames_failing(OSError("disk full"), OSError("disk full"))):
            with self.assertRaises(ex.ExportError) as caught:
                self.run_export(["alpha"], replace=True)
        kept = list(self.out.parent.glob(".weaverskills-export-*"))
        self.assertEqual(len(kept), 1, "the folder that holds the only copy must survive")
        previous = kept[0] / "previous"
        self.assertEqual(ex.tree_digest(previous), old_digest)
        self.assertIn(str(previous), str(caught.exception))
        self.assertFalse((self.out / "alpha").exists())

    def test_interrupt_that_cannot_restore_keeps_the_copy_reports_it_and_keeps_interrupting(self):
        old_digest = self.prepare_replace()
        stderr = io.StringIO()
        with mock.patch.object(Path, "rename", self.renames_failing(KeyboardInterrupt(), OSError("disk full"))):
            with contextlib.redirect_stderr(stderr):
                with self.assertRaises(KeyboardInterrupt):
                    ex.export(self.repo, self.out, [self.by_name["alpha"]], replace=True)
        kept = list(self.out.parent.glob(".weaverskills-export-*"))
        self.assertEqual(len(kept), 1)
        self.assertEqual(ex.tree_digest(kept[0] / "previous"), old_digest)
        self.assertIn(str(kept[0] / "previous"), stderr.getvalue())

    def test_interrupt_during_the_restore_itself_keeps_the_copy_and_says_where(self):
        """A Ctrl-C that lands in the restore rename (not an OSError) must not delete the only copy."""
        old_digest = self.prepare_replace()
        stderr = io.StringIO()
        with mock.patch.object(Path, "rename", self.renames_failing(OSError("disk full"), KeyboardInterrupt())):
            with contextlib.redirect_stderr(stderr):
                with self.assertRaises(KeyboardInterrupt):
                    ex.export(self.repo, self.out, [self.by_name["alpha"]], replace=True)
        kept = list(self.out.parent.glob(".weaverskills-export-*"))
        self.assertEqual(len(kept), 1, "the folder that holds the only copy must survive")
        self.assertEqual(ex.tree_digest(kept[0] / "previous"), old_digest)
        self.assertIn(str(kept[0] / "previous"), stderr.getvalue())
        self.assertFalse((self.out / "alpha").exists())

    def test_second_interrupt_during_the_restore_keeps_the_copy(self):
        old_digest = self.prepare_replace()
        stderr = io.StringIO()
        with mock.patch.object(Path, "rename", self.renames_failing(KeyboardInterrupt(), KeyboardInterrupt())):
            with contextlib.redirect_stderr(stderr):
                with self.assertRaises(KeyboardInterrupt):
                    ex.export(self.repo, self.out, [self.by_name["alpha"]], replace=True)
        kept = list(self.out.parent.glob(".weaverskills-export-*"))
        self.assertEqual(len(kept), 1)
        self.assertEqual(ex.tree_digest(kept[0] / "previous"), old_digest)
        self.assertIn(str(kept[0] / "previous"), stderr.getvalue())

    def test_interrupt_after_the_restore_completed_leaves_no_debris(self):
        """If the rename finished before the interrupt landed, the copy is back and nothing needs keeping."""
        old_digest = self.prepare_replace()
        real_rename = Path.rename

        def rename(path, destination):
            if path.parent.name.startswith(".weaverskills-export-"):
                if path.name == "alpha":
                    raise OSError("disk full")
                if path.name == "previous":
                    real_rename(path, destination)
                    raise KeyboardInterrupt()
            return real_rename(path, destination)

        with mock.patch.object(Path, "rename", rename):
            with self.assertRaises(KeyboardInterrupt):
                self.run_export(["alpha"], replace=True)
        self.assertEqual(ex.tree_digest(self.out / "alpha"), old_digest)
        self.assertFalse(list(self.out.parent.glob(".weaverskills-export-*")))

    def test_interrupted_first_export_leaves_nothing_behind(self):
        with mock.patch.object(Path, "rename", self.renames_failing(KeyboardInterrupt())):
            with self.assertRaises(KeyboardInterrupt):
                self.run_export(["alpha"])
        self.assertFalse((self.out / "alpha").exists())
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
    ROOT = "project"  # the folder that holds the host folder in self.host
    APPROVAL = "decisions/0001-install-alpha-and-beta.md"

    @staticmethod
    def record(number="0001", title="install", status="accepted", decided="owner, message of 2026-11-25",
               approval="project={project}; root={root}; skills={skills}", body="", project="Test Office",
               root="project", skills="alpha, beta") -> str:
        """A decision record. `approval` None leaves the install line out; `decided` None leaves that line out."""
        lines = [f"# {number} — {title}", "", f"- **Status:** {status}", "- **Date:** 2026-11-25"]
        if decided is not None:
            lines.append(f"- **Decided by:** {decided}")
        if approval is not None:
            lines.append("- **Install approval:** " + approval.format(project=project, root=root, skills=skills))
        return "\n".join(lines) + "\n\n## Context\n\n" + (body or f"The owner approved installing {skills} in {project}.") + "\n"

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        base = Path(self._tmp.name).resolve()
        self.base = base
        self.repo = base / "repo"
        self.origin = base / "origin.git"
        self.out = base / "staging"
        self.host = base / self.ROOT / ".claude" / "skills"
        self.entries = make_repo(self.repo)
        self.by_name = {e["name"]: e for e in self.entries}
        for number, title, status, skills, project in (
            ("0001", "install alpha and beta", "accepted", "alpha, beta", self.PROJECT),
            ("0002", "proposed install", "proposed", "alpha", self.PROJECT),
            ("0003", "install gamma only", "accepted. Not yet copied", "gamma", self.PROJECT),
            ("0004", "install alpha elsewhere", "accepted", "alpha", "Some Other Project"),
            ("0005", "install alphabet", "accepted", "alphabet-soup", self.PROJECT),
        ):
            write(self.repo / "decisions" / f"{number}-{title.replace(' ', '-')}.md",
                  self.record(number, title, status, skills=skills, project=project))
        # Accepted, owner-decided records that mention alpha and the project without approving an install of it.
        write(self.repo / "decisions" / "0008-storage-only.md",
              self.record("0008", "storage only", approval=None,
                          body=f"Storing alpha for {self.PROJECT} is allowed. This does not authorize installing it."))
        write(self.repo / "decisions" / "0009-mentions-alpha-in-prose.md",
              self.record("0009", "mentions alpha", skills="beta", body=f"Earlier, alpha was installed in {self.PROJECT}."))
        # alpha for every project on the machine, and alpha for one other project folder.
        write(self.repo / "decisions" / "0010-install-alpha-user-wide.md",
              self.record("0010", "install alpha user wide", skills="alpha", approval="project={project}; scope=user; skills={skills}"))
        write(self.repo / "decisions" / "0011-install-alpha-in-another-folder.md",
              self.record("0011", "install alpha in another folder", skills="alpha", root="elsewhere"))
        run_git(self.repo, "init", "-q")
        run_git(self.repo, "add", "-A")
        run_git(self.repo, "commit", "-q", "-m", "initial")
        self.head = run_git(self.repo, "rev-parse", "HEAD")
        # A real remote: the exporter fetches `main` from it, so `main` here is what a merge produced.
        run_git(base, "init", "--bare", "-q", str(self.origin))
        run_git(self.repo, "remote", "add", "origin", str(self.origin))
        self.push_main()
        patcher = mock.patch.object(ex, "CANONICAL_REMOTE", re.compile(re.escape(str(self.origin))))
        patcher.start()
        self.addCleanup(patcher.stop)

    def push_main(self) -> None:
        run_git(self.repo, "push", "-q", "origin", "HEAD:refs/heads/main")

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
        self.assertEqual(marker["approval_remote"], str(self.origin))
        self.assertEqual(marker["approval_main_commit"], run_git(self.origin, "rev-parse", "refs/heads/main"))
        self.assertEqual((marker["install_scope"], marker["install_root"]), ("project", self.ROOT))
        self.assertEqual(marker["output_dir"], str(self.host))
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
        text = ("- **Install approval:** project=Office A; root=a; skills=x, y\n"
                "- **Install approval:** project=Office B; scope=user; skills=z\n"
                "- **Install approval:** project=Office C;root=c;skills = q\n"        # `skills =` is not the key
                "- **Install approval:**project=Office D; root=d; skills=r\n"             # no space after the label is fine
                "- **Install approval:** project=Office E; skills=s\n"                # no destination: the old format
                "- **Install approval:** project=Office F; root=a/b; skills=t\n"      # a root is one folder name
                "- **Install approval:** project=Office G; scope=machine; skills=u\n"
                "Install approval: project=Office H; root=h; skills=v\n"              # not a list item
                "- **Install approval:** (project=<name>; root=<folder>; skills=<a>, <b>)\n")  # placeholder text
        self.assertEqual(ex.approved_installs(text), [
            ex.Approval("Office A", "project", "a", frozenset({"x", "y"})),
            ex.Approval("Office B", "user", None, frozenset({"z"})),
            ex.Approval("Office D", "project", "d", frozenset({"r"})),
        ])

    def test_decision_template_placeholder_is_not_an_approval(self):
        template = (REAL_ROOT / "decisions" / "_TEMPLATE.md").read_text(encoding="utf-8")
        self.assertEqual(ex.approved_installs(template), [])

    def unmerged_record(self, **kwargs) -> str:
        """Commit an accepted, owner-decided record for alpha on this checkout only; return its path."""
        ref = "decisions/0006-unmerged.md"
        write(self.repo / ref, self.record("0006", "unmerged", skills="alpha", **kwargs))
        self.commit_all("record on a working branch only")
        return ref

    def test_record_that_is_not_on_main_is_refused(self):
        ref = self.unmerged_record()
        with self.assertRaisesRegex(ex.ExportError, "is not on main of"):
            self.install(approval_ref=ref)
        self.assertFalse(self.host.exists())

    def test_a_forged_remote_tracking_ref_is_not_trusted(self):
        ref = self.unmerged_record()
        run_git(self.repo, "update-ref", "refs/remotes/origin/main", "HEAD")  # anything that runs git here can do this
        with self.assertRaisesRegex(ex.ExportError, "is not on main of"):
            self.install(approval_ref=ref)
        self.assertFalse(self.host.exists())

    def test_a_local_branch_named_origin_main_does_not_stand_in_for_main(self):
        ref = self.unmerged_record()
        run_git(self.repo, "branch", "origin/main", "HEAD")  # `origin/main` then names this branch, not the remote ref
        with self.assertRaisesRegex(ex.ExportError, "is not on main of"):
            self.install(approval_ref=ref)
        self.assertFalse(self.host.exists())

    def test_a_stale_tracking_ref_is_ignored_and_left_alone(self):
        ref = self.unmerged_record()
        old = self.head
        self.push_main()  # merged on the remote ...
        run_git(self.repo, "update-ref", "refs/remotes/origin/main", old)  # ... but this checkout last fetched before that
        self.install(approval_ref=ref)
        self.assertTrue((self.host / "alpha" / "SKILL.md").is_file())
        marker = json.loads((self.host / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(marker["approval_main_commit"], run_git(self.repo, "rev-parse", "HEAD"))
        self.assertEqual(run_git(self.repo, "rev-parse", "refs/remotes/origin/main"), old,
                         "the check fetches into a scratch repository; it does not touch the checkout's own refs")

    def test_the_fetch_leaves_the_checkout_unchanged(self):
        before = (run_git(self.repo, "for-each-ref"), sorted(p.name for p in (self.repo / ".git").iterdir()),
                  run_git(self.repo, "status", "--porcelain"))
        self.install()
        after = (run_git(self.repo, "for-each-ref"), sorted(p.name for p in (self.repo / ".git").iterdir()),
                 run_git(self.repo, "status", "--porcelain"))
        self.assertEqual(after, before, "no new refs, no FETCH_HEAD, no objects pulled into the checkout's own repository")

    def test_the_scratch_repository_is_removed_whether_the_check_passes_or_not(self):
        scratch = self.base / "scratch-tmp"
        scratch.mkdir()
        ref = self.unmerged_record()
        with mock.patch.object(tempfile, "tempdir", str(scratch)):
            with self.assertRaisesRegex(ex.ExportError, "is not on main of"):
                self.install(approval_ref=ref)  # fetched, then refused: the record is not on main
            self.install()  # fetched and accepted
            run_git(self.repo, "remote", "set-url", "origin", str(self.base / "gone.git"))
            with mock.patch.object(ex, "CANONICAL_REMOTE", re.compile(re.escape(str(self.base / "gone.git")))):
                with self.assertRaisesRegex(ex.ExportError, "could not fetch main"):
                    self.install()  # the fetch itself failed
        self.assertEqual(list(scratch.iterdir()), [])

    # -- repository-local settings must not choose where main is fetched from ---------------------------------
    def forged_main(self) -> Path:
        """A bare repository whose `main` holds this checkout's HEAD, which stands for a main the owner never merged."""
        forged = self.base / "forged.git"
        run_git(self.base, "init", "--bare", "-q", str(forged))
        run_git(self.repo, "push", "-q", str(forged), "HEAD:refs/heads/main")
        return forged

    def script(self, relative: str, body: str) -> Path:
        path = self.base / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
        path.chmod(0o755)
        return path

    @unittest.skipIf(os.name == "nt", "the stand-in programs are shell scripts")
    def test_a_repo_local_remote_setting_cannot_redirect_the_fetch_of_main(self):
        """`remote.origin.uploadpack` in the checkout's config names the program that serves a fetch of `origin`."""
        ref = self.unmerged_record()
        forged, used = self.forged_main(), self.base / "uploadpack.log"
        serves_forged = self.script("serve-forged", f'echo ran >> "{used}"\nexec git-upload-pack "{forged}"\n')
        run_git(self.repo, "config", "remote.origin.uploadpack", str(serves_forged))
        with self.assertRaisesRegex(ex.ExportError, "is not on main of"):
            self.install(approval_ref=ref)
        self.assertFalse(used.exists(), "the checkout's own configuration was used to fetch main")
        self.assertFalse(self.host.exists())

    @unittest.skipIf(os.name == "nt", "the stand-in programs are shell scripts")
    def test_a_repo_local_ssh_command_cannot_redirect_the_fetch_of_main(self):
        """origin still reads as the canonical SSH URL, but `core.sshCommand` would send the fetch to another repository."""
        ref = self.unmerged_record()
        forged, used = self.forged_main(), self.base / "ssh.log"
        run_git(self.repo, "remote", "set-url", "origin", "git@github.com:mountainjusticelaw-spec/WeaverSkills.git")
        run_git(self.repo, "config", "core.sshCommand", str(self.script("serve-forged-ssh", f'echo ran >> "{used}"\nexec git-upload-pack "{forged}"\n')))
        fake_ssh = self.script("bin/ssh", "exit 255\n")  # all the real fetch can reach: the test never touches a network
        empty_home = self.base / "empty-home"
        empty_home.mkdir()
        environment = {"PATH": f"{fake_ssh.parent}{os.pathsep}{os.environ['PATH']}", "HOME": str(empty_home),
                       "XDG_CONFIG_HOME": str(empty_home)}
        with mock.patch.object(ex, "CANONICAL_REMOTE", REAL_CANONICAL_REMOTE), mock.patch.dict(os.environ, environment):
            with self.assertRaisesRegex(ex.ExportError, "could not fetch main"):
                self.install(approval_ref=ref)
        self.assertFalse(used.exists(), "the checkout's own configuration was used to fetch main")
        self.assertFalse(self.host.exists())

    def test_a_remote_that_is_not_this_repository_is_refused(self):
        for url in ("https://example.com/mountainjusticelaw-spec/WeaverSkills.git",
                    "https://github.com/someone-else/WeaverSkills.git", str(self.base / "look-alike.git")):
            with self.subTest(url=url):
                run_git(self.repo, "remote", "set-url", "origin", url)
                with self.assertRaisesRegex(ex.ExportError, "not this repository's GitHub remote"):
                    self.install()
        self.assertFalse(self.host.exists())

    SECRET = "ghs_SECRETTOKEN0123456789"

    def test_a_credentialed_origin_url_is_never_printed(self):
        """A remote URL can carry `user:token@`; refusing it must not echo the token."""
        for url in (f"https://x-access-token:{self.SECRET}@github.com/someone-else/WeaverSkills.git",
                    f"https://{self.SECRET}@github.com/mountainjusticelaw-spec/WeaverSkills.git"):
            with self.subTest(url=url):
                run_git(self.repo, "remote", "set-url", "origin", url)
                with mock.patch.object(ex, "CANONICAL_REMOTE", REAL_CANONICAL_REMOTE):
                    with self.assertRaises(ex.ExportError) as caught:
                        self.install()
                self.assertNotIn(self.SECRET, str(caught.exception))
                self.assertIn("not this repository's GitHub remote", str(caught.exception))
        self.assertFalse(self.host.exists())

    def test_a_token_added_by_insteadof_is_never_printed(self):
        """`git remote get-url` applies url.<base>.insteadOf, so a clean origin can come back with a token in it."""
        run_git(self.repo, "remote", "set-url", "origin", "https://github.com/mountainjusticelaw-spec/WeaverSkills.git")
        run_git(self.repo, "config", f"url.https://x-access-token:{self.SECRET}@github.com/.insteadOf", "https://github.com/")
        self.assertIn(self.SECRET, run_git(self.repo, "remote", "get-url", "origin"),
                      "this git no longer expands insteadOf on get-url; the test no longer reproduces the leak")
        with mock.patch.object(ex, "CANONICAL_REMOTE", REAL_CANONICAL_REMOTE):
            with self.assertRaises(ex.ExportError) as caught:
                self.install()
        self.assertNotIn(self.SECRET, str(caught.exception))
        self.assertFalse(self.host.exists())

    def test_a_credentialed_scp_style_origin_is_never_printed(self):
        """The scp-like form (`user@host:path`) carries no `://`, so it needs its own redaction."""
        for url in (f"{self.SECRET}@github.com:mountainjusticelaw-spec/WeaverSkills.git",
                    f"x-access-token:{self.SECRET}@github.com:someone-else/WeaverSkills.git"):
            with self.subTest(url=url):
                run_git(self.repo, "remote", "set-url", "origin", url)
                with mock.patch.object(ex, "CANONICAL_REMOTE", REAL_CANONICAL_REMOTE):
                    with self.assertRaises(ex.ExportError) as caught:
                        self.install()
                self.assertNotIn(self.SECRET, str(caught.exception))
                self.assertIn("not this repository's GitHub remote", str(caught.exception))
        self.assertFalse(self.host.exists())

    def test_an_scp_style_token_added_by_insteadof_is_never_printed(self):
        run_git(self.repo, "remote", "set-url", "origin", "https://github.com/mountainjusticelaw-spec/WeaverSkills.git")
        run_git(self.repo, "config", f"url.{self.SECRET}@github.com:.insteadOf", "https://github.com/")
        self.assertIn(self.SECRET, run_git(self.repo, "remote", "get-url", "origin"),
                      "this git no longer expands insteadOf on get-url; the test no longer reproduces the leak")
        with mock.patch.object(ex, "CANONICAL_REMOTE", REAL_CANONICAL_REMOTE):
            with self.assertRaises(ex.ExportError) as caught:
                self.install()
        self.assertNotIn(self.SECRET, str(caught.exception))
        self.assertFalse(self.host.exists())

    def test_git_output_in_a_failed_fetch_is_redacted(self):
        real_run = subprocess.run

        def run(command, *args, **kwargs):
            if "fetch" in command:
                raise subprocess.CalledProcessError(
                    128, command, stderr=f"fatal: unable to access 'https://x-access-token:{self.SECRET}@github.com/x/': 403")
            return real_run(command, *args, **kwargs)

        with mock.patch.object(ex.subprocess, "run", run):
            with self.assertRaisesRegex(ex.ExportError, "could not fetch main") as caught:
                self.install()
        self.assertNotIn(self.SECRET, str(caught.exception))
        self.assertFalse(self.host.exists())

    def test_redact_userinfo(self):
        self.assertEqual(ex.redact_userinfo("https://user:tok@github.com/a/b.git"), "https://***@github.com/a/b.git")
        self.assertEqual(ex.redact_userinfo("fatal: 'https://tok@github.com/a' and 'ssh://git@github.com/b'"),
                         "fatal: 'https://***@github.com/a' and 'ssh://***@github.com/b'")
        for clean in ("https://github.com/a/b.git", "git@github.com:a/b.git", "/srv/mirror/b.git", ""):
            self.assertEqual(ex.redact_userinfo(clean), clean)

    def test_redact_userinfo_covers_scp_style_urls(self):
        self.assertEqual(ex.redact_userinfo("tok@github.com:a/b.git"), "***@github.com:a/b.git")
        self.assertEqual(ex.redact_userinfo("x-access-token:tok@github.com:a/b.git"), "***@github.com:a/b.git")
        self.assertEqual(ex.redact_userinfo("origin is 'tok@github.com:a/b.git', not 'git@github.com:c/d.git'"),
                         "origin is '***@github.com:a/b.git', not 'git@github.com:c/d.git'")
        self.assertEqual(ex.redact_userinfo("fatal: unable to access 'https://u:tok@github.com/a/': 403"),
                         "fatal: unable to access 'https://***@github.com/a/': 403")
        once = ex.redact_userinfo("see https://u:tok@github.com/a and tok@github.com:a/b.git")
        self.assertNotIn("tok", once)
        self.assertEqual(ex.redact_userinfo(once), once)  # redacting twice changes nothing

    def test_canonical_remote_pattern(self):
        for url in ("https://github.com/mountainjusticelaw-spec/WeaverSkills.git",
                    "https://github.com/mountainjusticelaw-spec/WeaverSkills",
                    "git@github.com:mountainjusticelaw-spec/WeaverSkills.git",
                    "ssh://git@github.com/mountainjusticelaw-spec/WeaverSkills.git"):
            self.assertTrue(REAL_CANONICAL_REMOTE.fullmatch(url), url)
        for url in ("https://github.com/mountainjusticelaw-spec/WeaverSkills-fork.git",
                    "https://github.com.evil.example/mountainjusticelaw-spec/WeaverSkills.git",
                    "https://github.com/evil/mountainjusticelaw-spec/WeaverSkills",
                    "http://github.com/mountainjusticelaw-spec/WeaverSkills",
                    "https://github.com/mountainjusticelaw-spec/WeaverSkills.git/extra",
                    "/srv/mirror/WeaverSkills.git", ""):
            self.assertFalse(REAL_CANONICAL_REMOTE.fullmatch(url), url)

    def test_unreachable_remote_is_refused_even_when_a_local_ref_would_pass(self):
        gone = self.base / "gone.git"  # the earlier fetch left refs/remotes/origin/main pointing at the merged record
        run_git(self.repo, "remote", "set-url", "origin", str(gone))
        with mock.patch.object(ex, "CANONICAL_REMOTE", re.compile(re.escape(str(gone)))):
            with self.assertRaisesRegex(ex.ExportError, "could not fetch main"):
                self.install()
        self.assertFalse(self.host.exists())

    def test_main_that_no_longer_exists_on_the_remote_is_refused(self):
        run_git(self.origin, "update-ref", "-d", "refs/heads/main")
        with self.assertRaisesRegex(ex.ExportError, "could not fetch main"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_install_without_an_origin_remote_is_refused(self):
        run_git(self.repo, "remote", "remove", "origin")
        with self.assertRaisesRegex(ex.ExportError, "no 'origin' remote"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_record_edited_after_it_was_merged_is_refused(self):
        record = self.repo / self.APPROVAL
        record.write_text(record.read_text(encoding="utf-8") + "\nEdited after the merge.\n", encoding="utf-8")
        self.commit_all("edit the record on this branch only")
        with self.assertRaisesRegex(ex.ExportError, "differs from its copy on main of"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_uncommitted_record_edit_is_refused(self):
        record = self.repo / self.APPROVAL
        record.write_text(record.read_text(encoding="utf-8") + "\nUncommitted.\n", encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.install()
        self.assertFalse(self.host.exists())

    FLAGS = ("skip-worktree", "assume-unchanged")

    def test_index_flags_hide_an_edit_from_git_status(self):
        """The premise of the tests below, checked rather than assumed: `git status` does not see these edits."""
        notes = self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md"
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", str(notes.relative_to(self.repo)))
                write(notes, f"edited under {flag}\n")
                self.assertEqual(run_git(self.repo, "status", "--porcelain", "--untracked-files=all"), "")
                run_git(self.repo, "update-index", f"--no-{flag}", str(notes.relative_to(self.repo)))
                run_git(self.repo, "checkout", "--", str(notes.relative_to(self.repo)))

    def test_skill_file_edit_hidden_by_an_index_flag_is_recorded_as_dirty(self):
        notes = self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md"
        rel = str(notes.relative_to(self.repo))
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", rel)
                write(notes, f"edited under {flag}\n")
                out = self.base / f"staging-{flag}"
                self.export(out)
                marker = json.loads((out / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
                self.assertIs(marker["source_tree_dirty"], True)
                run_git(self.repo, "update-index", f"--no-{flag}", rel)
                run_git(self.repo, "checkout", "--", rel)

    def test_install_refuses_a_skill_file_edit_hidden_by_an_index_flag(self):
        notes = self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md"
        rel = str(notes.relative_to(self.repo))
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", rel)
                write(notes, f"edited under {flag}\n")
                with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
                    self.install()
                self.assertFalse(self.host.exists())
                run_git(self.repo, "update-index", f"--no-{flag}", rel)
                run_git(self.repo, "checkout", "--", rel)

    def test_install_refuses_catalog_edit_hidden_by_an_index_flag(self):
        catalog = self.repo / "catalog.json"
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", "catalog.json")
                catalog.write_text(catalog.read_text(encoding="utf-8") + "\n ", encoding="utf-8")
                with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
                    self.install()
                self.assertFalse(self.host.exists())
                run_git(self.repo, "update-index", f"--no-{flag}", "catalog.json")
                run_git(self.repo, "checkout", "--", "catalog.json")

    def test_install_refuses_a_record_edit_hidden_by_an_index_flag(self):
        record = self.repo / self.APPROVAL
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", self.APPROVAL)
                record.write_text(record.read_text(encoding="utf-8") + "\nEdited under a flag.\n", encoding="utf-8")
                with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
                    self.install()
                self.assertFalse(self.host.exists())
                run_git(self.repo, "update-index", f"--no-{flag}", self.APPROVAL)
                run_git(self.repo, "checkout", "--", self.APPROVAL)

    def test_an_index_flag_on_an_unchanged_file_still_counts_as_dirty(self):
        """Conservative by design: the flag stops git from looking, so the tool cannot say the file matches."""
        rel = "skills/legal/alpha/references/notes.md"
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", rel)
                with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
                    self.install()
                run_git(self.repo, "update-index", f"--no-{flag}", rel)

    def test_a_flag_on_another_skills_file_does_not_make_this_one_dirty(self):
        rel = "skills/web/gamma/references/notes.md"
        for flag in self.FLAGS:
            with self.subTest(flag=flag):
                run_git(self.repo, "update-index", f"--{flag}", rel)
                self.export(self.base / f"staging-{flag}")
                marker = json.loads((self.base / f"staging-{flag}" / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
                self.assertIs(marker["source_tree_dirty"], False)
                run_git(self.repo, "update-index", f"--no-{flag}", rel)

    def exclude(self, *patterns: str) -> None:
        """Ignore patterns through `.git/info/exclude`, the way a global or local ignore file would."""
        with (self.repo / ".git" / "info" / "exclude").open("a", encoding="utf-8") as handle:
            handle.write("\n".join(patterns) + "\n")

    def test_ignored_file_in_a_skill_is_recorded_as_dirty(self):
        """`git status` hides ignored files, but the copy includes them: a stray `.env` would be installed."""
        self.exclude(".env")
        stray = self.repo / "skills" / "legal" / "alpha" / ".env"
        write(stray, "TOKEN=not-a-real-token\n")
        self.assertEqual(run_git(self.repo, "status", "--porcelain", "--untracked-files=all"), "")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], True)
        self.assertTrue((self.out / "alpha" / ".env").exists())  # why it has to count as a change

    def test_install_refuses_an_ignored_file_in_a_skill(self):
        self.exclude(".env")
        write(self.repo / "skills" / "legal" / "alpha" / ".env", "TOKEN=not-a-real-token\n")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_ignored_junk_the_copy_skips_does_not_make_a_skill_dirty(self):
        """Running a script inside a skill leaves ignored bytecode behind; that must not block an install."""
        self.exclude("__pycache__/", "*.pyc", ".DS_Store")
        package = self.repo / "skills" / "legal" / "alpha"
        write(package / "scripts" / "__pycache__" / "other.cpython-312.pyc")
        write(package / ".DS_Store")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], False)
        self.install()
        self.assertTrue((self.host / "alpha" / ex.MARKER).is_file())

    def test_ignored_file_in_another_skill_does_not_make_this_one_dirty(self):
        self.exclude(".env")
        write(self.repo / "skills" / "web" / "gamma" / ".env", "TOKEN=not-a-real-token\n")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], False)

    def test_ignored_directory_in_a_skill_is_recorded_as_dirty(self):
        """An ignored folder (a `.venv/`, a `build/`) is copied whole, so its files must count as a change.

        Pins the behavior of `git ls-files --others --ignored` without `--directory`: git lists the files
        inside an ignored directory, not just the directory, so the check needs no extra flag.
        """
        self.exclude(".venv/", "build/")
        package = self.repo / "skills" / "legal" / "alpha"
        write(package / ".venv" / "lib" / "site.py", "# not part of the skill\n")
        write(package / "build" / "out.txt", "built\n")
        self.assertEqual(run_git(self.repo, "status", "--porcelain", "--untracked-files=all"), "")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], True)
        self.assertTrue((self.out / "alpha" / ".venv" / "lib" / "site.py").is_file())  # why it has to count
        self.assertTrue((self.out / "alpha" / "build" / "out.txt").is_file())

    def test_install_refuses_an_ignored_directory_in_a_skill(self):
        self.exclude(".venv/")
        write(self.repo / "skills" / "legal" / "alpha" / ".venv" / "lib" / "site.py", "# not part of the skill\n")
        with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
            self.install()
        self.assertFalse(self.host.exists())

    def test_ignored_directory_holding_only_junk_does_not_make_a_skill_dirty(self):
        """A folder whose only content is bytecode the copy skips has nothing to ship, so it must not block."""
        self.exclude("cache/", "*.pyc")
        write(self.repo / "skills" / "legal" / "alpha" / "cache" / "__pycache__" / "x.cpython-312.pyc")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], False)
        self.assertFalse((self.out / "alpha" / "cache" / "__pycache__").exists())

    def test_ignored_directory_in_another_skill_does_not_make_this_one_dirty(self):
        self.exclude(".venv/")
        write(self.repo / "skills" / "web" / "gamma" / ".venv" / "lib" / "site.py", "# not part of the skill\n")
        self.export(self.out)
        self.assertIs(self.marker()["source_tree_dirty"], False)

    # -- git's own environment must not decide what git is asked about --------------------------------------
    def clean_snapshot(self) -> Path:
        """A second checkout of the same commit, which stays clean while the repository under test is edited."""
        snapshot = self.base / "snapshot"
        run_git(self.base, "clone", "-q", str(self.repo), str(snapshot))
        return snapshot

    def test_git_work_tree_in_the_environment_cannot_make_an_edited_skill_read_as_clean(self):
        snapshot = self.clean_snapshot()
        write(self.repo / "skills" / "legal" / "alpha" / "references" / "notes.md", "edited\n")
        for number, (label, variables) in enumerate({
            "GIT_WORK_TREE": {"GIT_WORK_TREE": str(snapshot)},
            "GIT_DIR and GIT_WORK_TREE": {"GIT_DIR": str(snapshot / ".git"), "GIT_WORK_TREE": str(snapshot)},
        }.items()):
            with self.subTest(variables=label), mock.patch.dict(os.environ, variables):
                self.out = self.base / f"staging-{number}"
                self.export(self.out)
                self.assertIs(self.marker()["source_tree_dirty"], True)
                with self.assertRaisesRegex(ex.ExportError, "uncommitted changes"):
                    self.install()
                self.assertFalse(self.host.exists())

    def test_git_dir_in_the_environment_cannot_move_the_install_checks_to_another_repository(self):
        """Reads, the origin check and the fetch all act on --repo-root's own repository, whatever GIT_DIR names."""
        snapshot = self.clean_snapshot()  # its origin is this repository's folder, which is not the canonical remote
        run_git(self.repo, "update-ref", "-d", "refs/remotes/origin/main")
        snapshot_refs = run_git(snapshot, "for-each-ref")
        with mock.patch.dict(os.environ, {"GIT_DIR": str(snapshot / ".git")}):
            self.install()
        marker = json.loads((self.host / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
        self.assertEqual(marker["source_repo_revision"], self.head)
        self.assertEqual(marker["approval_remote"], str(self.origin))
        self.assertEqual(marker["approval_main_commit"], run_git(self.origin, "rev-parse", "refs/heads/main"))
        self.assertEqual(run_git(snapshot, "for-each-ref"), snapshot_refs, "the other repository GIT_DIR names is not touched")
        self.assertEqual(run_git(self.repo, "for-each-ref", "refs/remotes"), "", "the fetch writes no refs into the checkout")

    def test_git_calls_run_without_repository_index_or_config_variables(self):
        poisoned = {name: "x" for name in (
            "GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR", "GIT_OBJECT_DIRECTORY",
            "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE", "GIT_CONFIG_COUNT", "GIT_CONFIG_KEY_0",
            "GIT_CONFIG_VALUE_0", "GIT_CONFIG_PARAMETERS", "GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM",
            "GIT_EXEC_PATH", "GIT_TEMPLATE_DIR", "GIT_DISCOVERY_ACROSS_FILESYSTEM", "GIT_FUTURE_SETTING",
        )}
        transport = {"GIT_ASKPASS": "/bin/askpass", "GIT_SSH_COMMAND": "ssh -i k", "GIT_SSL_CAINFO": "/ca.pem"}
        with mock.patch.dict(os.environ, {**poisoned, **transport, "GIT_CEILING_DIRECTORIES": "/nowhere", "KEEP_ME": "1"}):
            local, fetch = ex.git_env(), ex.git_env(fetch=True)
        for name in poisoned:
            self.assertNotIn(name, local, name)
            self.assertNotIn(name, fetch, name)
        for name in transport:
            self.assertNotIn(name, local, name)  # only the fetch needs them
            self.assertEqual(fetch[name], transport[name], name)
        for env in (local, fetch):
            self.assertEqual(env["GIT_CEILING_DIRECTORIES"], "/nowhere", "it can only stop git finding a repository")
            self.assertEqual(env["KEEP_ME"], "1", "variables that are not git's are left alone")

    def test_approval_is_read_from_the_committed_record_not_the_working_tree(self):
        """The text that is parsed must be the blob that is compared with main, whatever the working tree holds."""
        ref = "decisions/0003-install-gamma-only.md"  # committed: accepted, approves gamma only
        record = self.repo / ref
        record.write_text(record.read_text(encoding="utf-8").replace("skills=gamma", "skills=gamma, alpha"), encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "does not name skill 'alpha'"):
            ex.check_approval(self.repo, ref, ["alpha"], self.PROJECT, ex.host_location(self.host))

    def test_approval_status_is_read_from_the_committed_record_too(self):
        ref = "decisions/0002-proposed-install.md"  # committed: Status proposed
        record = self.repo / ref
        record.write_text(record.read_text(encoding="utf-8").replace("**Status:** proposed", "**Status:** accepted"), encoding="utf-8")
        with self.assertRaisesRegex(ex.ExportError, "not an accepted decision"):
            ex.check_approval(self.repo, ref, ["alpha"], self.PROJECT, ex.host_location(self.host))

    def test_a_record_deleted_from_the_working_tree_is_still_read_from_the_commit(self):
        """Reading from the commit means a working-tree state cannot change what the record says, up or down."""
        (self.repo / self.APPROVAL).unlink()
        found = ex.check_approval(self.repo, self.APPROVAL, ["alpha"], self.PROJECT, ex.host_location(self.host))
        self.assertEqual(found["blob"], run_git(self.repo, "rev-parse", f"HEAD:{self.APPROVAL}"))

    def test_install_with_a_symlinked_record_is_refused(self):
        record = self.repo / "decisions" / "0007-link.md"
        try:
            os.symlink(self.repo / self.APPROVAL, record)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links not available")
        self.commit_all("add link")
        self.push_main()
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


    # -- who decided it, and where it may be installed ------------------------------------------------------
    def test_record_must_say_the_owner_decided_it(self):
        for decided in ("agent, for an implemented convention", "Claude session session_01", "the owner", "ownership committee", None):
            with self.subTest(decided=decided):
                write(self.repo / "decisions" / "0006-decided.md",
                      self.record("0006", f"decided by {decided}", skills="alpha", decided=decided))
                self.commit_all("probe")
                with self.assertRaisesRegex(ex.ExportError, "does not say the owner decided it"):
                    self.install(approval_ref="decisions/0006-decided.md")
        self.assertFalse(self.host.exists())

    def test_owner_decision_is_accepted_whatever_its_case_and_wording(self):
        write(self.repo / "decisions" / "0006-decided.md",
              self.record("0006", "owner decided", skills="alpha", decided="Owner (message of 2026-11-25, quoted below)"))
        self.commit_all("record")
        self.push_main()
        self.install(approval_ref="decisions/0006-decided.md")
        self.assertTrue((self.host / "alpha" / "SKILL.md").is_file())

    def test_install_folder_must_be_the_root_the_record_names(self):
        for other in (".claude", ".cursor", ".agents", ".codex"):
            host = self.base / "other" / other / "skills"
            with self.subTest(host=str(host)):
                with self.assertRaisesRegex(ex.ExportError, "different destination"):
                    self.export(host, approval_ref=self.APPROVAL, project=self.PROJECT)
                self.assertFalse(host.exists())
        self.assertFalse((self.base / "other").exists())

    def test_every_host_folder_in_the_named_project_is_covered(self):
        for host in (".claude/skills", ".cursor/skills", ".agents/skills", ".codex/skills"):
            target = self.base / self.ROOT / host
            with self.subTest(host=host):
                self.export(target, approval_ref=self.APPROVAL, project=self.PROJECT)
                self.assertTrue((target / "alpha" / "SKILL.md").is_file())

    def test_a_record_for_another_folder_does_not_cover_this_one(self):
        ref = "decisions/0011-install-alpha-in-another-folder.md"
        with self.assertRaisesRegex(ex.ExportError, "different destination"):
            self.install(approval_ref=ref)
        self.assertFalse(self.host.exists())
        elsewhere = self.base / "elsewhere" / ".claude" / "skills"
        self.export(elsewhere, approval_ref=ref, project=self.PROJECT)
        self.assertTrue((elsewhere / "alpha" / "SKILL.md").is_file())

    def test_user_wide_folder_needs_scope_user(self):
        home = self.base / "home"
        with mock.patch.object(Path, "home", return_value=home):
            for host in (home / ".claude" / "skills", home / ".agents" / "skills", home / ".codex" / "skills",
                         home / ".cursor" / "skills", home / ".claude" / "plugins" / "p" / "skills"):
                with self.subTest(host=str(host)):
                    with self.assertRaisesRegex(ex.ExportError, "different destination"):  # the record says root=project
                        self.export(host, approval_ref=self.APPROVAL, project=self.PROJECT)
                    self.assertFalse(host.exists())

    def test_scope_user_record_covers_the_user_wide_folder_and_not_a_project_folder(self):
        ref = "decisions/0010-install-alpha-user-wide.md"
        home = self.base / "home"
        with mock.patch.object(Path, "home", return_value=home):
            self.export(home / ".claude" / "skills", approval_ref=ref, project=self.PROJECT)
            marker = json.loads((home / ".claude" / "skills" / "alpha" / ex.MARKER).read_text(encoding="utf-8"))
            self.assertEqual((marker["install_scope"], marker["install_root"]), ("user", None))
            self.assertEqual(marker["output_dir"], str(home / ".claude" / "skills"))
            with self.assertRaisesRegex(ex.ExportError, "different destination"):
                self.install(approval_ref=ref)
            self.assertFalse(self.host.exists())

    def test_host_location_classification(self):
        home = self.base / "home"
        with mock.patch.object(Path, "home", return_value=home):
            cases = {
                home / ".claude" / "skills": ("user", None),
                home / ".claude" / "plugins" / "p" / "skills": ("user", None),
                home / ".claude" / "projects" / "x" / ".claude" / "skills": ("user", None),  # the outermost one decides
                home / "work" / "office" / ".claude" / "skills": ("project", "office"),
                home / "work" / "office" / ".Cursor" / "Skills": ("project", "office"),
                self.base / "project" / ".agents" / "skills": ("project", "project"),
                Path("/.claude/skills"): ("user", None),
                Path("/etc/codex/skills"): ("user", None),
                Path("/etc/codex/skills/alpha"): ("user", None),
            }
            for path, expected in cases.items():
                self.assertEqual(tuple(ex.host_location(path) or ()), expected, str(path))
            for staging in (home / "staging", home / "work" / "office" / "skills", Path("/tmp/x")):
                self.assertIsNone(ex.host_location(staging), str(staging))
        with mock.patch.object(Path, "home", return_value=self.base / self.ROOT):
            self.assertEqual(tuple(ex.host_location(self.host)), ("user", None), "a project that is the home folder is user-wide")

    @unittest.skipIf(pwd is None, "no password database on this platform")
    def test_a_redirected_home_variable_does_not_make_the_real_home_a_project_folder(self):
        real_home, redirected = self.base / "elsewhere", self.base / "redirected"
        entry = mock.Mock(pw_dir=str(real_home))
        # Record 0011 approves alpha for the project folder named "elsewhere" only, not for a user-wide folder.
        ref = "decisions/0011-install-alpha-in-another-folder.md"
        with mock.patch("pwd.getpwuid", return_value=entry), mock.patch.dict(os.environ, {"HOME": str(redirected)}):
            self.assertEqual(Path.home().resolve(), redirected, "HOME is redirected, which is the point of the test")
            for host in (real_home / ".claude" / "skills", real_home / ".agents" / "skills", real_home / ".cursor" / "skills"):
                with self.subTest(host=str(host)):
                    self.assertEqual(tuple(ex.host_location(host)), ("user", None))
                    with self.assertRaisesRegex(ex.ExportError, "different destination"):
                        self.export(host, approval_ref=ref, project=self.PROJECT)
                    self.assertFalse(host.exists())
            # The redirected folder is a user-wide one as well, as it was before.
            self.assertEqual(tuple(ex.host_location(redirected / ".claude" / "skills")), ("user", None))
            # A real project folder is still a project folder.
            self.assertEqual(tuple(ex.host_location(self.base / "work" / "office" / ".claude" / "skills")), ("project", "office"))

    @unittest.skipIf(pwd is None, "no password database on this platform")
    def test_an_unreadable_password_database_falls_back_to_the_home_variable(self):
        home = self.base / "home"
        with mock.patch("pwd.getpwuid", side_effect=KeyError("no entry")), mock.patch.object(Path, "home", return_value=home):
            self.assertEqual(tuple(ex.host_location(home / ".claude" / "skills")), ("user", None))
            self.assertEqual(tuple(ex.host_location(home / "work" / "office" / ".claude" / "skills")), ("project", "office"))
        with mock.patch("pwd.getpwuid", return_value=mock.Mock(pw_dir="")), mock.patch.object(Path, "home", return_value=home):
            self.assertEqual(tuple(ex.host_location(home / ".claude" / "skills")), ("user", None))

    def test_staging_marker_has_no_install_fields(self):
        self.export(self.out)
        marker = self.marker()
        for key in ("approval_remote", "approval_main_commit", "install_scope", "install_root", "output_dir", "project"):
            self.assertIsNone(marker[key], key)

    # -- the header is all that counts ----------------------------------------------------------------------
    LINE = "- **Install approval:** project=Test Office; root=project; skills=alpha"

    def test_only_the_header_counts_for_the_install_line(self):
        hidden = {
            "code fence": f"```\n{self.LINE}\n```",
            "tilde fence": f"~~~\n{self.LINE}\n~~~",
            "html comment": f"<!--\n{self.LINE}\n-->",
            "one-line comment": f"<!-- {self.LINE} -->",
            "unterminated comment": f"<!--\n{self.LINE}",
            "below a heading": f"## Decision\n\n{self.LINE}",
            "indented block": f"    {self.LINE}",
            "quoted": f"> {self.LINE}",
        }
        for label, block in hidden.items():
            with self.subTest(label=label):
                text = f"# 0006\n\n- **Status:** accepted\n- **Decided by:** owner\n\n{block}\n\n## Context\n\nx\n"
                self.assertEqual(ex.approved_installs(text), [])

    def test_a_real_line_after_an_example_still_counts(self):
        text = f"# 0006\n\nExample:\n\n```\n{self.LINE}\n```\n\n- **Status:** accepted\n{self.LINE}\n\n## Context\n"
        self.assertEqual(len(ex.approved_installs(text)), 1)
        # A shorter run of backticks inside a longer fence does not close it.
        nested = ("# 0006\n\n````\n```\n- **Install approval:** project=A; root=b; skills=c\n````\n"
                  "- **Install approval:** project=D; root=e; skills=f\n")
        self.assertEqual([a.project for a in ex.approved_installs(nested)], ["D"])

    def check_probe(self, text: str, expected: str) -> None:
        write(self.repo / "decisions" / "0006-probe.md", text)
        self.commit_all("probe")
        with self.assertRaisesRegex(ex.ExportError, expected):
            self.install(approval_ref="decisions/0006-probe.md")
        self.assertFalse(self.host.exists())

    def test_status_and_owner_and_approval_must_all_be_in_the_header(self):
        head = "# 0006 — probe\n\n"
        self.check_probe(f"{head}```\n- **Status:** accepted\n```\n- **Status:** proposed\n- **Decided by:** owner\n{self.LINE}\n",
                         "not an accepted decision")
        self.check_probe(f"{head}- **Status:** proposed\n- **Status:** accepted\n- **Decided by:** owner\n{self.LINE}\n",
                         "not an accepted decision")
        self.check_probe(f"{head}- **Status:** accepted\n<!-- - **Decided by:** owner -->\n{self.LINE}\n",
                         "does not say the owner decided it")
        self.check_probe(f"{head}- **Status:** accepted\n- **Decided by:** owner\n- **Decided by:** owner\n{self.LINE}\n",
                         "does not say the owner decided it")
        self.check_probe(f"{head}- **Status:** accepted\n- **Decided by:** owner\n\n## Decision\n\n{self.LINE}\n",
                         "no install approval line in its header")
        self.check_probe(f"{head}- **Status:** accepted\n- **Decided by:** owner\n\n```\n{self.LINE}\n```\n",
                         "no install approval line in its header")

    def test_old_format_line_without_a_destination_is_refused(self):
        self.check_probe("# 0006\n\n- **Status:** accepted\n- **Decided by:** owner\n"
                         "- **Install approval:** project=Test Office; skills=alpha\n", "no install approval line in its header")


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
