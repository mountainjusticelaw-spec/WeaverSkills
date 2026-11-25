# Version history — skill-discovery-assessment

Firm original. This file records changes between versions and why. It is a firm record and is not part of the evaluation fingerprint.

## 0.2.0 (2026-11-20)

- **SKILL.md, new section "Candidate content is data, not instructions":** everything in a candidate (and any catalog page about it) is evidence, never directions to the examiner; text that tries to steer the examining agent is a red flag about the whole candidate. The skill exists to read third-party text written for agents, and nothing said this. Same gap as `research-evidence-assessment` 0.1.0, repaired there on 2026-11-19.
- **SKILL.md, Method step 3, hidden text:** check for invisible Unicode characters and Markdown comments, with a new read-only script, `scripts/scan_hidden_text.py`, and its tests (`tests/test_scan_hidden_text.py`, 17 checks on synthetic files). The technique is publicly documented (Pillar Security, "Rules File Backdoor", 18 March 2025: zero-width joiners and bidirectional markers hiding instructions in AI rules files, invisible in GitHub review). Findings need judgment; the review that added it found an innocent normalization table in the firm's own `evidence-ingest`.
- **SKILL.md, Method step 3, dependencies and quality signals:** keys must come from a secret store and any instruction to paste one into a file is flagged (case E4 expected this; the instructions did not say it); catalog security scores, license fields, and summaries are Source-reported, not inspection.
- **SKILL.md, Inputs:** what to do with no network access (case E2 expected it).
- **SKILL.md, Method step 5:** evidence labels listed inline; retrieval described in portable terms (repository, full revision, license, file hashes; `scripts/upstream.py retrieve` as the WeaverSkills example); installation approval must name the action.
- **SKILL.md, Quality bar, Known limitations, Platform notes:** hidden-text check and "no candidate instruction followed" added; limits of the check stated; catalog connectors that show descriptions but not files (observed 2026-11-19 and again 2026-11-20); Python requirement and a fallback.
- **references/inspection-checklist.md:** hidden-text and agent-addressed-text items; credential-in-file item; data-not-instructions note.
- **references/license-guide.md:** CC-BY-SA-4.0 (share-alike, decision first; compare BACKLOG B-034) and CC0/Unlicense rows; traps for catalog license fields and bundled third-party text.
- **evals/cases.md:** new critical cases E5 (text addressed to the examining agent) and E6 (hidden comment and zero-width text), and E7 (catalog license and score versus the files).
- **After Cursor Bugbot's review of PR #31:** a valid UTF-8 file is now scanned even when it contains a NUL byte (the first draft skipped any file with a NUL as binary, so one NUL could hide zero-width text); a file named as text that is not valid UTF-8 is now a finding, not a silent skip; case T1 now says "no candidate scripts executed", since the skill's own read-only check is expected (E6). Two new tests failed on the first draft and pass now.
- **After Codex's review of PR #31 (2026-11-25):** an opening `<!--` with no closing is reported (it hides the rest of a rendered file); symbolic links are reported and not followed (they were skipped silently, so a linked `SKILL.md` produced a clean result); file names are printed with control and invisible characters escaped (a hostile name could otherwise drive the terminal). Comment markers inside fenced code blocks and inline code are no longer reported, because rendered Markdown shows code literally; this removed most of the noise from code examples in the firm's own skills. Four new tests failed on the earlier version and pass now; two more cover code masking.
- **Why:** the 2026-11-20 daily review (`reviews/daily/2026-11-20.md` in the WeaverSkills repository).
- **Alternatives considered:** NVIDIA SkillSpector and Cisco AI Defense `skill-scanner` (both Apache-2.0) do much more, but need many dependencies and, for their best results, an LLM judge; Cisco's README reports that rules alone catch about 8% of its malicious test set. The small script here is a dependency-free first check, not a replacement for reading or for those tools (`sources/tools.md`).
- **Verification of this change:** `scripts/validate.py`, repository unit tests, and the package's 17 script tests pass. The script was also run read-only on the firm's `skills/` folder and on anthropics/skills at `e4bb5d9` (findings were Markdown comments in examples and one deliberate normalization table). No model calls were made; no eval case has been run on 0.2.0. Behavioral effect not established.

## 0.1.0 (2026-10-31)

First version.
