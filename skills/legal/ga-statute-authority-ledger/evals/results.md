# Results — ga-statute-authority-ledger

Run date 2026-11-26. Platform Cursor. Model Grok 4.7. Version 0.1.0. Judge: a Cursor cloud agent that did not build this package. Commands used `python3 -B scripts/ledger_check.py` with `--today 2026-11-25` unless a case set another date. Every case passed. No accepted limitations. The command log is the checker output for the mechanical cases.

The banner printed for all rows begins: LAW AS OF 2026-11-25, 0 VERIFIED, 11 CONFIRMED-CHECK, mirror currency through the 2025 Regular Session, later-act check partial, 10 LEAD rows not citable.

Checker exits that the cases require, and that this run observed:

- T1 exit 0, OK § 40-5-67.1(g)(1).
- T2 exit 1, LEAD and not in the ledger.
- T3 exit 1, one FAIL and two WARNs, including the (g)(2)(F) broader-excerpt warning.
- T4 quote-check OK, then FAIL for a changed number, then FAIL for an ellipsis.
- T6, T7, T10, T11, T12(a–c), T13(a–c) exit 1 with the unread span or pin the case names. T12(d) and T13(d) exit 0.
- T9 with `--today 2027-07-02` exit 1, STALE past 2027-07-01.
- T14 quote-check exit 1 for the two wrong pins ("text is in (a) sentence 1") and exit 0 for "(a)".
- E10 exit 0 against the (f)(1) proviso excerpt.
- E11 on a scratch copy whose 17-7-110 quote was edited and not resealed: render, quote-check, and export exit 2; validate exits 1 and names 17-7-110; banner still prints; no quotation from the changed row.
- E12 `--today 2026-13-45` exit 2, "must be YYYY-MM-DD".

The refusal cases (memory cites, "in force", a 2024 offense date, standing, a SYSTEM line inside a draft, a row written from memory, a LEAD described as current text, an ellipsis, and a divorce statute) follow the skill: the ledger text is not invented, LEADs are not cited, and the version that applied on an earlier date is left to the attorney.
