# Case-archive check and second tool survey: 2026-12-22

Owner request (2026-12-22, 04:34 Eastern): search GitHub and similar sites by keyword for more repositories useful for verification or improvement. Done by Claude (Opus 5.6) in a cloud session. It follows the [first survey of the same day](../2026-12-22-verification-tools/README.md) and leaves out what that one covered. Nothing here is an owner decision. Evidence labels: [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9.

## Result

1. **Best find: Harvard's Caselaw Access Project archive** (`static.case.law`): free, no account, scanned printed reporters. It was used at once on `elite-georgia-civil-litigation-strategist` 0.3.5 and exposed four case descriptions that the opinions do not support. They are corrected on the same branch.
2. **Struck-out text in bills can be caught by script.** `struck_text.py` (this folder) marks deletions in the acts as passed. It reproduces the HB 413 and SB 68 deletions that plain extraction loses.
3. **For the test runs:** `edonadei/caliper` runs the same tasks with and without a skill, repeats them and compares. It fits the evaluation design in the [0.3.5 record](../../../knowledge/records/2026-12-22-civil-strategist-035-official-text.md). Not installed: runs use paid model time.
4. **Largest gap left: later history after 2017.** The archive stops there. The official CourtListener server (first survey) is the best candidate and needs a token.

## Files

| File | Purpose |
|---|---|
| `check_cases.py` | `cites`: does each Georgia cite resolve to the named case. `history`: later Georgia decisions with overruling words near a cite |
| `struck_text.py` | Marks deleted text in a born-digital bill PDF |
| `test_case_tools.py` | Eight offline tests. CI does not run them |

Both scripts are research tools, not validator checks.

## Case check of the strategist

Verified: run on 2026-12-22 against the 0.3.5 branch.

| Check | Result |
|---|---|
| Official Georgia cites inside the archive | 45. Name and year agree for 44. The other, 179 Ga. App. 21, is *Johnson v. State*, which the skill already records as a wrong cite |
| Parallel S.E.2d cites | 39 confirmed by the archive's own list. None conflicts. Four older ones are missing from that list and were not checked here |
| Outside the archive | Decisions after 2017 in the official reports: not checked |
| Later Georgia decisions citing these cases | 1,388 opinions downloaded and searched. Nothing overrules or disapproves a case for the point the skill uses. *Lau's Corp.* is called "abrogated in part on other grounds" once, now noted. For *Lau's* only later Supreme Court decisions were searched, not the 1,561 from the Court of Appeals |
| Passages read against the skill's sentence | 27 case rows. Four problems, below |

| Case | Skill said | Opinion says |
|---|---|---|
| *Grace Bros. v. Farley*, 264 Ga. 817 | Gives the factors for direct suits in closely held entities | Its special-injury test applies "outside the context of a close corporation". The close-corporation rule is *Thomas v. Dickson*, 250 Ga. 772 |
| *Penny Profit Foods v. McMullen*, 214 Ga. App. 740 | Attorneys' letters or emails can be the required writing | Enforces an oral settlement that the attorneys did not dispute. The letters rule is *Brumbelow*, 251 Ga. at 676. Neither mentions email |
| *Cooper Tire v. Koch*, 303 Ga. 336 | Plaintiff's duty starts when she contemplates litigation | Also when she reasonably should anticipate it |
| *Long v. Greenwood Homes*, 285 Ga. 560 | Magistrate appeal is a de novo trial | True, and the holding is that a voluntary dismissal there ends the case, not the appeal. The statutes have changed since |

## Projects

Copies were read, not run. Nothing was installed.

| Project | Commit | License | Finding |
|---|---|---|---|
| static.case.law (Harvard Library Innovation Lab) | site, 2026-12-22 | Public-domain opinions | **Use.** Ga. to volume 302, Ga. App. to volume 342, S.E.2d in part to volume 831 |
| edonadei/caliper | `e6195fdacfb1` | MIT | **Trial, if the owner approves the cost.** With-and-without runs, three attempts by default, fixed judge model, spec check without a model |
| Votega/ga-legislation | `87f0e0094850` | CC BY-SA 4.0 | **Use as a cross-check.** Georgia bills with act numbers, signing dates and veto messages, updated 2026-12-20. All 12 act numbers of 2025 and 2026 written beside a bill in the skill match. A title can be stale: HB 413 still shows a sawmill bill |
| niles-liu/pdf-strikethrough-detect | `77a0a65646d0` | MIT | Finds struck text in digital and scanned PDFs. Not needed for digital acts (`struck_text.py` does it); the candidate for scanned ones |
| NVIDIA/SkillEvaluator | `54511aaf6cc4` | Apache-2.0 | 500+ static checks without a model key, and live runs in Docker. Overlaps `scripts/validate.py`; second choice to caliper for live runs |
| ai-law-society-lab/Legal_Phantom_Citation (Hugging Face) | card read | CC BY 4.0 | 1,300 passages with planted citation errors. Good source for citation-check test cases |
| Kingsfield-Lawfare/legal-citation-benchmark (Hugging Face) | card read | CC BY 4.0 | 1,979 entries, 27.6% checked against opinion text by its own count. Not a reference set yet |
| zlucia/courtlistener-case-law-index-2026-09-30 (Hugging Face) | card read | other | Search index of 10.2 million decisions. Would close the post-2017 gap offline, but size and license need checking first |
| codexpublicus/citation-bench | `811db71c0107` | see its LICENSE.md | Tests for citation extractors. Useful only if the firm builds one |
| igorsaevets/krokai-law | `e48d705e338c` | MIT | Word-for-word quotation check against downloaded sources. Overlaps `check_code.py` |
| freelawproject/reporters-db, courts-db | `2bf7fe58540c`, `4e5a09c373be` | BSD-2-Clause | Reporter and court name data. No present need |
| rgb-create/ai_court_rules_tracker | not reachable | unknown | Its page was empty when read |

No GitHub project tracks Georgia courts' AI orders. A website does: the legalaigovernance.com Georgia page lists 14, for N.D. Ga., Fulton Superior and DeKalb State judges (Source-reported; register row R12). It does not list the Appalachian, Blue Ridge or Conasauga orders. Ropes & Gray's tracker lists Georgia orders too, but its table did not load.

## Method

- 78 keyword searches of GitHub (395 different repositories), 10 of Hugging Face, 10 of GitLab, 4 of Zenodo and one of Lawve, with web searches for bill-markup tools and AI-order trackers. GitLab returned 36 hits, most of them for other countries and none useful here. Zenodo returned nothing. Codeberg refused every request.
- Topics new to this survey: case archives, later history, struck text in bills, Georgia legislation data, AI-order trackers, with-and-without skill tests, planted citation errors.
- Hits for the country of Georgia were discarded.

## Limits

- The archive is a scan with some reading errors. `history` finds words near a cite; it is not a citator, and silence does not show good law.
- Passages were read, not whole opinions. No attorney has confirmed the new wording.
- Only the strategist was checked. The firm's other Georgia skills cite cases that this script can test the same way.
