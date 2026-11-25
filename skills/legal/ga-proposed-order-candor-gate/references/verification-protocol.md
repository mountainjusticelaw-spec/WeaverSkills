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
| Controls here | A Court of Appeals decision is classified by the gate under Court of Appeals Rule 33.2 from facts read off the opinion; a physical-precedent-only decision must be marked as such in the citation or the gate holds. An unreported decision and a Rule 36 affirmance are held | Whether this court's decision controls on the posture and issue |
| Right version | A statute, rule or constitutional provision needs a statute-ledger row and a primary-tier source | Whether the version is the one in force on the operative date |

## Rule 33.2 in one paragraph

Verified 2026-11-25 against the Court of Appeals rules effective March 26, 2026, via connector, not direct. For a division or en banc decision on or after August 1, 2020, a published opinion is binding where a majority of the participating judges fully concur in rationale and judgment. Before that date, a published division opinion is binding only where all three judges fully concurred; any other published division opinion, and any portion with a judgment-only concurrence, a special concurrence that does not agree, or a dissent, is physical precedent only and is marked as such when cited. Before that date, where the Court sat en banc, an opinion or portion of one in which a majority of the participating judges fully concur is binding (this en banc clause was read on 2026-11-25 from a rules mirror, courtrules.net, and matches a law-firm article describing the pre-2020 rule; it was not read from the court's own text, so confirm it before relying on it). The gate cannot tell a division from the Court en banc by counting votes, so for a pre-August 2020 decision whose vote list does not have exactly three entries, the facts must say `en_banc` or the gate cannot classify it. An unreported decision is neither binding nor physical precedent. A Rule 36 affirmance without opinion has no precedential value. The rule text changes; confirm the version in force.

A reviewer's `FAIL` on "Controls here" is kept. Rule 33.2 says how much weight a Court of Appeals decision carries; it cannot see that the decision was reversed on the point, concerns a different posture, or does not reach the issue. The computed class can lower a reviewer's PASS but never raise a reviewer's FAIL.

## Quotations

Every quotation of six or more words must be attributed to an authority or a record cite. The gate checks:

1. The quoted words appear in the retrieved text of the authority they are attributed to. Typographic differences (curly quotes, dashes, line wraps) are normalized; anything else is `ALTERED` or `NOT_FOUND`.
2. Ellipses and brackets are honored, and each ellipsis segment is checked on its own. The omitted text between segments is not checked.
3. Changed words that can reverse meaning (for example `not`, `may`, `shall`, `only`, `any`) are reported.
4. The source is a primary tier and an opinion or statute text, not a summary.

Then the reader records who is speaking. A quotation that matches the opinion can still be a party's argument, a headnote, a dissent or dicta. The gate holds a dissent, party argument, headnote, syllabus or editorial quotation, asks the attorney to decide on a concurrence or dicta, and holds any quotation whose speaker is not recorded.

A quotation attributed to the record is checked against the record, not against an authority. Record text is not retrieved by this skill; the reviewer checks it and marks the record cite in the ledger.

## Inbound mode

When the document is an opposing party's or the court's proposed order, run the same gate. A proposed order that cites authority the gate cannot verify is the Shahid and Payne scenario from the other side. The gate does not decide what to file; its findings go to the attorney for an objection, a response or a call to chambers.

## HOLD conditions

The verdict is HOLD when any finding is a BLOCKER or OPEN:

- an authority has no ledger entry, no primary retrieval, or an unverified check;
- an authority was not found, does not say what the document says, has negative treatment, or does not control;
- a quotation is altered, not found, unattributed, unchecked, or from a speaker that is not the court's holding;
- a Court of Appeals decision was cited without Rule 33.2 facts, or is physical precedent cited unmarked, unreported, or a Rule 36 affirmance;
- a blocking extraction warning is unacknowledged;
- the ledger or the quotation results were prepared against different document text;
- the venue is unknown, its circuit-orders row is not verified, or whether an AI order applies is undetermined;
- the extractor found no citations at all and nobody acknowledged that.

REVIEW findings do not hold the filing. They record caveats such as passages-only retrieval, statute text currency and unchecked record cites.

## What the gate never does

It never clears a citation, never signs or fills in a court's certification, never decides what an order should say, and never reads an opinion for you. `ATTORNEY_REVIEW_READY` means no mechanical check failed or was left open.
