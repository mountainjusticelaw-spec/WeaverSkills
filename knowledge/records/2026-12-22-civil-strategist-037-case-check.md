# Civil strategist 0.3.7: case holdings checked against the opinions

## Request and base

On 2026-12-22 (04:34 Eastern) the owner asked for more searches of GitHub and similar sites for repositories useful for verification or improvement. The search found two free sources of Georgia opinions, and they were used on this skill. Sources, tools and full results: [research folder](../../sources/research/2026-12-22-case-archive-check/README.md).

- **Base.** `main` at `1b4780f7` (0.3.6 and the magistrate rent-cap change merged).
- **Earlier commit.** Part of this work was pushed as `b98d927b` to the 0.3.5 branch after PR #155 had merged, so it never reached `main`. This change carries it over and extends it.
- **Roles.** One AI session searched, read, wrote and checked. It is not independently reviewed (PROTOCOLS.md P-03).

## What changed in the law text

| Row | Case | Problem | Now |
|---|---|---|---|
| C20, C71 | *Grace Bros. v. Farley*; *Thomas v. Dickson* | Special-injury test given for closely held companies, which *Grace Bros.* excepts | *Thomas* factors for close corporations |
| C31, C11, C72 | *Penny Profit*; *Brumbelow*; *Johnson v. DeKalb County* | *Penny Profit* cited for letters or emails; it enforces an undisputed oral settlement | Right case for each point. The rule on emails was right; the cite was not |
| C13 | *Cooper Tire v. Koch* | Plaintiff's duty said to start only when she contemplates suit | Also when she reasonably should anticipate it |
| C25 | *Long v. Greenwood Homes* | Holding on voluntary dismissal missing | Stated, with the statutes that have changed since |
| C36 | *Roney v. Wright* | Cited for transfer of over-cap counterclaims, which is only background there | Removed for that point |
| C46 | *State v. Almanza* | Row described a plain-error rule that is not in the opinion; two files said the Eleventh Circuit clause could not be found | Clause quoted at 304 Ga. at 559 (3) |
| C15 | *Durland v. Colotl* | Cite unconfirmed, no holding | Both stated |
| C34, C75 | *Ray v. Stinson*; *Curran v. Scharpf* | *Ray* cited for waiver by silence with no mention that *Curran* (2012) disapproved it for substantive challenges | Limited to objections of form; *Curran* added |
| C18 | *Carmichael* | Holding not read; a companion-case name reported as an index mismatch | Holding stated, companion case explained |
| C26 | *Love v. McKnight* | "More than negligence" | The Court's standard |
| C73 | *Fidler v. AIKG* | Absent | A broad preservation letter still triggers the duty |
| C74 | *Otu v. Whyte-Otu* | Unread lead | No magistrate garnishment on a judgment above the cap |

Also: 27 rows rest on passages in the scanned reporters and 18 on the public set, reporter cites added for *Tate* and *Omni*, and individual judges' AI orders listed as leads (R12).

## Checks

| Check | Result |
|---|---|
| `python3 scripts/validate.py` | OK, on the working tree before commit |
| `python3 -m unittest discover -s scripts -p "test_*.py"` | 414 run, OK, 6 skipped, on the working tree before commit |
| Research tools' own tests | 14 run, OK |
| Register | 179 rows, 11 columns each, no repeated ID, checked by script |
| `check_code.py` on the Georgia Code data | 244 cited sections active, 7 not in the file and 3 reserved. None of the ten comes from this change: they are 2026 acts, former sections, or sections the text calls repealed. Nine quotations match; one could not be placed |
| Behavioral cases (T50 to T55, T3 and all earlier cases) | **Not run** |
| Attorney confirmation, citator, independent review | **Not done** |

## Open points

- *Fidler* (Sept. 29, 2026) and *King v. City of East Point* (May 21, 2026) are recent. Reconsideration and certiorari were not checked.
- *Otu* does not mention § 5-3-9(e), which lifts the magistrate cap from the reviewing court's own decision. The text says not to rely on that section to save a case filed over the cap.
- `ga-research-standards` still calls the *Almanza* clause unlocated (B-128, B-232).
- Ten cases in other skills had later treatment their text did not mention on 2026-12-22. PR #159 (merged 2026-12-25) and PR #165 change the two criminal skills. *Lau's Corp.*, cited in five civil skills, is not followed up (B-233).
- The first push of this change said no later opinion overrules a case for the point the skill uses. That was wrong for *Ray v. Stinson*. The correction and the reason the script missed it are in the research folder.

## Reversal

Revert the merge commit. Installed copies are unaffected: the approval in decision 0055 covers 0.3.4 only, and a new approval is needed to install this version.
