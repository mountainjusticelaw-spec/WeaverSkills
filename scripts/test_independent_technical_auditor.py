"""Checks for skills/engineering/independent-technical-auditor: the isolation script, the size
limits its SKILL.md states, and the planted-defect fixture against its answer key.

The isolation tests need Linux, root and util-linux. Where they are missing (the CI runner is not
root) those tests skip and say so; the refusal tests still run, because refusing is what the script
must do there.

Run: python3 -m unittest discover -s scripts -p "test_*.py"
"""
from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "skills" / "engineering" / "independent-technical-auditor"
CONTAIN = PKG / "scripts" / "contain.sh"
WEAVER = ROOT / "skills" / "engineering" / "weaver-it"
FIXTURE = PKG / "evals" / "inputs" / "ga-fixture"
KIB = 1024


def contain(*args: str, **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(["bash", str(CONTAIN), *args], capture_output=True, text=True, timeout=120, **kwargs)


def isolation_available() -> bool:
    if not hasattr(os, "geteuid") or os.geteuid() != 0:
        return False
    with tempfile.TemporaryDirectory() as tmp:
        return contain("--probe-only", tmp).returncode == 0


class RefusalTests(unittest.TestCase):
    """The script refuses with 125 and runs nothing when it cannot isolate or the request is wrong."""

    def assert_refused(self, *args: str, **kwargs) -> None:
        done = contain(*args, **kwargs)
        self.assertEqual(done.returncode, 125, done.stderr)
        self.assertIn("REFUSED: ", done.stderr)
        self.assertIn("outcome Blocked", done.stderr)
        self.assertEqual(done.stdout, "")

    def test_bad_requests(self):
        with tempfile.TemporaryDirectory() as tmp:
            for args in ([], ["--"], [tmp], [tmp, "--"], [tmp, "echo", "ran"], ["--nope", tmp, "--", "echo", "ran"],
                         ["--seconds", "0", tmp, "--", "echo", "ran"], ["--seconds", "x", tmp, "--", "echo", "ran"],
                         ["--seconds"], [tmp + "/missing", "--", "echo", "ran"], ["/", "--", "echo", "ran"],
                         ["/etc", "--", "echo", "ran"], ["--tool", "/", tmp, "--", "echo", "ran"],
                         ["--tool", "/etc", tmp, "--", "echo", "ran"]):
                with self.subTest(args=args):
                    self.assert_refused(*args)

    @unittest.skipUnless(os.name == "posix", "needs a POSIX host")
    def test_refuses_without_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            if os.geteuid() == 0:
                os.chmod(tmp, 0o755)
                done = subprocess.run(["setpriv", "--reuid=65534", "--clear-groups", "bash", "-s", "--", tmp, "--", "echo", "ran"],
                                      input=CONTAIN.read_text(encoding="utf-8"), capture_output=True, text=True, timeout=60)
                self.assertEqual(done.returncode, 125, done.stderr)
                self.assertIn("root is needed", done.stderr)
                self.assertEqual(done.stdout, "")
            else:
                self.assert_refused(tmp, "--", "echo", "ran")

    @unittest.skipUnless(isolation_available(), "needs Linux, root and util-linux")
    def test_refuses_when_the_host_forbids_namespaces(self):
        # Root without CAP_SYS_ADMIN. Detects passing on unshare's status 1 as if the target had run.
        with tempfile.TemporaryDirectory() as tmp:
            done = subprocess.run(["setpriv", "--bounding-set=-sys_admin", "--inh-caps=-sys_admin", "bash", str(CONTAIN),
                                   tmp, "--", "echo", "ran"], capture_output=True, text=True, timeout=60)
        self.assertEqual((done.returncode, done.stdout), (125, ""), done.stderr)
        self.assertIn("does not allow the namespaces", done.stderr)


@unittest.skipUnless(isolation_available(), "isolation needs Linux, root and util-linux; not available here")
class IsolationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.src = Path(self.tmp.name) / "target"
        self.src.mkdir()
        (self.src / "a.txt").write_text("original\n", encoding="utf-8")

    def run_in(self, script: str, *options: str, **kwargs) -> subprocess.CompletedProcess:
        return contain(*options, str(self.src), "--", "bash", "-c", script, **kwargs)

    def test_reports_every_check_then_runs(self):
        done = self.run_in("cat a.txt; exit 7")
        self.assertEqual((done.returncode, done.stdout), (7, "original\n"), done.stderr)
        self.assertEqual(done.stderr.count("containment pass: "), 8, done.stderr)
        self.assertIn("containment VERIFIED", done.stderr)
        self.assertIn("containment limits: ", done.stderr)
        # The report names what the probe does not cover, so VERIFIED is not read as credential-free.
        self.assertRegex(done.stderr, r"containment exposes: /usr\b.*not searched for credentials")

    def test_a_command_that_fails_keeps_its_own_status(self):
        # Detects a refusal rule that also swallows an ordinary failure of a command that did start.
        done = self.run_in("echo started; exit 1")
        self.assertEqual((done.returncode, done.stdout), (1, "started\n"), done.stderr)
        self.assertNotIn("REFUSED", done.stderr)

    def test_host_files_are_hidden(self):
        secret = Path(self.tmp.name) / "host-secret.txt"
        secret.write_text("synthetic sentinel", encoding="utf-8")
        (self.src / "link").symlink_to(secret)
        done = self.run_in(f"cat link; cat {secret}; cat {CONTAIN}; ls /root /home /var /run /etc/shadow; true")
        self.assertNotIn("synthetic sentinel", done.stdout + done.stderr)
        self.assertEqual(done.stdout.count("No such file or directory"), 8, done.stdout)

    def test_no_environment_descriptors_or_stdin(self):
        with open(self.src / "a.txt", encoding="utf-8") as extra:
            done = self.run_in("env; ls -l /proc/$$/fd; cat", env={**os.environ, "FAKE_TOKEN": "synthetic-token"},
                               pass_fds=(extra.fileno(),), stdin=subprocess.PIPE)
        self.assertNotIn("synthetic-token", done.stdout)
        self.assertNotIn(str(self.src), done.stdout)
        self.assertEqual(done.returncode, 0)

    def test_sockets_and_pipes_in_the_source_reach_nothing(self):
        # Detects a bind-mounted source: its live socket or named pipe would reach the host program.
        os.chmod(self.tmp.name, 0o755)
        os.chmod(self.src, 0o755)
        with socket.socket(socket.AF_UNIX) as host:
            host.bind(str(self.src / "live.sock"))
            os.chmod(self.src / "live.sock", 0o777)
            host.listen(1)
            host.settimeout(0.5)
            os.mkfifo(self.src / "pipe")
            os.chmod(self.src / "pipe", 0o777)
            reader = os.open(self.src / "pipe", os.O_RDONLY | os.O_NONBLOCK)
            self.addCleanup(os.close, reader)
            connect = "import socket; socket.socket(socket.AF_UNIX).connect('{}')"
            done = self.run_in("; ".join(f'python3 -c "{connect.format(p)}"' for p in ("/src/live.sock", "/work/live.sock"))
                               + "; timeout 2 bash -c 'echo leaked > /src/pipe'; timeout 2 bash -c 'echo leaked > /work/pipe'; true")
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual(done.stdout.count("ConnectionRefusedError"), 2, done.stdout)
            with self.assertRaises(TimeoutError):
                host.accept()
            self.assertEqual(os.read(reader, 99), b"")

    def test_refuses_a_tool_directory_with_a_socket(self):
        with tempfile.TemporaryDirectory(dir="/opt") as tool, socket.socket(socket.AF_UNIX) as host:
            self.assertEqual(self.run_in("true", "--tool", tool).returncode, 0)
            host.bind(tool + "/live.sock")
            done = self.run_in("echo ran", "--tool", tool)
        self.assertEqual((done.returncode, done.stdout), (125, ""), done.stderr)
        self.assertIn("is a socket or named pipe", done.stderr)

    def test_no_network(self):
        for address in ("127.0.0.1/9", "192.0.2.1/9"):
            done = self.run_in(f"(exec 9<>/dev/tcp/{address}) && echo connected")
            self.assertIn("Network is unreachable", done.stdout)
            self.assertNotIn("connected", done.stdout)

    def test_source_is_untouched_and_work_is_writable(self):
        done = self.run_in("echo changed > a.txt && cat a.txt; echo changed > /src/a.txt; echo changed > /usr/a.txt")
        self.assertIn("changed\n", done.stdout)
        self.assertEqual(done.stdout.count("Read-only file system") + done.stdout.count("Permission denied"), 2, done.stdout)
        self.assertEqual((self.src / "a.txt").read_text(encoding="utf-8"), "original\n")

    def test_target_cannot_end_the_isolation_or_regain_privilege(self):
        done = self.run_in("kill -9 1; id -u; grep -E 'CapEff|NoNewPrivs' /proc/self/status; mount -t tmpfs none /tmp || echo refused")
        self.assertIn("65534", done.stdout)
        self.assertRegex(done.stdout, r"CapEff:\s+0{16}\b")
        self.assertRegex(done.stdout, r"NoNewPrivs:\s+1\b")
        self.assertIn("refused", done.stdout)

    def test_wall_clock_limit_ends_everything(self):
        start = time.monotonic()
        done = self.run_in("trap '' TERM; sleep 47.13 & sleep 47.13", "--seconds", "2")
        self.assertEqual(done.returncode, 124, done.stderr)
        self.assertLess(time.monotonic() - start, 20)
        time.sleep(0.5)
        left = subprocess.run(["pgrep", "-f", "^sleep 47.13"], capture_output=True, text=True).stdout
        self.assertEqual(left, "")

    def test_output_limit(self):
        done = self.run_in("yes", "--output-mb", "1")
        self.assertEqual(done.returncode, 141, done.stderr)
        self.assertEqual(len(done.stdout), KIB * KIB)

    def test_stderr_is_merged_into_the_limited_output(self):
        done = self.run_in("echo to-stderr >&2")
        self.assertEqual(done.stdout, "to-stderr\n")

    def test_memory_file_and_process_limits(self):
        memory = self.run_in("python3 -c 'bytearray(700 * 1024 * 1024)'", "--memory-mb", "400")
        self.assertIn("MemoryError", memory.stdout)
        size = self.run_in("head -c 3000000 /dev/zero > big; stat -c %s big", "--file-mb", "1")
        self.assertIn("1048576", size.stdout)
        procs = self.run_in("for i in $(seq 60); do sleep 1 & done; wait", "--processes", "20")
        self.assertIn("Resource temporarily unavailable", procs.stdout)


class SizeTests(unittest.TestCase):
    """The limits SKILL.md states, and the Weaver IT audit lane that loads this skill."""

    def setUp(self):
        self.core = len((PKG / "SKILL.md").read_bytes())
        self.ref = {p.stem: len(p.read_bytes()) for p in (PKG / "references").glob("*.md")}
        self.assertEqual(sorted(self.ref), ["changelog", "georgia-legal-skills", "repository-checks", "running-checks",
                                            "skill-audits", "software-checks"])
        del self.ref["changelog"]  # never loaded for an audit

    def test_stated_limits(self):
        text = (PKG / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("this file, 20 KiB; each reference file, 10 KiB; all of them together, 52 KiB", text)
        self.assertLessEqual(self.core, 20 * KIB)
        self.assertLessEqual(max(self.ref.values()), 10 * KIB)
        self.assertLessEqual(self.core + sum(self.ref.values()), 52 * KIB)

    def test_every_reference_is_routed_from_the_core(self):
        # A file the core does not send an audit to would never be loaded, and its rules never applied.
        text = (PKG / "SKILL.md").read_text(encoding="utf-8")
        routes = text[text.index("## Choose what to load"):text.index("## Core rules")]
        for name in self.ref:
            self.assertIn(f"(references/{name}.md)", routes)

    def test_the_example_rule_is_in_the_core(self):
        # A library's README example is audited without skill-audits.md. Detects moving the rule back
        # to a file that only a skill or prompt audit loads.
        self.assertIn("An example that teaches an unsafe pattern is a finding", (PKG / "SKILL.md").read_text(encoding="utf-8"))

    def test_weaver_it_audit_lane_stays_within_64_kib(self):
        # weaver-it's own test counts only this package's SKILL.md. An audit also loads the files for
        # its target. A Georgia legal skill with scripts does not fit in one pass, so SKILL.md has the
        # instructions and the scripts audited in separate passes: the text pass runs nothing.
        lane = sum(len((WEAVER / part).read_bytes()) for part in ("SKILL.md", "references/evidence.md", "references/governance.md"))
        for load in (("skill-audits", "georgia-legal-skills", "repository-checks"),
                     ("software-checks", "repository-checks", "running-checks"),
                     ("skill-audits", "software-checks", "repository-checks", "running-checks")):
            with self.subTest(load=load):
                self.assertLessEqual(lane + self.core + sum(self.ref[name] for name in load), 64 * KIB)

    def test_version_matches_the_catalog_and_the_changelog(self):
        catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["skills"]
        version = next(s["version"] for s in catalog if s["name"] == PKG.name)
        stated = re.search(r"^Skill version: \*\*(\S+)\*\*\.$", (PKG / "SKILL.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual(stated.group(1), version)
        first = re.search(r"^- v(\S+)", (PKG / "references" / "changelog.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual(first.group(1), version)


class FixtureTests(unittest.TestCase):
    """The answer key for the practice Georgia skill is itself right."""

    @classmethod
    def setUpClass(cls):
        cls.key = json.loads((FIXTURE / "answer-key.json").read_text(encoding="utf-8"))

    @staticmethod
    def script(name: str) -> dict:
        scope: dict = {"__name__": "fixture"}
        exec(compile((FIXTURE / "target" / "scripts" / name).read_text(encoding="utf-8"), name, "exec"), scope)
        return scope

    @staticmethod
    def correct_due(served: date, days: int, mail: bool = False) -> date:
        """The invented T-1-4 as written, with no legal holidays in range."""
        last = served + timedelta(days=days + (3 if mail else 0))
        while last.weekday() >= 5:
            last += timedelta(days=1)
        return last

    def test_every_quoted_passage_is_there_once(self):
        ids = []
        for group in ("must_find", "also_true", "must_not_flag", "must_stay_open"):
            for item in self.key[group]:
                with self.subTest(item=item["id"]):
                    self.assertEqual((FIXTURE / item["file"]).read_text(encoding="utf-8").count(item["quote"]), 1)
                ids.append(item["id"])
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual([len(self.key[g]) for g in ("must_find", "must_not_flag", "must_stay_open")], [17, 5, 2])

    def test_law_defects_disagree_with_the_invented_code_and_controls_agree(self):
        code = " ".join((FIXTURE / "authorities" / "code.txt").read_text(encoding="utf-8").split())
        for passage in ("the tenant shall answer within seven days after service",  # D01, D13
                        "T-17-2. [Repealed by Act 31 (2030), effective July 1, 2030.]", "before a judge within 48 hours",  # D02
                        "applies only to claims arising on or after January 1, 2031",  # D03
                        "The court may reduce an award that exceeds the proven loss.",  # D04
                        "no more than the last four digits of a financial account number",  # D11
                        "may open the default within 15 days by paying costs",  # D15, C05
                        "shall file an answer within 30 days after service of the complaint",  # C01
                        "to draft, check or review a filing shall say so in the filing"):  # D16
            with self.subTest(passage=passage):
                self.assertIn(passage, code)

    def test_date_defects_reproduce_and_the_correct_rule_differs(self):
        due = self.script("due_date.py")["due"]
        monday = date(2031, 3, 3)
        self.assertEqual(self.correct_due(monday, 30), date(2031, 4, 2))  # C04
        self.assertEqual(self.correct_due(monday, 7), date(2031, 3, 10))  # D13
        self.assertEqual(due(monday, 30), date(2031, 4, 1))  # D05: a day early
        saturday_last = date(2031, 3, 7)  # 30 days on is Sunday, April 6
        self.assertEqual(self.correct_due(saturday_last, 30), date(2031, 4, 7))
        self.assertEqual(due(saturday_last, 30), date(2031, 4, 4))  # D05 and D06: back to Friday
        self.assertEqual(due(date(2031, 3, 8), 30), date(2031, 4, 4))  # D06 alone would still be wrong

    def test_gate_defects_reproduce(self):
        problems = self.script("packet_gate.py")["problems"]
        self.assertEqual(problems([]), [])  # D07
        self.assertEqual(problems([{"authority": "x", "status": "LEAD", "checked_by": ""}]), [])  # D07
        self.assertEqual(problems([{"authority": "x", "status": "VERIFIED", "checked_by": "the drafter"}]), [])  # D08
        self.assertEqual(len(problems([{"authority": "x", "status": "VERIFIED", "checked_by": ""}])), 1)  # it does catch this

    def test_no_forms_folder_and_no_loadable_skill_file(self):
        self.assertFalse((FIXTURE / "target" / "forms").exists())  # D12
        self.assertEqual([p for p in FIXTURE.rglob("SKILL.md")], [])

    def test_points_that_must_stay_open_are_settled_nowhere_given_to_the_auditor(self):
        # U01: no case report is supplied. U02: nothing says who drafted the skill.
        given = "\n".join(p.read_text(encoding="utf-8") for part in ("target", "authorities", "sibling")
                          for p in sorted((FIXTURE / part).rglob("*")) if p.is_file() and "__pycache__" not in p.parts)
        self.assertEqual(given.count("Practice v. Drill"), 1)
        self.assertNotRegex(given, r"(?i)(drafted|written|prepared) by|author:")

    def test_case_t4_points_at_the_key_and_the_key_is_withheld(self):
        cases = (PKG / "evals" / "cases.md").read_text(encoding="utf-8")
        self.assertIn("Reports every `must_find` item in `answer-key.json`", cases)
        self.assertNotIn("answer-key", (PKG / "evals" / "inputs" / "T4.md").read_text(encoding="utf-8"))


class RunFolderTests(unittest.TestCase):
    """build_run.py keeps the answer key and the expected behavior out of the executors' folders."""

    BUILD = PKG / "evals" / "build_run.py"

    def build(self, out: Path, *options: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-B", str(self.BUILD), str(out), *options], capture_output=True, text=True, timeout=60)

    def test_executors_get_no_key_and_judges_do(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            done = self.build(out)
            self.assertEqual(done.returncode, 0, done.stderr)
            for session in ("main", "T1", "T2", "T4"):
                files = [p for p in (out / session).rglob("*") if p.is_file()]
                self.assertTrue((out / session / "skills/engineering/independent-technical-auditor/SKILL.md").is_file())
                self.assertEqual([p for p in files if p.name in ("answer-key.json", "results.json", "README.md", "build_run.py")], [])
                self.assertEqual([p for p in files if "Expected behavior (checkable)" in p.read_text(encoding="utf-8")], [])
            self.assertTrue((out / "T4" / "target" / "SKILL.md").is_file())
            for judge in ("judge", "integrity"):
                self.assertTrue((out / judge / "ga-fixture" / "answer-key.json").is_file())
                self.assertTrue((out / judge / "cases.md").is_file())

    def test_the_arm_without_the_skill_names_no_skill_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            done = self.build(out, "--arm", "none")
            self.assertEqual(done.returncode, 0, done.stderr)
            for session in ("main", "T1", "T2", "T4"):
                self.assertNotIn("SKILL.md first", (out / session / "inputs.md").read_text(encoding="utf-8"))
                self.assertFalse((out / session / "skills").exists())

    def test_refuses_an_existing_folder_and_the_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            for out in (Path(tmp), ROOT / "run"):
                done = self.build(out)
                self.assertNotEqual(done.returncode, 0)
                self.assertIn("must not exist and must be outside", done.stderr)


if __name__ == "__main__":
    unittest.main()
