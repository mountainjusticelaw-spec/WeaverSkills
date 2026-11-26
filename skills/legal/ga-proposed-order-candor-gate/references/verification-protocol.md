# Verification protocol

How the gate decides that an authority, a quotation or a record cite has been checked. The scripts enforce the mechanical parts. The reading parts are the reviewer's and the attorney's, and the ledger records that they happened.

## Closed world

A filing may cite only authority whose text was retrieved from a primary source during this run and recorded in the ledger. An authority that is only remembered, only summarized, or only cited by another document is outside the closed world and is held, however plausible it sounds.

Never invent, repair or "reconstruct" a citation, quotation or pinpoint. When a citation cannot be found, the finding is `AUTHORITY_NOT_FOUND`; the gate does not guess the case the drafter meant.

## Source tiers

Every ledger entry records where its text came from. The gate caps what each tier can verify.

| Tier | Meaning | Can verify existence, content, quotes? |
|---|---|---|
| `PRIMARY_OFFICIAL` | The court's, legislature's or official publisher's own copy, retrieved directly | Yes |
| `PRIMARY_VIA_CONNECTOR` | Primary text delivered through a research connector, not read from the official site | Yes, labelled "via connector, not direct" |
| `MIRROR` | A republisher of statute or rule text (for example a commons or community mirror) | No. Never counts as verified |
| `SECONDARY` | Treatise, blog, tracker, law-firm summary, news | No |
| `NONE` | Nothing retrieved | No |

A source's tier is a fact about the retrieval, recorded by the person who retrieved it. Do not upgrade it because the text looks right.

## Retrieval scopes

| Scope | Counts for "Says it" and quotations? |
|---|---|
| `full_opinion`, `statute_text`, `rule_text`, `constitution_text` | Yes |
| `passages` | Yes, with a review note: read the surrounding opinion to confirm the passage is the holding and not argument, dicta or a dissent |
| `summary`, `headnote` | No. A summary or headnote can show a case exists; it cannot show what it holds or says |

An AI-generated case summary is a summary, whoever produced it.

## The five checks

The columns are the same five checks used elsewhere in this repository's Georgia litigation skills: Exists, Says it, Still good, Controls here, Right version. Their full text is in the `ga-civil-litigation` skill's authority-checks reference. What the gate adds:

| Check | What the gate enforces in code | What stays with the reader |
|---|---|---|
| Exists | PASS only from a primary tier | Whether the cite points to the intended case |
| Says it | PASS only from retrieved text at a primary tier; summaries and headnotes cannot pass | Reading the opinion and deciding whether it supports the proposition. **The scripts cannot detect a real case cited for the opposite holding.** |
| Still good | PASS needs a `checked_on` date no later than the run date; checks older than 30 days at the run date draw a review note (the 30 days is this skill's own convention, not a rule) | Running the citator and reading the treatment |
| Controls here | The deciding court must be identified (from the citation or `controls.court`); an unidentified or contradictory court holds. A Court of Appeals decision is classified by the gate under Court of Appeals Rule 33.2 from facts read off the opinion; a physical-precedent-only decision must be marked as such in each full cite's own parenthetical or the gate holds. An unreported decision and a Rule 36 affirmance are held | Whether this court's decision controls on the posture and issue |
| Right version | A statute, rule or constitutional provision needs a statute-ledger row and a primary-tier source | Whether the version is the one in force on the operative date |

## Rule 33.2 in one paragraph

Verified 2026-11-25 against the Court of Appeals rules effective March 26, 2026, via connector, not direct. For a division or en banc decision on or after August 1, 2020, a published opinion is binding where a majority of the participating judges fully concur in rationale and judgment. Before that date, a published division opinion is binding only where all three judges fully concurred; any other published division opinion, and any portion with a judgment-only concurrence, a special concurrence that does not agree, or a dissent, is physical precedent only and is marked as such when cited. Before that date, where the Court sat en banc, an opinion or portion of one in which a majority of the participating judges fully concur is binding (this en banc clause was read on 2026-11-25 from a rules mirror, courtrules.net, and matches a law-firm article describing the pre-2020 rule; it was not read from the court's own text, so confirm it before relying on it). The gate cannot tell a division from the Court en banc by counting votes, so for a pre-August 2020 decision whose vote list does not have exactly three entries, the facts must say `en_banc` or the gate cannot classify it. An unreported decision is neither binding nor physical precedent. A Rule 36 affirmance without opinion has no precedential value. The rule text changes; confirm the version in force.

A reviewer's `FAIL` on "Controls here" is kept. Rule 33.2 says how much weight a Court of Appeals decision carries; it cannot see that the decision was reversed on the point, concerns a different posture, or does not reach the issue. The computed class can lower a reviewer's PASS but never raise a reviewer's FAIL.

## Quotations

Every quotation of six or more words must be attributed to an authority or a record cite. The gate checks:

1. The quoted words appear in the retrieved text of the authority they are attributed to. Typographic differences (curly quotes, dashes, line wraps) are normalized; anything else is `ALTERED` or `NOT_FOUND`.
2. Ellipses and brackets are honored, and each ellipsis segment is checked on its own. The omitted text between segments is not checked. A bracketed alteration is matched to the source words it replaced and listed in a review note; a bracket that swaps a word that can reverse meaning makes the quotation `ALTERED`. A bracket at the very end of a quotation has no following text to fix where it stops, so the gate reads it as open-ended: it looks at the next source words up to the clause boundary (five at most) and reports the span the bracket most plausibly replaced, so a bracket cannot hide a "not" just after the words it matches. The gate reads brackets by pattern, so whether an alteration is fair to the court's meaning is the attorney's call.
3. Changed words that can reverse meaning (for example `not`, `may`, `shall`, `only`, `any`) are reported.
4. The source is a primary tier and an opinion or statute text, not a summary.

Then the reader records who is speaking. A quotation that matches the opinion can still be a party's argument, a headnote, a dissent or dicta. The gate holds a dissent, party argument, headnote, syllabus or editorial quotation, asks the attorney to decide on a concurrence or dicta, and holds any quotation whose speaker is not recorded.

A quotation attributed to the record is checked against the record, not against an authority. Record text is not retrieved by this skill; the reviewer checks it and marks the record cite in the ledger.

Each checked quotation also reports the source pages (from star-page markers in the retrieved text) that hold it, so the reviewer can compare them with the pinpoint the document cites.

## Pinpoints

The gate does not check pinpoints. It lists every pinpoint the document cites for each authority (full, short and `Id.` cites) in a review note, and the reviewer confirms each against the opinion. A matching quotation page is a hint, not a check.

## Retrieval dates

A primary retrieval must carry a real `YYYY-MM-DD` date no later than the run date. A missing, invalid or future date holds the filing; a date more than 30 days before the run date draws a review note to retrieve again (the 30 days is this skill's own convention, not a rule).

## Inbound mode

When the document is an opposing party's or the court's proposed order, run the same gate. A proposed order that cites authority the gate cannot verify is the Shahid and Payne scenario from the other side. The gate does not decide what to file; its findings go to the attorney for an objection, a response or a call to chambers.

## HOLD conditions

The verdict is HOLD when any finding is a BLOCKER or OPEN:

- an authority has no ledger entry, no primary retrieval, or an unverified check;
- an authority was not found, does not say what the document says, has negative treatment, or does not control;
- a quotation is altered, not found, unattributed, unchecked, carries a result status the gate does not recognize, or is from a speaker that is not the court's holding;
- the court that decided a case is not identified, or the citation and the ledger name different courts;
- a primary retrieval has no valid retrieval date, or one after the run date;
- a Court of Appeals decision was cited without Rule 33.2 facts, or is physical precedent cited unmarked, unreported, or a Rule 36 affirmance;
- a blocking extraction warning is unacknowledged;
- the ledger or the quotation results were prepared against different document text or a different set of quotations, or the results carry no digest of the quotations they checked;
- the venue is unknown, its circuit-orders row is not verified, the court or judge is not named, or whether an AI order applies is undetermined;
- the extractor found no legal authority at all (record cites and quotations do not count) and nobody acknowledged that.

REVIEW findings do not hold the filing. They record caveats such as passages-only retrieval, statute text currency, unchecked record cites, unchecked pinpoints, bracketed alterations, an old retrieval and short cites to a physical-precedent decision.

## Research Standards v1.3 crosswalk

The attorney's Research Standards v1.3 (kept with the `ga-research-standards` skill) names statuses, a stamp, a completion block and escalation triggers. This gate adopts them as conversation output rules. Where the two differ, the stricter rule governs: a status may come out lower than the standard allows and never higher. Nothing in this section changes a script, a finding code or a verdict. The standard says "George" where this skill says "the attorney".

| Standard status | This gate |
|---|---|
| VERIFIED | Never stated. The gate never clears a citation, and text read through a connector is LEAD, "via connector, not direct" |
| LEAD, UNVERIFIED | The default status. Any check at a non-primary tier, a `summary` or `headnote` scope, an `UNVERIFIED` check, any text delivered by a connector, and an authority whose text came from a primary official source with every check passed (the gate never clears a citation, so that case is LEAD too) |
| CHECK CURRENCY | The statute-currency review note `STATUTE_CURRENCY` (the 2025-session limit), and for a court rule or constitutional provision the rule-version review note `RULE_VERSION_CHECK` |
| REPEALED | Report as a failed check (Still good for a case, Right version for a statute), with the successor if known |
| AUTHORITY NOT FOUND | The finding `AUTHORITY_NOT_FOUND` is the same finding. Write "AUTHORITY NOT FOUND" in the conversation; the script token is unchanged |
| (no counterpart) | `FAIL` stays `FAIL` for authority that was pulled and is wrong (misquoted, unsupportive, bad law) |

A source tier decides what a check may pass. The stamp's STATUS is capped lower: `PRIMARY_VIA_CONNECTOR` text can support a PASS on a check, and the authority is still stamped LEAD, because a connector's own good-law or treatment flag is not a citator run and the gate does not clear a citation. The standard's section 1.3 is a work order for where to open text, not a hierarchy of law.

The stamp's six fields map as follows.

| Field | Where it comes from |
|---|---|
| Citation and pinpoint | The document's own cite. Every pinpoint is listed in the `PINPOINTS_UNCHECKED` review note and stays unchecked until the reviewer checks it. The ledger and `says_it` are per authority: when one authority is cited for more than one distinct proposition, write one stamp line per proposition, record `says_it` `PASS` only if all are supported, and otherwise record `FAIL` or `UNVERIFIED` naming the proposition |
| Source actually opened | The ledger's `source_ref`, or "none: not retrieved" |
| Decision or effective date | `controls.rule33_2_facts.decision_date` for a Court of Appeals case, otherwise from the opinion; for a statute, the effective date and applicability clause, if known |
| Accessed | The ledger's `retrieved_on` |
| STATUS | The table above |
| Row ID | Always the literal "AM-row: none in this repo". The standard's AM-xxx IDs are not in this repository, and the gate never creates a row to fill the field. The ledger's authority key is shown beside the stamp as a label so the reader can find the entry; it is not a stamp field |

Every case also carries "Citator not run — attorney must check subsequent treatment." unless the ledger records the reviewer's own citator check with a `checked_on` date, and then the report says which cases and when.

Which law controls (the standard's section 1.1) and whose reading binds a Georgia trial court (section 1.2) are stated in the SKILL.md. The gate computes a class for Court of Appeals decisions only. A decision from a court that does not bind a Georgia trial court, cited as binding, is a finding for the attorney. The conflict rules and the federal-parallel Evidence Code exception are LEAD and are not applied as settled.

### COMPLETION block

Standard section 7: no report is called complete, done or final without this block, which goes at the end of the report as Output item 6.

```
COMPLETION
Materials produced: [n]   Opened and reviewed: [n] ([x]%)   Not reviewed: [list]
Authorities cited: VERIFIED 0 / LEAD [n] / CHECK CURRENCY [n] / AUTHORITY NOT FOUND [n]
Cases carrying "Citator not run": [n] of [n]
Deadlines stated: 0
Open items for the attorney: [list]
Items the attorney must personally confirm: [local orders, pending bills, citator checks]
```

- **Materials produced** counts the document text and each authority's retrieved text. **Opened and reviewed** counts what was actually opened and read, with the percentage. **Not reviewed** lists each unopened item by its identifier; a text that could not be opened is never summarized.
- **Authorities cited** counts each authority once, under the first line that applies: a `FAIL` or repealed authority (named in the open items and not in the three counts, even when it also carries a CHECK CURRENCY flag), then AUTHORITY NOT FOUND, then CHECK CURRENCY (a flag on a LEAD authority counts here, so the flag never double-counts), then LEAD. VERIFIED is 0 by construction. The three counts plus the named `FAIL` and repealed authorities equal the authorities cited.
- **Cases carrying "Citator not run"** is every case cited that has no dated citator check recorded in the ledger.
- **Deadlines stated** is 0, because the gate states no deadlines.
- **Items the attorney must personally confirm** include the venue's current AI order and the assigned judge's, any pending court certification, every citator check, every pinpoint, and statute currency past the 2025 session.
- A count that is zero because the work was not done is stated, never omitted.

## What the gate never does

It never clears a citation, never signs or fills in a court's certification, never decides what an order should say, and never reads an opinion for you. `ATTORNEY_REVIEW_READY` means no mechanical check failed or was left open.
