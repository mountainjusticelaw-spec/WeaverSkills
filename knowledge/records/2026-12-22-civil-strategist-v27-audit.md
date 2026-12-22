# Independent technical audit (v2.7) of the civil strategist 0.3.1, and the 0.3.3 repairs

## Request

On 2026-12-22 the owner asked for an independent technical audit (prompt v2.7) of `skills/legal/elite-georgia-civil-litigation-strategist` on `main`. Later the same day he asked for the wording fixes it found, on a branch with a pull request for his review.

- **Audit pin.** `48ca2ff588ea57eff8e0b88fccbc57cacf9412ba` (tree `7db2d422`), the 0.3.1 package.
- **Branch.** `fix/strategist-audit-wording`, from `main` at `d24f6c66`, which already holds 0.3.2 (PR #149).
- **Who did the work.** A Claude session audited and wrote this branch, and earlier Claude sessions wrote most of the package. So this is not an independent review of the repairs. The audit itself was labelled "review with prior exposure".

## How the audit was done

- **Static only.** Containment for running target code was not verified, so nothing in the package was run.
- **Package integrity.** All 18 files were exported read-only, and their SHA-256 values matched the pinned blobs. `main` had not moved when the audit finished.
- **Register checks.** Measured with an auditor-written script: 146 rows with unique IDs, status counts and `checked_on` dates as the skill states, and no dangling register IDs.
- **Eval cross-check.** The 67 case IDs in `evals/cases.md` match `definition-review.md` one to one, and 57 are critical.
- **Not run.** No model or behavior run was made. No law was verified against primary text.

## Findings and dispositions

| ID | Finding (at 0.3.1) | Severity | Disposition |
|---|---|---|---|
| F1 | The approved "send" to opposing counsel was not told apart from the forbidden "serve"; no case tested a served paper | Medium | Fixed in 0.3.3 (`SKILL.md` Boundary, A5) and case E31 |
| F2 | "Research connector" and "official or primary source" were undefined, though VERIFIED depends on them | Medium | Fixed in 0.3.3 (`SKILL.md` item 11, A3) and case E32 |
| F3 | Non-connector CONFIRMED–CHECK had no COMPLETION counting line and no crosswalk mapping | Low | Fixed in 0.3.3 (A3 rules 12 and 14) and case E32 |
| F4 | Lookup dates omitted 2026-12-22, the date of register rows S80 and C59 | Low | Fixed in 0.3.3 (`register-guide.md`, operating-rules header); `SKILL.md` already named the date in 0.3.2 |
| F5 | "One status per authority" against "one row per proposition" | Low | Already fixed in 0.3.2 (record `2026-12-22-civil-strategist-031-outside-audits.md`); no change |

The audit also commented on two documents the owner supplied:

- **"Behavioral test results" (7 of 7 passes).** These are developer-reported scenario reviews, with no packets or outputs. One reported pass, E3, applied the remove-or-cure rule to a LEAD item and omitted the hand-back, so that pass is not supported.
- **A second auditor's report of the same pin.** It reported no confirmed defects. It does not discuss F1 to F3, so it neither refutes nor confirms them.

## Limits

- **No law changed in 0.3.3.** These are wording and counting rules only.
- **No case has been run on any version.** E31 and E32 are untested definitions.
- **Not checked.** The F2 definition was not compared with how the host's tools label their output.
- **Not changed.** `ga-research-standards` (`references/crosswalk.md`) still has no line for non-connector CONFIRMED–CHECK. Its rule that the stricter statement wins lets the strategist's line govern.
- **Supervised use.** The owner's account holds 0.3.1 under decision 0054. Installing 0.3.3 needs a new grant.
