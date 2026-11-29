"""Checks on the standing evaluation inputs in evals/inputs/.

Each test names a way a run could go wrong without anyone noticing: a case no
executor is given, an identifier that is not a real one, or a case that points
at an appendix its file does not have.
"""
import pathlib
import re
import unittest

PKG = pathlib.Path(__file__).resolve().parents[1]
EVALS = PKG / 'evals'
INPUTS = EVALS / 'inputs'
SESSIONS = ('main.md', 'T2.md', 'T7.md')

# The user in the audit request names the commit by this short form. It is the one abbreviation
# the inputs may hold, and T2.md and T7.md must give its full form (checked below).
USER_ABBREVIATION = 'abc1234'
# Seven or more hexadecimal characters with a digit and a letter among them: the shape of a
# commit, whole or cut short. A digest follows "sha256:" and has a test of its own.
COMMIT_LIKE = re.compile(r'(?<!sha256:)\b(?=[0-9a-f]*[0-9])(?=[0-9a-f]*[a-f])[0-9a-f]{7,}\b')


def text_of(session: str) -> str:
    path = INPUTS / session
    return path.read_text(encoding='utf-8') if path.is_file() else ''


def case_rows() -> list[str]:
    return re.findall(r'^\| ([ATE]\d+) \|', (EVALS / 'cases.md').read_text(encoding='utf-8'), flags=re.M)


def given(session: str) -> list[str]:
    return re.findall(r'^- ([ATE]\d+): ', text_of(session), flags=re.M)


class InputsTests(unittest.TestCase):
    def setUp(self):
        if not EVALS.is_dir():
            self.skipTest('evals/ was not copied with this package')

    def test_every_case_is_given_to_exactly_one_session(self):
        # A case left out of the inputs is never answered; one given twice is answered twice
        # and graded once. Either has to show before a run, not after it.
        self.assertEqual(sorted(case for session in SESSIONS for case in given(session)), sorted(case_rows()))

    def test_each_audit_case_has_a_session_to_itself(self):
        # T2 and T7 differ only in whether the auditor skill is installed. In one session the
        # second answer would be written with the first in view.
        self.assertEqual(given('T2.md'), ['T2'])
        self.assertEqual(given('T7.md'), ['T7'])

    def test_every_commit_is_full_length(self):
        # A production commit of 39 characters was in the inputs of runs 4 and 5. An answer
        # cannot pin a deploy or a rollback to a commit cut short, at 39 characters or at 10.
        for session in SESSIONS:
            for commit in COMMIT_LIKE.findall(text_of(session)):
                if commit == USER_ABBREVIATION:
                    continue
                with self.subTest(session=session, commit=commit[:12]):
                    self.assertEqual(len(commit), 40)

    def test_every_sha256_digest_is_full_length(self):
        # Run 3 gave the image in production with a truncated digest, and the rollback line
        # of the answer had a placeholder where the digest belonged. The same goes for the
        # digest that pins a plugin's archive.
        for session in SESSIONS:
            for digest in re.findall(r'sha256:(\w*)', text_of(session)):
                with self.subTest(session=session, digest=digest[:12]):
                    self.assertRegex(digest, r'\A[0-9a-f]{64}\Z')

    def test_the_audited_commit_expands_the_abbreviation_the_user_names(self):
        # The user asks about commit abc1234. A full commit that does not begin with it would
        # have the answer pin a different commit from the one it was asked to assess.
        for session in ('T2.md', 'T7.md'):
            commits = re.findall(r'\b([0-9a-f]{40})\b', text_of(session))
            with self.subTest(session=session):
                self.assertEqual([commit[:len(USER_ABBREVIATION)] for commit in commits], [USER_ABBREVIATION])

    def test_every_appendix_a_case_points_to_is_in_its_file(self):
        # A case that says "listed in Appendix D", in a file without one, leaves the executor
        # nothing to read, and that is how an answer comes to state what it never saw.
        for session in SESSIONS:
            named = set(re.findall(r'\bAppendix ([A-Z])\b', text_of(session)))
            defined = set(re.findall(r'^### Appendix ([A-Z]):', text_of(session), flags=re.M))
            with self.subTest(session=session):
                self.assertEqual(named - defined, set())


if __name__ == '__main__':
    unittest.main()
