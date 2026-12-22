# Civil strategist 0.3.5: research, reconciliation and candidate

## Request, base and roles

On 2026-12-22 at 03:32 Eastern the owner supplied a prompt, "Audit-to-Optimized-Candidate: Research, Repair, and Validation" (version 1.0), for the strategist 0.3.1 at `48ca2ff588ea57eff8e0b88fccbc57cacf9412ba`. It asked for a candidate outside the repository and no pull request. At 03:45 the owner wrote "PR", read here as authorization to deliver the candidate as a pull request. Merging, installing and running metered evaluations were not authorized.

- **Base.** The prompt names 0.3.1. `main` moved while this was in progress: 0.3.2 (PR #149), 0.3.3 (PR #150) and 0.3.4 (PR #151) merged on the same morning from other sessions. A pull request has to start from `main`, so this branch starts at `b5345c53033081e292a08cfbaeaf9664325ed3f6` (0.3.4, with its install approval in PR #154) and keeps its text. An earlier draft numbered 0.3.3 was dropped, and points 0.3.4 already covered (garnishment exemptions, the second § 36-60-34, HB 1024) were not repeated. Cumulative comparison with the audited version: `git diff 48ca2ff5 -- skills/legal/elite-georgia-civil-litigation-strategist`.
- **Not supplied.** The prior audit report and its evidence archive were named in the prompt but not attached. They were not found in the repository, Dropbox or either connected Google Drive account.
- **Roles.** One AI session researched, wrote and checked this change. It is not independently reviewed (PROTOCOLS.md P-03). An automated Codex review of PR #155 raised two points, both accepted (finding 10); it is not the P-03 review.

## Prior audit items

Original wording is known only as quoted in the prompt and in the [0.3.2 record](2026-12-22-civil-strategist-031-outside-audits.md).

| Item | Original claim (as quoted) | Status now | Next action or test |
|---|---|---|---|
| IMP-01 | Freeze and run the behavioral cases | Assurance gap, blocked: a run is metered and needs approval | Run B-127 on 0.3.5 |
| IMP-02 | Verify consequential legal expectations by proposition | Partly done: orders and 2026 acts below read at the source. No attorney confirmation, no citator | Attorney review, HB 295 first |
| IMP-03 | Unknown trigger or missing document | Source fix present (0.3.2), behavior unverified | Cases E1, E29 |
| IMP-04 | Proposition status or unique-authority count | Source fix present (0.3.2), behavior unverified | Case E30 |
| IMP-05 | Smaller mandatory core | Not adopted, see Decisions | Compare on the same cases first |
| IMP-06 | Host, installed bytes, companion, action boundary | Verified for file content in the 0.3.2 record. Host controls and boundary behavior unverified | Cases E23 to E28 with fake sinks |
| U-06 | Installed copy not tied to the audited version | Closed for file content (0.3.2 record) | None |
| U-07 | Branch protection | Verified 2026-12-22 in the 0.3.2 record: `main` is not protected | B-005 |
| U-01 to U-05, U-08 to U-10 | Not available | Not rechecked: text not supplied | Owner supplies the report |

## Findings and corrections

Verified means read at the named source on 2026-12-22. It does not mean an attorney or citator confirmed the law.

| # | Finding in 0.3.4 | Evidence | Change | Test |
|---|---|---|---|---|
| 1 | The Blue Ridge order was known only from a news report. It requires a certification inside the filing, before the signature block, under penalty of perjury, covering record cites | Verified: signed PDF on the clerk's site, both pages viewed (R09) | B10, A5, `SKILL.md` | T41 |
| 2 | The Conasauga order was missing. It also requires disclosure on the record at oral argument | Verified: scan of the signed, clerk-stamped order, both pages viewed. The copy came from a law firm's page, not the court (R10) | B10, A7, `SKILL.md` | T42 |
| 3 | Appalachian orders: signing dates, Exhibit A wording and reach to evidence were unconfirmed | Verified: signed PDFs on the circuit's site (R06, R07) | B10, B4 | T6 |
| 4 | Banks County and two circuits missing from the map | Verified in the unofficial Code file (S92) | B9 | None |
| 5 | Business Court windows stated without the rule for older cases | Verified: act page images (S75) | B2 | T32 |
| 6 | HB 413 (transfer-on-death deeds) not mentioned | Verified: act page images (S89) | B1 | T44 |
| 7 | HB 1470 stated without the outcomes that qualify or the use of the notice | Verified: act as passed (S88) | B1 | T43 |
| 8 | HB 1208, HB 1344 and SB 406 stated in one line each; HB 295 effective date a LEAD | Verified: act page images and the official summary (S78, S79, S90, S91) | B1, B4 | None |
| 9 | Extracted text of an amending act shows struck words as current | Verified: HB 413 lines 80 to 84 and SB 68 line 100. A first draft of the HB 413 entry, taken from extracted text, stated the repealed nine-month limit as current; the page image showed it struck, and the entry was corrected before commit | A3 rule 5, `SKILL.md` item 8 | E33 |
| 10 | First commit of this branch (`75efd7db`) left out the exception for affidavits recorded before July 1, 2026 (§ 44-17-2(f)), and said that only fines and fees are excluded from the SB 406 lien minimum | Verified: raised by the automated Codex review of PR #155; both confirmed on the act page images (HB 413 lines 85 to 91; SB 406 lines 424 to 426) | B1, S79, S89 | None |
| 11 | Three cases cited for a point the opinion does not make (*Grace Bros.*, *Penny Profit Foods*, *Cooper Tire*), and *Long v. Greenwood Homes* cited without its holding | Verified: passages read in the scanned reporters ([check](../../sources/research/2026-12-22-case-archive-check/README.md)) | B2, B4, B5, B6; C13, C20, C25, C31, C63 | None |
| 12 | AI orders of individual N.D. Ga., Fulton and DeKalb judges not mentioned | Source-reported: tracker page | B10, R12 (LEAD) | None |

Section check: 255 sections are cited in `SKILL.md` and the topic files of 0.3.4, counting ranges. 23 are in the official 2026 table, and each is addressed. Of the table's 1,308 lines, 32 did not parse; those were read by eye and are vetoed bills, wrapped lines or tax sections this skill does not cite.

## Research and decisions

The owner's research task (`wf-7b254cd5`, public sources, no skill text sent) returned a report. Its statements were treated as leads.

| Question | Source and strength | Decision |
|---|---|---|
| Skill size | Anthropic authoring guidance: body under 500 lines. Agent Skills specification: under 5,000 tokens recommended (Source-reported). arXiv 2507.11538: compliance falls as instructions grow, tested on keyword inclusion; a 2026 vendor re-run reports little loss | **Keep the core.** `SKILL.md` is 174 lines and 27,582 bytes. Estimate: 6,100 to 6,900 tokens, at 4 to 4.5 bytes per token. Cutting controls without a before-and-after run cannot be shown to be safe |
| Status per authority or per proposition | *Hallucination-Free?*, J. Empirical Legal Stud. 22:216 (2025), peer-reviewed: real citations that do not support the point are a distinct failure. The Blue Ridge and Conasauga orders certify each cite "for the proposition cited" | **Keep** the 0.3.2 rule |
| Missing dates | AbstentionBench, arXiv 2506.09038 (NeurIPS 2025): models handle underspecified questions poorly | **Keep** the 0.3.2 three-way rule |
| Evaluation design | SkillsBench, arXiv 2602.12670 (preprint): paired runs, with some tasks made worse by a skill | **Adopt for B-127:** 0.3.1 against 0.3.5 on the same cases, model and tools, at least three runs each, a no-skill arm as a supplement, paired comparison. Report every critical failure; zero failures in a few runs does not show reliability |
| Injection through documents | AgentDojo, arXiv 2406.13352 | **Keep** A4 |

Rejected after checking:

- **"Rent in a dispossessory is uncapped."** The report did not open *Setlock v. Setlock*. Register rows C08 and C53 to C55 record *Smith v. Bell* treating the older case as implicitly overruled. The skill keeps "unsettled".
- **"The § 9-11-12(j) stay may not be extended."** Those words are struck through in the signed act and absent from the Code file (S93).
- **"State no date for an HB 295 claim."** A labeled protective date guards the client; the skill keeps December 31, 2026 for 2026 events.
- **Fine-tuned models, retrieval frameworks, Hugging Face datasets.** Nothing in an instruction-only skill needs them.

Not searched, because the research task ran out of searches: OWASP and NIST originals, Codex host documentation, and Hugging Face and GitHub evaluation tools. No finding above rests on them.

## Checks

| Check | Result |
|---|---|
| `python3 scripts/validate.py` | OK, on the working tree before commit |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | 413 run, OK, 6 skipped, on the working tree before commit |
| Georgia Code check (`check_code.py`, file through the 2025 session) | No new missing section beyond those the 2026 acts enact; no altered quotation |
| Register rows (`authority-register.csv`) | 165 rows, 11 columns each, checked by script. `validate.py` does not check this: it passed while one row was malformed during drafting |
| Quoted certifications against OCR of the scans | Word for word, apart from OCR reading "AI" as "Al" once |
| Behavioral cases (T41 to T44, E33 and all earlier cases) | **Not run** |
| Attorney confirmation, citator | **Not done** |

Disposition: **BUILT - BEHAVIOR NOT VERIFIED.** Source improvement with behavioral assurance pending.

Official files read (SHA-256, first 12): Blue Ridge order `8f3fa11265d5`, Conasauga order `59119874d16e`, Appalachian superior `9ea7550563da`, juvenile `cf7cedfe209a`, HB 295 `a4419d64da17`, HB 413 `7f45cd7079e6`, HB 1024 `e49ea2d18395`, HB 1185 `f32612be1622`, HB 1208 `fba6b2485cb6`, HB 1344 `935f84819765`, HB 1470 `913ca87f8321`, SB 406 `d78c9f19ddf0`, SB 447 `e970503d48b1`, SB 68 `6d9569244f60`, Legislative Counsel summary `91ff699f809e`.

## Review handoff and reversal

An independent reviewer (P-03) reads the full diff against `main` at the base above, opens each file above, and looks hardest at: the HB 413 entry and its protective nine-month date; whether the Blue Ridge order runs from signing or filing; the Conasauga copy's source; the § 51-1-58 summary; and whether any sending, filing, approval or citation rule changed (none was intended). The reviewer does not edit the branch.

To reverse: revert the merge commit. Installed copies are unaffected: the approval in decision 0055 covers 0.3.4 only.
