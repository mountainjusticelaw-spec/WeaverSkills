# Georgia case-history and rule check, and third tool survey: 2026-12-22

Owner request (2026-12-22, 04:22 Eastern): search GitHub and similar sites by keyword for more repositories useful for verification or improvement. Done by Claude (Opus 5.6) in a cloud session. It follows the [first survey](../2026-12-22-verification-tools/README.md) and its [addendum](../2026-12-22-verification-tools-addendum/README.md). A parallel session, asked the same thing, ran its own search (branch `skill/strategist-0.3.5-official-text`, commit `b98d927b`); its finds are not repeated here. Nothing here is an owner decision. Evidence labels: [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9.

## Result

1. **Best find: [`docketx/us-caselaw-ga`](https://huggingface.co/datasets/docketx/us-caselaw-ga)** (Hugging Face, CC0): 231,076 opinions of the Supreme Court of Georgia and the Court of Appeals from CourtListener, updated 2026-12-21. Free, no account. It covers the years after 2017 that the scanned-reporter archive lacks. The addendum listed the dataset with its source and license unchecked.
2. **Second: [`lexifina/united-states-georgia-law`](https://github.com/lexifina/united-states-georgia-law)** (CC0): Georgia Constitution, Code, session laws through 2026, and court rules with amendments through November 5, 2026, as text with a git history.
3. **Used at once.** Five cases in `georgia-criminal-defense-elite` 0.2.5 were cited without the later decision that overruled or disapproved them, one on the exact point cited. Corrected in 0.2.6. One in `elite-georgia-civil-litigation-strategist` is still open (below).
4. **The connector check misses some.** Descrybe's status check reported *Barr* and *Wilson* as "positive: followed". It reported *Ray* and *Jones* as overruled. Neither tool replaces a citator.

## Files

| File | Purpose |
|---|---|
| `ga_case_history.py` | `build`: index the downloaded opinions. `check`: for each Georgia cite in a file or folder, compare the name and year, and list later opinions that call it overruled, disapproved, superseded or similar |
| `test_ga_case_history.py` | Eight offline tests on invented opinions. CI does not run them |

To repeat: download the dataset's `*.jsonl.gz` files (529 MB for the main one), clone the two `lexifina` case-law repositories with `git clone --filter=blob:none --no-checkout`, then run the two commands in the script's header. Building the index took about two minutes.

## Case check

Verified: run 2026-12-22. "Found" means the reporter page matches the name and year given. Every flagged row for the first two skills was read. The first version of the script skipped the year when a parallel cite came before it (raised by the automated Codex review of PR #159); it was repaired and all three rows below were run again, with the same counts.

| Skill | Different Georgia cites | Wrong name or year | In neither source | Flagged for later treatment | Needed a correction |
|---|---|---|---|---|---|
| `georgia-criminal-defense-elite` 0.2.5 | 504 (471 give a year) | 0 | 26, mostly 2025 and 2026 volumes | 56 | 5 |
| `elite-georgia-civil-litigation-strategist` 0.3.5 (first commit) | 60 (59 give a year) | 1, already recorded there as a wrong cite (179 Ga. App. 21) | 1 (324 Ga. 612) | 13 | 1 |
| The other Georgia skills on `main` at `1b4780f7`, together | 50 | 0; the one mismatch is an invented example | 6: three recent cases and three invented examples | 7 | 0; no later treatment affects the point cited |

### Corrected in `georgia-criminal-defense-elite` 0.2.6

| Case | Skill used it for | Later decision (passage read) |
|---|---|---|
| *Barr*, 302 Ga. App. 60 (2010) | The State need not prove knowledge of drug weight | Overruled on that point, *Scott v. State*, 295 Ga. 39 (2014), n.4. § 16-13-54.1 changes the rule for later offenses |
| *Jones*, 272 Ga. 900 (2000) | Proof of venue | Division 3 overruled, *Worthen v. State*, 304 Ga. 862 (2019): venue may be inferred from closeness |
| *Wilson*, 292 Ga. App. 540 (2008); *Vincent*, 271 Ga. App. 138 (2004) | Tolling of probation | Disapproved in part, *Sentinel Offender Servs. v. Glover*, 296 Ga. 315 (2014), Division 3(b) |
| *Mohammed*, 226 Ga. App. 387 (1997) | First-offender revocation is discretionary | Disapproved in part, *Bliss v. State*, 244 Ga. App. 160 (2000), which favors the defense |

*Outlaw*, 311 Ga. 396, n.5, also disapproves language in *Lofton*, 310 Ga. 770. *Lawrence*, 228 Ga. App. 745, looked overruled, but the overruling decision was itself reversed (272 Ga. 639), so only a history note was added.

### Open in `elite-georgia-civil-litigation-strategist` (BACKLOG B-230)

Not edited here, because another branch is changing the same lines.

| Row | Finding |
|---|---|
| C34, *Ray v. Stinson*, 254 Ga. 375 | *Curran v. Scharpf*, 290 Ga. 780, 783–784 (726 SE2d 407) (2012): an objection to the *form* of a verdict is still waived if not made before discharge, but failing to object does not waive a *substantive* challenge. To the extent *Ray* suggests otherwise it is disapproved "and should no longer be followed". `discovery-evidence-trial.md` cites *Ray* alone. The case-archive check on the parallel branch records no overruling words for this row |
| C46, *State v. Almanza*, 304 Ga. 553 | The opinion does not mention plain error. It does support the sentence now marked LEAD: where a Georgia evidence rule is materially identical to a federal one, federal appellate decisions guide, and the Eleventh Circuit's prevail in a conflict. *Vallejo v. State* (Ga. App. Nov. 8, 2021) calls *Almanza* overruled in part on other grounds by *Smith v. State*, 309 Ga. 240 (2020); the downloaded *Smith* opinion has no such words, so this is an Open question |
| C15, C36 | Reporter cites confirmed by later opinions: *Durland v. Colotl*, 359 Ga. App. 170 (855 SE2d 83) (2021); *Roney v. Wright*, 362 Ga. App. 714 (870 SE2d 64) (2022) |
| USCR 4.3 | Amended effective November 5, 2026; the skill cites it without the date |
| USCR 6.1, 25.1 | USCR 6.1 requires e-mail notice within 24 hours of e-filing, which the topic files do not mention. USCR 25.1's timing matches the official text, so its "pull" mark can go |

## Rule check

Verified against the text in `lexifina/united-states-georgia-law`, an unofficial copy that names its official PDF. The November 5 changes were also seen on courtrules.net. The court orders were not read.

- **USCR, effective November 5, 2026:** 4.3 (withdrawal), 10.2 (opening statements), 21, 21.1, 21.3 and 21.5 (limiting access to files).
- **USCR, earlier in 2026:** 36.19, digital recording (February 26); 17.1, 25.3 and 43.1 (April 9).
- **Others:** Juvenile Rules 24.2 and 25.2 (September 3); Business Court Rule 16-7 (June 11). Source-reported from courtrules.net: Supreme Court Rules 4, 19 and 36, effective December 17.
- **USCR 10.3:** requests to charge are due at the commencement of trial. The criminal skill said before the charge conference; corrected.

## Projects

Copies were read, not run. Nothing was installed.

| Project | Commit | License | Finding |
|---|---|---|---|
| docketx/us-caselaw-ga | `8dd831b2` | CC0 | **Use.** Later history for Georgia cites |
| lexifina/united-states-georgia-law | `2362d17b` | CC0 | **Use.** Rules and 2026 acts in one place, with dated history. Part of `lexifina/global-law` (`5f896d55`) |
| lexifina/united-states-georgia-caselaw, -appellate-caselaw | `379ca03b`, `b843f4cb` | CC0 | **Use with the first.** About 172,000 decisions to about 2019, with an index by reporter page |
| snapsynapse/ai-incident-law | `fbafb38c` | MIT | AI-misuse rulings by court. Its Georgia entries include *Payne v. State*, 324 Ga. 305. Lead only |
| openbankruptcyproject (AI-court tracker) | `b590b551` | none found | No Georgia entries found |
| codearranger/claude-legal | `66ab9d31` | MIT | Source of 26 firm skills. No change to its Georgia plugin since our copy (`ff9c340d`) |
| StephenSook/instanter, jayblast-spec/docketshield-app | `f6d14e9f`, `f39d0e31` | Apache-2.0, MIT | Eviction-answer deadline tools. Not tested; the firm's skills cover this |
| ThomasMoreAI/legal-skills-open, CaseMark/skills, danepps/legal-research-skills, RobertHH-IS/legalcode-skills | `43e01b0a`, `e59de9fe`, `ddeeac10`, `e8c1f7c1` | Apache-2.0, Apache-2.0, MIT, none found | Skill collections. The Georgia skills in the first are copies of `claude-legal`. Nothing needed |
| foklepoint/court-rules-mcp, mpersinger87/mayaclerk-open-law, lyxx3rd/LegalCiteTrust, modelstill/modelstill, rolldavid/citizenrun | `6e991ade`, `f5bd2220`, `bfb749a1`, `1f0600bf`, `675edd51` | MIT, own terms, Apache-2.0, Apache-2.0, Apache-2.0 | Names, file lists and opening pages only. No present need |

## Method

- 178 GitHub repository searches (89 phrases, sorted by relevance and by stars) returned 1,238 different repositories, 965 of them new to the firm's surveys. 18 searches inside files returned 169. Hugging Face, Lawve, SkillDB, aitmpl and Lacuna were also searched. Firecrawl was out of credits.
- Topics: Georgia opinions, rules and acts as data; later history; citation checks; deadline tools; AI-order trackers; legal skill collections; skill tests.
- No client, matter or firm detail went into any query.

## Limits

- **Not a citator.** The script sees only opinions that give the "Ga." or "Ga. App." page, cannot tell whether an overruling was itself reversed, and reads no federal decisions. Silence does not show good law.
- **Gap in the data.** Some opinions added to CourtListener between the September 30 export and late November 2026 are missing.
- **Unofficial copies.** No attorney has confirmed any wording. Passages were read, not whole opinions, except where the skill's ledger says so.
- **Other Georgia skills** were run through the script and their flagged rows read briefly. Their propositions were not compared with the opinions.
