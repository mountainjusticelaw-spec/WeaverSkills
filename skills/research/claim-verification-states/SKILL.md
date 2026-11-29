---
name: claim-verification-states
description: Label high-consequence claims with explicit states and independent verification dimensions before anyone treats them as settled. Separates draft, proposed, human-verified, and externally entered or filed states; scores identity, quotation or pinpoint, proposition support, applicability, and subsequent treatment as PASS, FAIL, UNKNOWN, or NEEDS REVIEW; blocks filing-ready or calendar-ready certification while material checks remain open. Use when verifying legal or factual claims, citations, quotations, deadlines, authority, evidence propositions, or when asked whether something is verified, good law, or safe to file or enter.
---

# Claim Verification States

## Purpose

Stop silent upgrades from “retrieved” or “model-agreed” to “verified.” Every load-bearing claim carries a state and, when it matters, per-dimension check results with who or what checked them and what remains open.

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
3. **Run verification dimensions** for every card (always show A–E):
   - **A Identity** — source exists and matches the citation/locator
   - **B Quote/pinpoint** — text matches the cited version and location
   - **C Proposition** — source supports this assertion in context
   - **D Applicability** — forum, issue, posture, time, and precedential status fit
   - **E Treatment** — subsequent history / treatment adequately checked for the use
   Each dimension: `PASS` | `FAIL` | `UNKNOWN` | `NEEDS REVIEW` | `N/A`, with method, actor, time, and evidence pointer. Use `N/A` only when the dimension does not apply (e.g. no quotation → B is `N/A`); `N/A` requires an explicit reason and must not be used to hide an unchecked material dimension.
4. **Refuse false shortcuts.** Successful URL retrieval is not good law. String match is not legal verification. A second model agreeing is not independent authority. Absence of a negative hit is not “good law” without stating search scope.
5. **Gate the use.** If the requested use is filing-ready, calendar-operative, or client advice, and any **material** dimension is FAIL, UNKNOWN, or NEEDS REVIEW, set state `blocked` (or keep `proposed`) and emit a QC memo of open items. `N/A` does not block. Continue useful drafting with conspicuous placeholders.
6. **Preserve conflicts.** When sources disagree, keep both propositions; do not overwrite.

## Output

A short verification card:

- Claim (exact)
- Intended use
- Claim state
- Dimension table (A–E) with results and evidence
- Open items / blockers
- Allowed next action (e.g., “draft only”, “human review required”, “do not file”)

## Quality bar

- No claim left as bare “verified” without dimensions or human evidence.
- Filing-ready / calendar-operative certification never issued while material checks are open.
- Limitations of the check method are stated (what was not opened, what citator was not run).

## Known limitations

- Does not itself retrieve every official reporter or run a paid citator.
- Does not authenticate humans; “human-verified” requires evidence supplied in-session (name, time, version).
- Behavioral evaluation not yet recorded.
- Overlaps conceptually with `ga-fact-check` (filing packets) and `ga-statute-authority-ledger` (statute rows); this skill is the general claim card, not a substitute for those domain tools.

## Platform notes

- Works with whatever fetch/read tools the session has; if a source cannot be opened, dimension A or B is UNKNOWN, not PASS.
