"""Regression checks for the second pilot's runner scripts, using a stand-in for Claude.

The stand-in is a small shell script that records how it was called and exits with a chosen
status. It is passed to the runner by absolute path (CLAUDE_BIN) and also placed first on PATH,
so these tests can never start the real Claude command or make model calls. All generated work
goes to temporary folders outside the repository.
"""
import os
import shutil
import stat
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / "knowledge" / "pilots" / "2026-11-01-e6-and-harder-pilot"
RUN_ONE = PILOT / "harness" / "run_one.sh"
RUN_ALL = PILOT / "harness" / "run_all.sh"

STUB = """#!/bin/bash
# Stand-in for claude: records the call, then exits as told. Never contacts any service.
log="$STUB_DIR/calls.log"
echo "call cwd=$(basename "$PWD")" >> "$log"
printf '%s\\0' "$@" > "$STUB_DIR/args.$(basename "$PWD")"
echo '{"type":"result","subtype":"success","result":"stub"}'
echo "stub stderr line" >&2
case "$(basename "$PWD")" in *fail*) exit 17;; esac
[ -n "${STUB_SLEEP:-}" ] && exec sleep "$STUB_SLEEP"
exit "${STUB_EXIT:-0}"
"""


def make_exec(path, text):
    path.write_text(text)
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


@unittest.skipUnless(shutil.which("bash") and shutil.which("git") and shutil.which("timeout"),
                     "needs bash, git and timeout")
class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pilot-harness-test-"))
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.bin = self.tmp / "bin"; self.bin.mkdir()
        self.stub_dir = self.tmp / "stub"; self.stub_dir.mkdir()
        self.work = self.tmp / "work"
        make_exec(self.bin / "claude", STUB)
        for name in ("eng", "idea03", "idea02"):  # minimal skill sets; contents do not matter here
            d = self.work / "skillsets" / name / "example-skill"; d.mkdir(parents=True)
            (d / "SKILL.md").write_text("---\nname: example-skill\ndescription: test\n---\n")
        self.env = dict(os.environ, WORK=str(self.work), STUB_DIR=str(self.stub_dir),
                        CLAUDE_BIN=str(self.bin / "claude"), PATH=f"{self.bin}{os.pathsep}{os.environ['PATH']}")

    def run_one(self, *args, timeout=30, **env):
        e = dict(self.env, **env)
        return subprocess.run(["bash", str(RUN_ONE), *args], env=e, capture_output=True, text=True, timeout=timeout)

    def calls(self):
        log = self.stub_dir / "calls.log"
        return log.read_text().splitlines() if log.exists() else []

    def status(self, rid):
        return (self.work / "runs" / f"{rid}.status").read_text().strip()

    # ---- invalid inputs: nonzero, stand-in never invoked ----------------------------------
    def assert_rejected(self, result, rid=None):
        self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
        self.assertEqual(self.calls(), [], "the stand-in must not be invoked")
        self.assertIn("exit=2", result.stdout)
        if rid:
            self.assertEqual(self.status(rid), "2")

    def test_wrong_argument_count(self):
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict"))
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt", "/x ", "extra"))

    def test_invalid_values(self):
        self.assert_rejected(self.run_one("r1", "debug", "eng", "loose", "prompts/debug.txt"), "r1")
        self.assert_rejected(self.run_one("r1", "debug", "everything", "strict", "prompts/debug.txt"), "r1")
        self.assert_rejected(self.run_one("../escape", "debug", "eng", "strict", "prompts/debug.txt"))
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt", "systematic-debugging"), "r1")
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt", RUN_TIMEOUT="0"), "r1")

    def test_missing_fixture_and_prompt(self):
        self.assert_rejected(self.run_one("r1", "no-such-fixture", "none", "strict", "prompts/debug.txt"), "r1")
        self.assert_rejected(self.run_one("r1", "none", "none", "strict", "prompts/no-such.txt"), "r1")
        self.assert_rejected(self.run_one("r1", "none", "none", "strict", "/etc/hostname"), "r1")
        self.assert_rejected(self.run_one("r1", "none", "none", "strict", "../README.md"), "r1")

    def test_missing_skill_set(self):
        shutil.rmtree(self.work / "skillsets" / "eng")
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt"), "r1")

    def test_missing_claude_command(self):
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt",
                                          CLAUDE_BIN=str(self.tmp / "no-claude-here")), "r1")

    # ---- setup failures: nonzero, stand-in never invoked ----------------------------------
    def test_runs_folder_unusable(self):
        self.work.mkdir(parents=True, exist_ok=True)
        (self.work / "runs").write_text("a file where the runs folder should be")
        self.assert_rejected(self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt"))

    def test_git_setup_failure(self):
        make_exec(self.bin / "git", "#!/bin/bash\nexit 1\n")  # a failing git, first on PATH
        r = self.run_one("r1", "debug", "eng", "strict", "prompts/debug.txt")
        self.assert_rejected(r, "r1")
        self.assertIn("git setup", r.stderr)

    # ---- valid inputs: intended prompt and flags reach the stand-in ------------------------
    def test_valid_run_strict_with_prefix(self):
        r = self.run_one("r-ok", "debug", "eng", "strict", "prompts/debug.txt", "/systematic-debugging ")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.status("r-ok"), "0")
        self.assertEqual(self.calls(), ["call cwd=r-ok"])
        args = (self.stub_dir / "args.r-ok").read_text().split("\0")[:-1]
        prompt = "/systematic-debugging " + (PILOT / "prompts" / "debug.txt").read_text()
        self.assertEqual(args[:2], ["-p", prompt])
        for flag in ("--output-format", "stream-json", "--verbose", "--max-turns", "40", "--strict-mcp-config", "--allowedTools"):
            self.assertIn(flag, args)
        run_dir = self.work / "runs" / "r-ok"
        self.assertTrue((run_dir / "billing.py").is_file(), "fixture copied")
        self.assertTrue((run_dir / ".claude" / "skills" / "example-skill" / "SKILL.md").is_file(), "skill set installed")
        self.assertIn('"result":"stub"', (self.work / "runs" / "r-ok.jsonl").read_text())
        self.assertIn("stub stderr line", (self.work / "runs" / "r-ok.err").read_text())

    def test_valid_run_default_mcp_no_fixture(self):
        r = self.run_one("e6-ok", "none", "idea03", "default", "prompts/e6.txt")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        args = (self.stub_dir / "args.e6-ok").read_text().split("\0")[:-1]
        self.assertEqual(args[1], (PILOT / "prompts" / "e6.txt").read_text())
        self.assertNotIn("--strict-mcp-config", args)

    # ---- exit status propagation -----------------------------------------------------------
    def test_exit_17_is_propagated(self):
        r = self.run_one("r-bad", "debug", "none", "strict", "prompts/debug.txt", STUB_EXIT="17")
        self.assertEqual(r.returncode, 17, r.stdout + r.stderr)
        self.assertIn("r-bad exit=17", r.stdout)
        self.assertEqual(self.status("r-bad"), "17")
        self.assertTrue((self.work / "runs" / "r-bad.err").read_text())

    def test_timeout_is_failure(self):
        start = time.monotonic()
        r = self.run_one("r-slow", "none", "none", "strict", "prompts/debug.txt", RUN_TIMEOUT="1", STUB_SLEEP="30")
        self.assertLess(time.monotonic() - start, 20, "timeout must stop the run promptly")
        self.assertEqual(r.returncode, 124, r.stdout + r.stderr)
        self.assertIn("timed out", r.stdout)
        self.assertEqual(self.status("r-slow"), "124")

    # ---- batch runner ----------------------------------------------------------------------
    def run_all(self, lines):
        jobs = self.tmp / "jobs.txt"; jobs.write_text("\n".join(lines) + "\n")
        return subprocess.run(["bash", str(RUN_ALL)], env=dict(self.env, JOBS=str(jobs)),
                              capture_output=True, text=True, timeout=60)

    def test_batch_all_succeed(self):
        r = self.run_all(["# comment", "", "ok-1 debug eng strict prompts/debug.txt",
                          "ok-2 debug eng strict prompts/debug.txt /systematic-debugging_"])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("all 2 jobs succeeded", r.stdout)
        args = (self.stub_dir / "args.ok-2").read_text().split("\0")[:-1]
        self.assertTrue(args[1].startswith("/systematic-debugging Running"))

    def test_batch_with_failed_and_invalid_jobs(self):
        r = self.run_all(["ok-1 debug eng strict prompts/debug.txt",
                          "fail-1 debug eng strict prompts/debug.txt",
                          "bad-1 no-such-fixture eng strict prompts/debug.txt"])
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("FAILED: fail-1 (status 17)", r.stderr)
        self.assertIn("FAILED: bad-1 (status 2)", r.stderr)
        self.assertIn("2 of 3 jobs failed", r.stderr)
        self.assertEqual(self.status("ok-1"), "0")

    def test_batch_continues_after_exit_255(self):
        # A stand-in exiting 255 for every job: xargs must still launch all jobs, and the batch must fail.
        jobs = [f"j{i} debug none strict prompts/debug.txt" for i in range(6)]
        jobfile = self.tmp / "jobs255.txt"; jobfile.write_text("\n".join(jobs) + "\n")
        r = subprocess.run(["bash", str(RUN_ALL)], env=dict(self.env, JOBS=str(jobfile), STUB_EXIT="255"),
                           capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        for i in range(6):
            self.assertEqual(self.status(f"j{i}"), "255")

    def test_batch_missing_job_file(self):
        r = subprocess.run(["bash", str(RUN_ALL)], env=dict(self.env, JOBS=str(self.tmp / "none.txt")),
                           capture_output=True, text=True, timeout=30)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(self.calls(), [])


if __name__ == "__main__":
    unittest.main()
