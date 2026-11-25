# Ledger format and maintenance

How the ledger is built, what each field proves, and how to add or upgrade a row. Everything here is enforced by `scripts/ledger_check.py validate`; a row that breaks a rule does not pass.

## Layout

```
ledger/
  sources.json          the source registry: which URLs may support which status
  sections/<section>.json   one file per Code section, for example 40-5-67.1.json
scripts/ledger_check.py    the checker (Python 3.10+, standard library, no network)
tests/test_ledger_check.py its unit tests
```

The file name must equal the `section` field. A section is written as it is cited, with no `O.C.G.A.` prefix.

## Status: what a row may claim

| Status | trust_tier | source_tier | Citable | What it means |
|---|---|---|---|---|
| `VERIFIED` | verified | official | yes | The text was read from the State's own published file, and the later-act check is complete. |
| `CONFIRMED-CHECK` | candidate | mirror | yes, with the stated limits | The text came from the Georgia Commons mirror. The mirror's own claims (edition, hash, "current through") are not checked against the State's file. |
| `LEAD` | lead | lead | never | A pointer that the section matters. The ledger holds no statute text for it. |

A row cannot carry a stronger status than its source supports. The checker rejects a status whose tiers do not match, and it rejects a retrieved row whose URL is not under a prefix registered for its tier in `sources.json`.

## Fields

Every row needs: `section`, `citation` (exactly `O.C.G.A. § <section>`), `title_as_reported`, `status`, `trust_tier`, `source_tier`, `later_acts`, `later_acts_check`, `in_force_as_of`, `retrieved_on`, `via`, `modules`, `revalidate_by`, `text_scope`, `notes`, `excerpts`. Unknown fields are errors.

| Field | Rule |
|---|---|
| `retrieved_on` | The date the text was last read, `YYYY-MM-DD`. This is the "law as of" date unless the row is VERIFIED. |
| `revalidate_by` | Not earlier than `retrieved_on`. A row past this date is STALE: the banner says so and `cite-check` fails any citation to it. |
| `later_acts` | Acts known to have touched the section. Each needs an `act` name and an `effective` date, or an `effective_note` when the date was not read. On a retrieved row every later act must have `reflected_in_text: true`; an act whose effect is not confirmed in the text forces the row to `LEAD`. |
| `later_acts_check` | `partial` (some later acts may be missing) or `complete` (every act since the edition was checked against its own text). |
| `in_force_as_of` | Null unless the row is VERIFIED and the check is `complete`. A mirror row can never claim a section is in force on a date. |
| `text_scope` | `none` (LEAD), `excerpts` (passages only) or `full` (the whole section is held, quoted in full). |
| `modules` | Which slice the row serves, for example `dui`, `als`, `evidence`. |
| `applies_by` | Optional: `offense_date`, `procedural_date` or `per_act_clause`. Left unset, the export defaults to `per_act_clause`, which makes the firm's authority lookup stop until a person decides. |

A retrieved row also needs `source_url`, `official_page_url`, `source_file`, `source_edition`, `current_through` and `history_last_act`. A mirror row needs `mirror_merge_action` and a 12-character `mirror_file_sha256_prefix`. A VERIFIED row needs `official_read` with `method`, `read_on` and `pdf_sha256` (64 hex characters): the proof that the official file's bytes were read.

A LEAD row needs `lead_reason` and `lead_source` (`name`, `url`, `read_via`), has `text_scope` `none`, and has no excerpts.

## Excerpts

An excerpt is one quoted passage with the proposition it supports:

```json
{ "pin": "(g)(3)", "proposition": "What the passage establishes, in one sentence.",
  "quote": "The passage exactly as retrieved.", "quote_sha256": "..." }
```

- **Pins are unique within a row.** Use the subsection path, for example `(b)(2)` or `(f)(1)`. When one subsection holds several passages, add the sentence count: `(f)(1) sentence 1`, `(f)(1) sentence 2`. Sentence counts are the maintainer's own count of the retrieved text and are checked once against the capture; they are not part of the statute.
- **No ellipsis.** A quotation with `...` or `…` is rejected. Record each passage as its own excerpt.
- **`quote_sha256`** is the SHA-256 of the normalized quote (Unicode NFC, curly quotation marks made straight, the mirror's doubled apostrophe `''` made a double quotation mark, whitespace collapsed, ends trimmed). `seal` writes it. `validate` fails if the quote no longer matches its hash, so a quotation cannot change without a visible, deliberate reseal. `render`, `quote-check` and `export` use quoted text, so they refuse to run (exit 2) while any excerpt is unsealed or no longer matches its hash, and say which row. `banner`, `cite-check`, `validate` and `seal` do not use quoted text and still run.

## Adding or upgrading a row

1. **Retrieve** the section text. Save the page exactly as returned to a scratch file outside the package.
2. **Write the row** with the passages that carry the points a draft will cite. Quote exactly; do not tidy.
3. **Verify the capture:** `python3 scripts/ledger_check.py verify-capture <section> <saved page>`. Every excerpt must be found verbatim. This proves the quotation matches the page that was saved. It does not prove the page matches the State's text.
4. **Seal:** `python3 scripts/ledger_check.py seal`. Sealing refuses to overwrite a hash that no longer matches; changing a quotation on purpose needs `seal --reseal <section>`.
5. **Validate:** `python3 scripts/ledger_check.py validate`. Fix every error. Read every warning.
6. Set `retrieved_on` to the day you read the text and `revalidate_by` to the next date the section must be re-read (the end of the next legislative session at the latest).

### Upgrading CONFIRMED-CHECK to VERIFIED

All of these are needed; none can be inferred.

1. Read the State's volume itself (the file named in `official_page_url`), not a connector's extract of it. Record `official_read.method`, `official_read.read_on` and the file's SHA-256.
2. Confirm the edition printed on the page and update `source_edition`.
3. Check every act since that edition against the Act's own effective-date and applicability sections, add each to `later_acts` with `reflected_in_text`, and only then set `later_acts_check` to `complete`.
4. Set `in_force_as_of` to the date that check covers. It cannot be later than the day of the check: `validate` rejects an `in_force_as_of`, `retrieved_on` or `official_read.read_on` that is later than today.
5. Change `status`, `trust_tier` and `source_tier`; register the URL prefix for any new source in `sources.json` first.

### Handling a LEAD

A LEAD is a reason to read a section, not authority. Replace it with a retrieved row only after reading the section's text. Keep the lead's act in `later_acts` with the effective date.

## Commands

All commands take the global options `--ledger DIR` and `--today YYYY-MM-DD` before the subcommand. Exit status: 0 clean, 1 findings, 2 input or usage error (an unreadable or non-UTF-8 file, an unwritable `--out`, a `--today` that is not a real date, or a refusal because quoted text is unsealed or changed).

| Command | Use |
|---|---|
| `validate [--allow-unsealed]` | Check the registry and every row. |
| `seal [--reseal SECTION]` | Write `quote_sha256` for excerpts that lack one. |
| `banner [SECTION ...]` | Print the single "LAW AS OF" line an output must carry. |
| `render [SECTION ...]` | Print rows under the banner, or an index of all rows. |
| `cite-check FILE [--strict]` | Find `O.C.G.A. § N-N-N` citations in a draft (`-` reads standard input) and judge each against the ledger. |
| `quote-check SECTION (--text T \| --file F) [--pin P]` | Confirm a quotation is a contiguous part of a ledger excerpt. |
| `verify-capture SECTION FILE` | Confirm every excerpt is verbatim in a saved copy of the source page. |
| `export [--out FILE]` | Write one authority record per excerpt (one per LEAD row) as JSON lines. |

### What `cite-check` reads and judges

It reads `O.C.G.A. § N-N-N(a)(b)`, `OCGA § ...`, a bare `§ N-N-N`, and lists such as `§§ A, B and C`. A pin is one nested run written with no space between its groups, `(a)(1)(i)`. Its first group may follow the number directly or after spaces or one line break (`§ 17-5-30 (a)(1)` reads as `(a)(1)`). A group that follows a space or line break after the pin, as in `(a) (b)`, is a sibling subsection or the start of the next line, not part of the pin: it is reported UNREAD and never read as `(a)(b)`. A blank line ends a citation, so a new paragraph that opens with `(b)` is not pulled in. A parenthetical right after a citation is read as a pin, or as such a group, if it is 1 to 4 letters or 1 to 3 digits, so `(DUI)` fails, while a year such as `(2024)` or a phrase is not read. Put such text elsewhere. It does not read the word "Section", a number with no section symbol (`OCGA 17-4-41`), or the far end of a range ("through"), so write each citation with its own section symbol.

Any number shaped like a Code section (`N-N-N`) that none of those forms read is reported as a FAIL marked UNREAD, so a draft cannot pass a section the checker never judged. A subsection range or list that runs on after a citation is UNREAD too: `§ 17-5-30(a)-(c)`, `§ 17-5-30(a) through (c)`, `§ 17-5-30(a), (b)`, a spaced list `§ 17-5-30 (a) (b)`, a line that starts with another marker right after a citation (`§ 17-5-30(a)` then `(b)` on the next line), and a hyphen-joined `§ 17-4-20-17-4-25`, with or without spaces around the hyphen, each report the whole span as UNREAD, because only the first subsection or section would otherwise be judged and the rest would pass unseen. Cite each subsection and each section on its own, in full, and end a citation with punctuation before a line that opens with a marker such as `(1)`. Dates such as `2026-11-25`, phone numbers, docket numbers such as `21-CR-123` and page ranges are not section-shaped. A date written `03-03-26` is, and is reported; reword it.

| Result | When |
|---|---|
| OK | The pin matches a ledger excerpt exactly, or the section is held in full and cited without a pin. |
| WARN | No pin on an excerpts-only row; only a broader excerpt is held; or only sub-parts of the cited provision are held. Resolve each by citing the excerpt's own pin. |
| FAIL | The section is not in the ledger, is a LEAD, is past `revalidate_by`, no excerpt matches the pin, or the number or range is UNREAD (written in a form the checker does not read). |

### Export

`export` writes the rows in the shape the firm's authority tooling reads. Tags: `V` verified, `A` mirror text, `U` lead. A LEAD row exports as a `U` record with `candidate` trust, which that tooling will not treat as authority. Each record carries `ledger_status`, `ledger_in_force_as_of` and `ledger_later_acts_check`; read them before relying on a record. The export is a snapshot to load by hand, not a synchronized copy.
