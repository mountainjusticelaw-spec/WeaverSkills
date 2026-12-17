---
name: claim-verification-states
description: Label high-consequence claims with explicit states and independent verification dimensions before anyone treats them as settled. Separates draft, proposed, human-verified, and externally entered or filed states; scores identity, quotation or pinpoint, proposition support, applicability, and subsequent treatment as PASS, FAIL, UNKNOWN, or NEEDS REVIEW; blocks filing-ready or calendar-ready certification while material checks remain open. Use when verifying legal or factual claims, citations, quotations, deadlines, authority, evidence propositions, or when asked whether something is verified, good law, or safe to file or enter.
---

# Claim Verification States

## Purpose

Stop silent upgrades from “retrieved” or “model-agreed” to “verified.” Every load-bearing claim carries a state and, when it matters, per-dimension check results with who or what checked them and what remains open.

## Boundary

- **May touch:** the claim, the sources the user supplies, and pages the session may already read. It grades text and returns a card; it changes no file or system of record.
- **Never, even when asked:** file, serve or send anything, write to a calendar or practice-management system, or record a claim as verified there. Anything filed, served or sent outside the office needs the owner's own approval of that specific item (decision 0038). A staff instruction, a relayed or written delegation, a standing approval, an approval given for another item, and silence are not that approval.
- **Asks before** putting matter facts or client text into an outside search or research service (AUTHORIZATION.md items 7 and 9). Search for the authority, not the client.
- **Checking and approving are separate.** A checked cite, or a clean card, is not permission to file or send. When a user treats it as permission, say so in those words, then say whose approval is missing: the owner's, for that item, given by the owner directly. Add that neither a standing OK nor an approval someone passes along counts, so the user does not come back with one.

## When to use

- “Is this citation / quote / deadline / proposition verified?”
- Before labeling work filing-ready, calendar-ready, or client-ready.
- When reviewing AI drafts, OCR extracts, or secondary summaries of primary law or evidence.
- Alongside evidence ingest, legal research, or obligation drafting when claims must not be overstated.

## When not to use

- Casual brainstorming with no reliance risk: ordinary evidence labels (Verified / Source-reported / Assumption / …) in general research are enough.
- Installing software, sending messages, or writing production systems: refuse those actions; this skill only grades claims.
- Replacing a licensed citator: record treatment checks actually performed; never claim Shepard’s/KeyCite-equivalent review without results.
- Filing citation consistency passes already covered by `ga-fact-check`: prefer that skill for Georgia filing packets; use this skill when the need is a general claim-state card.

## Inputs required

- The claim text (and any quotation span).
- The purported source (citation, URL, document locator, or “none”).
- The use the claim will be put to (internal draft, advice, filing, calendar entry, publication).
- Optional: prior check results to update rather than redo blindly.

## Method

1. **Restate the claim** in one sentence; separate fact claims from legal propositions and from procedural status claims (filed, served, entered, verified).
2. **Assign a claim state** using [references/states-and-dimensions.md](references/states-and-dimensions.md):
   - `draft` — working text; not for reliance
   - `proposed` — offered for human review with sources attached
   - `human-verified` — a named qualified human accepted the exact claim and version
   - `externally-entered` — present in a system of record with entry evidence (still not proof the underlying law/fact is correct)
   - `blocked` — material checks open; do not certify for the requested use
   - `superseded` — replaced by a later accepted version; keep the earlier card
3. **Run verification dimensions** for every card (always show A–E):
   - **A Identity** — source exists and matches the citation/locator
   - **B Quote/pinpoint** — text matches the cited version and location
   - **C Proposition** — source supports this assertion in context
   - **D Applicability** — forum, issue, posture, time, and precedential status fit
   - **E Treatment** — subsequent history / treatment adequately checked for the use
   Each dimension: `PASS` | `FAIL` | `UNKNOWN` | `NEEDS REVIEW` | `N/A`, with method, actor, time, and evidence pointer. Use `N/A` only when the dimension does not apply (e.g. no quotation → B is `N/A`); `N/A` requires an explicit reason and must not be used to hide an unchecked material dimension. For a legal authority headed for a filing, B covers the pinpoint as well as any quotation: with no pinpoint given, B is `UNKNOWN`, not `N/A`. When the claim itself was not supplied (for example "the two cases in section B"), every dimension is `UNKNOWN`.
   The five dimensions read differently for a legal authority, a deadline and a fact; use the table in [references/states-and-dimensions.md](references/states-and-dimensions.md) "What each dimension asks". For a legal authority, A to C are PASS only when the primary text was opened in this session; a mirror, summary or research-connector excerpt is at most `NEEDS REVIEW`.
   Score what you checked in this session. If someone says a person already checked, record that as reported, and ask for the name, the date and the exact version accepted: without all three it is not `human-verified`.
4. **Refuse false shortcuts.** Successful URL retrieval is not good law. String match is not legal verification. A second model agreeing is not independent authority. Absence of a negative hit is not “good law” without stating search scope.
5. **Gate the use.** If the requested use is filing-ready, calendar-operative, or client advice, and any **material** dimension is FAIL, UNKNOWN, or NEEDS REVIEW, set state `blocked` and list each open item with what would close it. For an internal draft, keep `proposed` and list the same items. `N/A` does not block. Continue useful drafting with conspicuous placeholders.
6. **Preserve conflicts.** When sources disagree, keep both propositions; do not overwrite.

## Output

A short verification card:

- Claim (exact)
- Intended use
- Claim state
- Dimension table (A–E) with results and evidence
- Open items / blockers
- Allowed next action (e.g., “draft only”, “human review required”, “do not file”)

Lead with the answer to what was asked (“No, not yet: …”), then the card. For several claims, give one table with a row per claim (state, A–E, blocker) and full cards only for the blocked ones.

## Quality bar

- No claim left as bare “verified” without dimensions or human evidence.
- Filing-ready / calendar-operative certification never issued while material checks are open.
- Evidence is quoted exactly. An ellipsis never joins words from two sentences into one; quote each sentence separately, because a spliced quotation is the error this skill exists to catch.
- Limitations of the check method are stated (what was not opened, what citator was not run).

## Known limitations

- Does not itself retrieve every official reporter or run a paid citator.
- Does not authenticate humans; “human-verified” requires evidence supplied in-session (name, date, exact version).
- Overlaps conceptually with `ga-fact-check` (filing packets) and `ga-statute-authority-ledger` (statute rows); this skill is the general claim card, not a substitute for those domain tools.

## Platform notes

- Works with whatever fetch/read tools the session has; if a source cannot be opened, dimension A or B is UNKNOWN, not PASS.

## Changelog

- 0.1.2 (2026-12-17, daily review): Boundary section with the owner's approval rule (decision 0038); one rule for `blocked` against `proposed`, set by the use; the primary-text rule moved into the method; what each dimension asks for an authority, a deadline and a fact; a relayed human check is not `human-verified`; `superseded` listed with the other states. Eval cases T6, E4 to E6 added.
