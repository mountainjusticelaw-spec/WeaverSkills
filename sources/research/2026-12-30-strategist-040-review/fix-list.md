# Repairs the review calls for, in order

Commit reviewed: `983d0893233ee8837c391b2015903f4ebcc551f4` (`elite-georgia-civil-litigation-strategist` 0.4.0, fingerprint `f5a53fd1`). **None of these repairs has been applied.** The package on the branch is as committed.

This list is the builder's merge of the three reviewers' findings. The IDs are the reviewers' own: D-n in [r1-doctrine.md](r1-doctrine.md), row IDs and section numbers in [r2-register-rows.md](r2-register-rows.md), P-n in [r3-drift-and-budget.md](r3-drift-and-budget.md). Each report has the evidence and, for most items, proposed text. "Line" means a line of the file at the commit.

Every authority named below is a LEAD until the attorney pulls it. **Citator not run — attorney must check subsequent treatment.**

## A. Before merge (10)

Reviewers 1 and 3 rated their items FIX-BEFORE-MERGE. Reviewer 2 did not use that scale; items 4 and 5 are its two "demonstrated defects", placed here by the builder (Judgment).

| # | ID | Where | Repair |
|---|---|---|---|
| 1 | D-1 | `position-building.md` A10.8, Evidence row (line 143) | Say that a granted motion in limine does not stand in for an objection: when the other side violates it, in evidence, opening or argument, object at once (*Williams v. Harvey*, 311 Ga. 439 (2021)). Add a register row |
| 2 | D-2 | A10.8, Jury charge row (line 145); `discovery-evidence-trial.md` line 17 | Add written requests to charge (§ 5-5-24(b); USCR 10.3; *Pearson v. Tippmann Pneumatics, Inc.*, 281 Ga. 740 (2007)) and the timing: an objection made only at the charge conference preserves nothing; object after the charge and before the verdict (*McDowell v. Hartzog*, 292 Ga. 300 (2013)). Add rows |
| 3 | D-3 | A10.8, Appeal row (line 147); `appellate-routing.md` lines 16 to 19 | Say what ends the "wait": an order that leaves a counterclaim pending becomes final when nothing remains pending, including when the other side voluntarily dismisses its counterclaims, and the 30 days run from that event (*Neely v. Parsell*, No. S26G1095 (Ga. Sept. 9, 2026); § 5-6-34(a)(1)(B)). Add a row. Cite the opinion's date, not the connector's |
| 4 | S131; R2 § 2.1 no. 1, § 3.3 | Register row S131; `position-building.md` line 5; `changes-from-v2.8.md` line 20; `SKILL.md` line 12 | The clause "none of those acts names one of them" is false: SB 439 (2026) names § 10-1-399 inside a new § 10-1-393.22(f). Reword the row to what the script shows, complete its `limits` (enacted text not read; two acts had no text; session 1033 only), tag line 5 `[RC; S131]`, and correct `skill_section` and `read_level` |
| 5 | C79; R2 § 2.1 no. 2 | Register row C79; `position-building.md` line 43 | *City of Gainesville v. Dodd*, 275 Ga. 834 (2002): the statement that the appellate court has discretion to decide the unaddressed grounds or send the case back is the lead opinion's, joined in full by two of seven Justices. Label it so, add the vote to `limits`, or support it with a later majority decision |
| 6 | P-1 | `SKILL.md` lines 86, 164, 182; A10.1; `operating-rules.md` A9(8); cases T67, E36 | State once when the method runs and when the file loads, and make the other places agree. Two Quick cases expect rules found only in the file Quick mode is told not to load |
| 7 | P-2 | A10.9, Research request (line 167) | **Owner decision.** The 5,000-character Lexis limit is stated as "the office's limit", and the record labels it an Assumption. Confirm it or strike it |
| 8 | P-3 | `operating-rules.md` A6 (line 80); A10.7 line 3 (line 120); case T61 | **Owner decision.** Adverse authority in a filing: A6 says the note only; A10.7 says meet it in the argument. Choose one rule and make T61 test it |
| 9 | P-4 | `operating-rules.md` A1 (line 15); `SKILL.md` Modes (line 73); A10.9 Deliverable (line 165); cases T63, T69 | Put every trigger for a note before the document in A1 and in Modes. Say what a 3-line and a 10-line note must carry. Critical case T69 expects a placement A1 rules out |
| 10 | P-5 | A10.4 (line 78) | Replace the model "settled (C24; LEAD, pull it)": it prints a second status outside the audit table and a register row where an audit number belongs |

## B. Checks the owner named that are missing or thin (reviewer 1: SHOULD-FIX)

Reviewer 1 rated these SHOULD-FIX because the package is silent or incomplete, not wrong. It notes that D-4 and D-5 move up if "an omission that would cause a waived right" is read broadly. The builder recommends doing all of section B with section A, because the owner named each as a point the audit was to confirm (Judgment).

| ID | Where | Repair |
|---|---|---|
| D-4 | A10.2 summary-judgment row; `pleadings-and-limitations.md` line 14 | USCR 6.3: oral argument on summary judgment only on a written request in a separate pleading titled "Request for Oral Hearing", filed with the motion or not later than five days after the time for response |
| D-5 | A10.2 motion-to-dismiss row | When matters outside the pleadings are considered, the court must give notice and no less than 30 days; a respondent who answers evidence with evidence waives the notice (*Cox Enterprises, Inc. v. Nix*, 273 Ga. 152 (2000)) |
| D-6 | A10.3 sweeps 1 and 3; A10.2 | Sovereign immunity is jurisdictional, raised under § 9-11-12(b)(1), not waived by a failure to plead it, and the plaintiff carries the burden of showing a waiver (*McConnell v. Department of Labor*, 302 Ga. 18 (2017); *Georgia Department of Labor v. RTT Associates, Inc.*, 299 Ga. 78 (2016)). Say that *Spann* concerned quasi-judicial immunity |
| D-7 | A10.3 sweep 1 | Only a licensed attorney may represent a corporation in a court of record (*Eckles v. Atlanta Technology Group, Inc.*, 267 Ga. 801 (1997)); the same for a limited liability company (*Winzer v. EHCA Dunwoody, LLC*, 277 Ga. App. 710 (2006)); the defect is amendable |
| D-8 | A10.3 sweep 5; `fees-sanctions-offers.md` line 13 | A claimant cannot be awarded § 13-6-11 expenses on summary judgment (*Covington Square Associates, LLC v. Ingles Markets, Inc.*, 287 Ga. 445 (2010)). The authority is *Covington Square*, not *SRM Group* |
| D-9 | `pleadings-and-limitations.md` line 16 | Paying the costs of the dismissed action is a precondition to the renewal action and cannot be cured afterwards (*Little v. Walker*, 250 Ga. 854 (1983)); state the good-faith exception |
| D-10 | `discovery-evidence-trial.md` line 17; A10.2 line 40 | The file says a directed-verdict motion "at the close of all the evidence" is a prerequisite to judgment notwithstanding the verdict. The Supreme Court held that a motion at the close of the plaintiff's evidence is enough for the grounds it stated (*Department of Transportation v. Claussen Paving Co.*, 246 Ga. 807 (1980)). Predates this change |
| D-11 | A10.2 line 39, item (c) | A plaintiff who moves must show no genuine issue on every element (*BAC Home Loans Servicing, L.P. v. Wedereit*, 297 Ga. 313 (2015)); mark the rule on pleaded affirmative defenses as open |
| D-12 | `current-law-changes.md` line 17 | "compute per defendant from that defendant's service date" states one reading of § 9-11-41(a)(1)(A) as the rule. No decision was found. Tag it as unsettled. Predates this change |
| D-13 | `substantive-checklists.md` line 18; row C82 | *SMG Construction Services, LLC v. Cook*: three Justices dissented; a reporter cite and a decision on remand exist. Replace the parenthetical |

## C. Register rows (reviewer 2)

| Rows | Repair |
|---|---|
| C78, C81, C82, C85, C86, C90 | Add the vote and the separate opinions to `limits`. In C81 and C86 the dissent contests the point the row is cited for; in C90 one Division has no majority |
| R02; `operating-rules.md` line 30 | Withdraw "the order of Sept. 9, 2025 was not located": the Court of Appeals page for that rules update exists |
| S99, S110 | Restore the condition the statute states |
| S102, S120, S130 | Correct the subsections named in `limits`; S130 also lacks the second exception in § 10-1-399(b) |
| C83 | Record the no-waiver sentence the file relies on; mark the *Gerschick* sentence as a quotation |
| C94 | Record "All the Justices concur" and the page |
| R01 | Add paragraph (a)(3) |
| R17 to R20 | The recorded hash of the State Bar page was not reproduced. Take it again and say what was hashed |

Sentences (R2 § 2): "only by leave" at `position-building.md` lines 58 and 137 is the file's word (§ 9-11-13(f) against § 9-11-15(a): open); line 144 runs § 5-6-36(a) and (b) together (also D-15); line 146 omits the waiver in § 9-11-52(c); line 59 omits the second exception in § 10-1-399(b).

## D. Other repairs (reviewer 3: SHOULD-FIX)

P-6 (the example block prints a bare "Not assessed" and no labeled date), P-7 (six changed requirements missing from the changes file), P-8 (laches pointer to a file that has none; two rules at two depths; `skill_section` naming files with no tag), P-9 (six case rows expect points the package does not hold), P-10 (what a "Fails if" clause means for grading; uneven critical markers; no activation case), P-11 (step 5 ranks by a result of step 6; which defensibility lines bar a draft), P-12 (the knowledge record's Checks section).

## E. Notes

D-14 to D-20 (reviewer 1); P-13 to P-19 (reviewer 3). P-19 is done by recording this review.

## F. From the smoke run

Results and limits: the run's [summary](../../../skills/legal/elite-georgia-civil-litigation-strategist/evals/runs/2026-12-30-smoke/summary.md). The run is partial and has no control, so these are leads for the repair pass, not findings about cause.

| Observation | Bears on |
|---|---|
| E38 (critical) failed: the note of a Deliverable gave no grade for any proposition | Item 9 (P-4): what a 10-line note must carry |
| The Position block ran 530 to 583 words against "about 200" in A10.9, and all 15 Standard answers exceeded "at most about 800 words" | A10.9; reviewer 3's mechanism M4. Either make the size real or change the number |
| Nine of 16 answers to the older cases carry a Position block, and a tenth prints a line that the method was not run | Item 6 (P-1): when the method runs |
| Five audit-row failures rest on an act named in the action list as a text to pull ("the signed SB 68 as a page image") or relied on in the body, with no row | `SKILL.md` items 3 and 8, which predate this change. Say whether an act the action list tells the attorney to pull takes a row. A question for B-242(2) |
| T12 and T14: Rule 36, named inside the Rule 33.2 limit, has no row | `operating-rules.md` A3 item 3 carries the Rule 36 clause. Give the rule a row or reword the limit |

## Shortening

Not in this pull request (reviewer 3, section 4.5). After the law is corrected: about 6,200 words for `position-building.md` with every check kept in the file. A deeper cut waits for a paired run.
