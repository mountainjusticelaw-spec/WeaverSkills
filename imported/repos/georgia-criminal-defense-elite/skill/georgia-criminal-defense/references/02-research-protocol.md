# 02 — Research & Issue-Discovery Protocol

This module is how the skill finds what it does not already know, and how it proves what it says.

## 1. Source hierarchy (Georgia criminal)

| Rank | Source | Binding? |
|---|---|---|
| 1 | U.S. Constitution; U.S. Supreme Court | Binding on federal questions |
| 2 | Georgia Constitution (1983); Supreme Court of Georgia | Binding |
| 3 | O.C.G.A. as enacted by the Act in force on the relevant date; Georgia Laws (session laws) for effective dates and applicability clauses | Binding |
| 4 | Court of Appeals of Georgia — **whole-court/physical-precedent rules**: an opinion is binding precedent only if fully concurred in by all panel judges; a "physical precedent only" opinion is persuasive (Ga. Ct. App. R. 33.2) [K — confirm rule number] | Binding/persuasive |
| 5 | Uniform Superior / State / Magistrate / Juvenile Court Rules; local rules and standing orders | Binding in that court |
| 6 | Eleventh Circuit, other federal courts | Persuasive on Georgia law; binding only as to federal habeas |
| 7 | Attorney General opinions, bench cards (Judicial Council/AOC), Council of Superior Court Judges materials, GACDL/PAC materials | Persuasive / practice guidance |
| 8 | Practitioner blogs, AI summaries, prior AI audits | **Leads only — never authority** |

Caution on the 2013 Evidence Code: pre-2013 evidence cases are reliable only where the new provision tracks the old one; where the provision is modeled on the Federal Rules, Georgia courts look to Eleventh Circuit/federal case law as of Jan. 1, 2013 (see § 24-1-2 and SCOGA cases applying that principle) [K].

## 2. Verification steps for every proposition

1. **Find primary text.** Statute: current O.C.G.A. section + the Act that last amended it (legis.ga.gov). Case: the opinion itself (gasupreme.us, gaappeals.gov, courtlistener.com, Justia), not a summary.
2. **Date-lock.** Which version applies? Offense date for substantive law/punishment; current law for procedure unless the Act says otherwise. Read the Act's final sections (effective date; "applies to offenses committed on or after"; "applies to sentences entered on or after").
3. **Treatment check (Shepard's/KeyCite equivalent).** In a citator if available. If not: search the case name + "overruled" / "disapproved" / "abrogated" / "superseded by statute"; read the Justia annotation for the section; search later SCOGA opinions citing it. Report any negative treatment explicitly.
4. **Pinpoint.** Quote the controlling sentence; give the reporter page if seen. If not seen, say "pin cite unverified."
5. **Tag** `[V]/[A]/[K]/[U]` and record in `00-authority-ledger.md` with date and URL.

## 3. Issue-discovery searches (to find issues the engine misses)

Run these for each charge, each piece of evidence, and each procedural event. Search the legal question only — never client names or identifying facts.

1. **Statute annotations sweep**: open the Justia annotated page for every charged section and every procedural section touched (arrest, search, bond, discovery, sentencing). Read "Judicial Decisions" headings for defenses and reversals.
2. **Reversal mining**: `"[O.C.G.A. section]" reversed` / `"[offense]" "insufficient evidence" Georgia Court of Appeals` / `"[offense]" "merged" Georgia` limited to the last 5 years.
3. **Element-by-element**: for each element, search `"[element phrase]" "[O.C.G.A. §]" Georgia` to find definitional cases.
4. **Evidence-type**: `"[evidence type, e.g., Cellebrite / geofence / Intoxilyzer 9000 / forensic interview]" Georgia Court of Appeals [year]`.
5. **New law**: legis.ga.gov search for the Code section → check every bill in the current and prior session; read "Status" and enrolled text.
6. **Recent appellate opinions**: SCOGA and COA opinion lists for the last 6 months; scan criminal headnotes.
7. **Federal overlay**: U.S. Supreme Court criminal decisions from the last two Terms (confrontation, Fourth Amendment, Second Amendment, sentencing).
8. **Constitutional add-ons**: for every federal claim, ask whether the Georgia Constitution gives more (e.g., Art. I, § I, ¶ XVI compelled acts; ¶ XIII) — plead both separately.
9. **Local practice**: standing orders, calendaring orders, judicial emergency orders (tolling!) for the specific county — obtain from the clerk or court website; never assume.

## 4. Research memo format

```
QUESTION:
SHORT ANSWER: (with confidence: high / medium / low)
RULE: (tagged cites, quotes)
APPLICATION: (facts by layer, with record cites)
STATE'S BEST RESPONSE:
ADVERSE AUTHORITY: (and how to distinguish)
OPEN ITEMS: (what would change the answer)
VERIFICATION: (each cite → tag, source URL, date checked)
```

## 5. Red flags that require stopping

- Any rule you "remember" but cannot find text for → `[U]`; do not draft around it.
- A COA case with a dissent or "physical precedent only" designation offered as binding.
- A rule summarized by a law-firm blog with no statute or case cite.
- A legislative summary describing a bill that you have not confirmed was signed (check Governor's signing list / Act number).
- A date computed without the county's terms of court or holiday/emergency orders.

## 6. Keeping the skill current (update protocol)

1. After each session that verifies or corrects a rule, add a ledger row: proposition | tag | source | date | module affected.
2. Each July 1 (most Georgia Acts' effective date): review the session's criminal-justice Acts (bond, sentencing, evidence, DUI, probation, juvenile, record restriction) and update modules.
3. Quarterly: scan SCOGA criminal opinions and COA reversals; update modules and the engine's prompts.
4. Never delete a superseded rule silently — strike it and note the change and date (pending cases may still be governed by the old rule).
