"""Regression tests for find-polluter.sh (standard library only).

Each test builds a throwaway npm-style project in a temporary directory, with a
stub `npm` on PATH: `npm test FILE` creates the checked file when FILE contains
the word POLLUTE. Nothing outside the temporary directory is touched and no real
npm or test runner is called.

Run from the package folder: python3 -B -m unittest discover -s tests -v
"""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "find-polluter.sh"
STUB_NPM = """#!/bin/sh
if [ "$1" = test ] && grep -q POLLUTE "$2"; then touch debug-output.log; fi
exit 0
"""


@unittest.skipUnless(shutil.which("bash"), "bash is required")
class FindPolluterTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        bin_dir = self.tmp / "bin"
        bin_dir.mkdir()
        npm = bin_dir / "npm"
        npm.write_text(STUB_NPM)
        npm.chmod(0o755)
        self.env = dict(os.environ, PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        self.project = self.tmp / "project"
        (self.project / "tests" / "sub dir").mkdir(parents=True)
        (self.project / "tests" / "a.test.js").write_text("clean\n")
        (self.project / "tests" / "c.test.js").write_text("clean\n")

    def run_script(self, pattern="tests/**/*.test.js"):
        return subprocess.run(
            ["bash", str(SCRIPT), "debug-output.log", pattern],
            cwd=self.project, env=self.env, capture_output=True, text=True,
        )

    def test_finds_polluter_whose_path_has_a_space(self):
        (self.project / "tests" / "sub dir" / "b.test.js").write_text("POLLUTE\n")
        result = self.run_script()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("FOUND POLLUTER", result.stdout)
        self.assertIn("./tests/sub dir/b.test.js", result.stdout)

    def test_stops_when_checked_path_exists_before_any_test(self):
        (self.project / "tests" / "sub dir" / "b.test.js").write_text("POLLUTE\n")
        (self.project / "debug-output.log").write_text("left from an earlier run\n")
        result = self.run_script()
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("already exists before any test has run", result.stdout)
        self.assertNotIn("all tests clean", result.stdout)

    def test_reports_clean_only_after_running_every_test(self):
        (self.project / "tests" / "sub dir" / "b.test.js").write_text("clean\n")
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("[3/3] Testing: ./tests/sub dir/b.test.js", result.stdout)
        self.assertIn("No polluter found", result.stdout)

    def test_stops_when_no_test_file_matches(self):
        result = self.run_script("spec/*.spec.js")
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertIn("nothing was searched", result.stdout)
        self.assertNotIn("all tests clean", result.stdout)


if __name__ == "__main__":
    unittest.main()
