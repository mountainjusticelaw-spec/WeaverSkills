---
name: ga-statute-authority-ledger
description: Use before citing any Georgia statute in criminal-defense work on DUI and implied consent, ALS hearings, arrest, bail, suppression, pretrial motions, speedy trial, discovery or other-acts evidence. Pulls statute text only from a checked ledger of O.C.G.A. sections (pinned excerpts, each sealed with a hash), puts a LAW AS OF line on every output, checks each citation and quotation against the ledger, and refuses to cite a section the ledger marks as LEAD, missing or stale. It never says a section is in force and does not cover case law.
compatibility: Python 3.10+ standard library only; no network access. Run the commands from this skill's folder.
---

# GA Statute Authority Ledger

## Purpose

Give a Georgia criminal-defense attorney statute text that can be traced. Each ledger row is one O.C.G.A. section: the passages as retrieved, where they came from, when they were read, a hash of each passage, and a status that says how far the row can be trusted. An agent drafting under this skill may cite only what the ledger holds, and every output states the date its law is current as of.

The ledger is a slice, not the Code. It holds 21 sections for the DUI and implied-consent chain and the arrest-to-trial chain (see "What the ledger holds"). It is built so more sections can be added the same way, and so a stronger source can replace a weaker one without changing any draft's citations.

## When to use

- Drafting or checking any Georgia criminal-defense document that cites a statute in the sections below: motions, ALS hearing requests, letters to clients, hearing outlines, research notes.
- Before quoting a statute: confirm the quotation is verbatim and pinned.
- When another skill or agent needs statute text and must not rely on memory.

## When not to use

- Case law, Uniform Court Rules, or any authority that is not a statute section. The ledger holds none of it; use the research tools for those and say so in the output.
- Computing a deadline. Use the deadline skill for that; this skill only supplies the statute text its rule rests on.
- Deciding which version of a statute governs an offense or filing. That is the attorney's call (see Method step 6).
- Civil, domestic, or appellate statutes. The ledger has no rows for them yet.

## Inputs required

- The draft or question, with the Code sections it needs. If a section is not in the ledger, say so; do not fill it from memory.
- The offense date or procedural date, when the answer depends on which version of a statute applies. If it is missing, ask for it.

## Method

All commands run from this skill's folder as `python3 -B scripts/ledger_check.py COMMAND`. Add `--today YYYY-MM-DD` before the command only when testing. The command reference is in [references/ledger-format.md](references/ledger-format.md).

1. **Banner.** Run `banner` for the sections the output will use (or none, for all rows). Put its single `LAW AS OF` line at the top of the output, unchanged. Do not shorten it and do not turn it into "current law".
2. **Pull text.** Run `render SECTION` and quote only from what it prints. Read the row's `notes` line before using the row: it holds the cautions specific to that section (for example, a section whose text has no standing language, or a cross-reference that does not match the retrieved subparagraphs), and the output must carry any that bear on the point. Cite the excerpt's own pin, for example `O.C.G.A. § 40-5-67.1(g)(1)`. If a section is held only in part, say that the ledger holds only the pinned passages.
3. **Check quotations.** For every quotation, run `quote-check SECTION --pin PIN --text "..."`. A quotation that is not a contiguous part of a ledger excerpt is not used. No ellipses inside a quotation; quote each passage separately. If `render` or `quote-check` refuses to run because a quotation is unsealed or no longer matches its seal, quote nothing from that ledger: report the row it names to the attorney, who decides whether to reseal.
4. **Check citations.** Save the draft to a file and run `cite-check FILE`. Fix every FAIL (section missing, LEAD, stale, no excerpt for the pin, or UNREAD). Resolve every WARN by citing the excerpt's own pin. Write each citation as `O.C.G.A. § N-N-N(pin)` with its own section symbol: the checker does not read the word "Section", a number with no symbol, or the far end of a range or list (`(a)-(c)`, `(a), (b)`, `(a) (b)`, `through`, a hyphen with or without spaces between two sections), and reports such a number or span as UNREAD rather than passing it. Cite each subsection on its own. Write a pin with no space between its groups, `(a)(1)`: a group after a space or at the start of the next line, as in `(a) (b)`, is reported UNREAD and is never read as part of the pin, and a blank line ends a citation. A short parenthetical right after a citation is read as a pin or as such a group.
5. **LEADs.** A LEAD row is a pointer that a section matters, not authority. Never cite it. List each LEAD the output touches under a heading such as "Sections to read before relying on this", with its reason from `render`.
6. **Which version applies.** The ledger gives the text as last read, not the text in force on any particular date. When the offense date or the procedural date could change the answer, say so and leave the choice to the attorney. Do not apply a later amendment to an earlier offense, or the reverse, on your own.
7. **Never say "in force".** Say what the ledger text is and where it came from: "The ledger's text of § 40-6-392, read on 2026-11-25 from a mirror of the State's volume, says...". Only a row marked VERIFIED, with a complete later-act check and an in-force date, may carry a stronger statement, and none does today.
8. **Case law and rules.** Where a point needs a case, a court rule or a standing doctrine (for example, standing to move to suppress), say that the ledger does not cover it and mark the point for research.
9. **Adding or upgrading a row.** Follow the steps in the reference: retrieve, write the row, verify against the saved page, seal, validate. Never edit a quotation without resealing it on purpose.

## Output

- A `LAW AS OF` line at the top, copied from `banner`.
- The statute text or analysis, with every statute citation pinned and every quotation checked.
- A short "Not in the ledger" list: sections cited by the user that the ledger lacks or holds only as a LEAD, case law and rules the point needs, and any applicability question left to the attorney.
- The result of `cite-check` (clean, or what was fixed), stated in one line.

## Quality bar

- Every statute citation in the output resolves to a ledger excerpt with the same pin, or is listed under "Not in the ledger".
- No quotation differs from the ledger text.
- No LEAD, missing or stale section is cited as authority.
- The banner is present and unchanged.
- The output never says a section is "in force", "current", or "good law" without the qualification in step 7.
- Applicability questions are named and left open, not silently decided.

## Known limitations

- **Slice only.** 21 sections; nothing outside the DUI and arrest-to-trial chains.
- **Nothing is VERIFIED.** All 11 retrieved rows came from a mirror (Georgia Commons) through a connector, not from the State's own file. The mirror's edition, hash and "current through" claims are its own and were not checked. The network policy of the session that built the ledger blocked the State's host.
- **Excerpts, not whole sections.** Nine of the 11 retrieved rows hold selected passages only; 17-7-110 and 24-4-404 are marked `full`. A pinned excerpt does not show what the rest of the section says.
- **Mixed editions.** Editions differ by title, and the mirror's currency claim does not show that a given section's text is the latest.
- **Later-act check is partial.** Each row records the acts that are known to have touched it, and the check is marked partial everywhere. Amendments after a row's edition may be missing.
- **2026 gap.** Ten sections are LEAD stubs because 2026 Acts are reported to have touched them (arrest, bail, sentencing, discovery, pretrial and traffic provisions) and their text was not read. Whether 40-5-55, 40-5-67.1 or 40-6-391 and 40-6-392 changed in 2026 is unknown.
- **No case law and no court rules.** Standing, burdens and constructions come from cases, which the ledger does not hold.
- **Sentence pins are manual counts** of the retrieved text, not part of the statute.
- **Checker limits.** `cite-check` reads only the forms listed in the reference; anything else shaped like a section number fails as UNREAD. It cannot see a wrong proposition under a right pin, or a statute described without its number, so a human read is still needed.
- **Not evaluated.** The package has unit tests for the checker, and the evaluation cases are written, but no behavioural run has been recorded, so the status stays at structurally checked.

## What the ledger holds

| Chain | Retrieved (mirror text, pinned excerpts) | LEAD (not citable) |
|---|---|---|
| DUI and implied consent | 40-6-391, 40-6-392, 40-5-55, 40-5-67.1 (includes the ALS hearing request and the 45-day permit) | 40-6-395 |
| Arrest and bail | 17-4-20, 17-6-1 | 17-4-40, 17-4-41, 17-6-15, 17-6-73 |
| Suppression, pretrial, speedy trial | 17-5-30, 17-7-110, 17-7-170 | 17-7-70.1 |
| Discovery and evidence | 17-16-4, 24-4-404 | 17-16-2, 17-16-20 |
| Sentencing | none | 17-10-3.2, 17-10-21 |

`render` with no section prints the live index; it is the source of truth if this table and the ledger ever disagree.

## Platform notes

- The checker is plain Python and works the same from any agent platform that can run a shell command.
- The ledger's `export` command writes one authority record per excerpt in the shape the firm's criminal-defense authority tooling reads. LEAD rows export as untrusted records. The export is a snapshot to load by hand, not a synchronized copy.
