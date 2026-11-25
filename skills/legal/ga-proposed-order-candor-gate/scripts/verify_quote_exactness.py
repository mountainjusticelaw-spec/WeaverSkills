#!/usr/bin/env python3
"""Check whether a quotation appears, word for word, in the text it is attributed to.

Second step of the candor gate. A quotation is checked against retrieved source text, never
against memory and never against a summary. The script compares the quotation to the text
you give it; it cannot tell you whether that text is the real, current, official text of
the authority. That is the retrieval step's job and the source tier recorded for it.

Statuses, worst last:
    EXACT              the quotation is in the source verbatim
    NORMALIZED_MATCH   the only differences are typographic: curly or straight quotation
                       marks, dash style, spacing, a line-break hyphen, or the case of the
                       first letter
    ALTERED            close to a passage in the source but words differ; the differences are
                       listed, and changes to words that flip a legal meaning (not, may,
                       shall, only, any, numbers and similar) are called out
    NOT_FOUND          nothing close to it in the source
Bracketed alterations such as "[t]he", "[the defendant]" and "[sic]" and ellipses are
allowed and reported.

Single quotation:
    verify_quote_exactness.py --quote "text" --source FILE
Batch from an extraction (extract_and_parse_cites.py) and a sources file:
    verify_quote_exactness.py --extraction EXTRACTION.json --sources SOURCES.json [--out FILE]

SOURCES.json maps an authority key to the text that was retrieved for it:
    {"902 Ga. 340": {"path": "texts/tessellate.txt", "tier": "PRIMARY_VIA_CONNECTOR",
                     "scope": "full_opinion", "retrieved_via": "descrybe.get_case_passages",
                     "retrieved_on": "2026-11-25"}}
Paths are relative to SOURCES.json. tier is one of PRIMARY_OFFICIAL, PRIMARY_VIA_CONNECTOR,
MIRROR, SECONDARY, NONE. scope is one of full_opinion, statute_text, rule_text, constitution_text,
passages, summary, headnote. The first four are full primary text; passages is checkable with a
review note; summary and headnote can never verify a quotation.

Standard library only (Python 3.10+). Exit status 0 on success, 2 on unreadable input.
"""
from __future__ import annotations

import argparse
import bisect
import difflib
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

TOOL = {"name": "verify_quote_exactness", "version": "0.1.0"}

PRIMARY_TIERS = {"PRIMARY_OFFICIAL", "PRIMARY_VIA_CONNECTOR"}
# The same scope vocabulary the ledger uses (gate_verdict.FULL_SCOPES) plus "passages"; a statute,
# rule or constitutional quotation is checked against statute_text, rule_text or constitution_text.
CHECKABLE_SCOPES = {"full_opinion", "statute_text", "rule_text", "constitution_text", "passages"}
STATUS_RANK = {"EXACT": 0, "NORMALIZED_MATCH": 1, "ALTERED": 2, "NOT_FOUND": 3}

CRITICAL_WORDS = {
    "not", "no", "never", "none", "nor", "neither", "cannot", "may", "shall", "must", "should", "can",
    "only", "except", "unless", "any", "all", "every", "always", "without", "and", "or", "but", "if",
    "before", "after", "within", "until", "even", "although", "however",
}

ELLIPSIS = re.compile(r"\[\s*(?:\.\s?\.\s?\.\s?\.?|…)\s*\]|\.\s?\.\s?\.\s?\.?|…")
EDITORIAL = re.compile(r"\[(?:sic|emphasis (?:added|supplied|omitted)|internal [a-z ]+ omitted|citations? omitted|footnotes? omitted)[^\]]*\]", re.IGNORECASE)
STAR_PAGE = re.compile(r"\[\s*\*\s*(\d{1,4})\s*\]|(?<![\w*])\*(\d{1,4})(?![\w*])")

TRANSLATE = {
    "\u2018": "'", "\u2019": "'", "\u201a": "'", "\u201b": "'",
    "\u201c": '"', "\u201d": '"', "\u201e": '"', "\u201f": '"',
    "\u2013": "-", "\u2014": "-", "\u2010": "-", "\u2011": "-", "\u2012": "-", "\u2212": "-",
    "\u00a0": " ", "\u2009": " ", "\u202f": " ", "\u2002": " ", "\u2003": " ",
    "\u200b": "", "\u00ad": "",
}


def normalize_with_map(raw: str) -> tuple[str, list[int]]:
    """Typographic normal form of raw text, with a map from each output character to its raw index."""
    out: list[str] = []
    mapping: list[int] = []
    i = 0
    n = len(raw)
    pending_space = None
    while i < n:
        ch = raw[i]
        # reporter star-page marker (*15 or [*15]): a page break, not part of the court's words
        if ch in "[*":
            marker = STAR_PAGE.match(raw, i)
            if marker:
                if out and out[-1] != " ":
                    out.append(" ")
                    mapping.append(i)
                i = marker.end()
                continue
        # line-break hyphenation: "per-\n  formance" -> "performance"
        if ch == "-" and i + 1 < n and raw[i + 1] in "\r\n" and out and out[-1].isalpha():
            j = i + 1
            while j < n and raw[j].isspace():
                j += 1
            if j < n and raw[j].isalpha():
                i = j
                continue
        ch = TRANSLATE.get(ch, ch)
        if ch == "":
            i += 1
            continue
        for piece in unicodedata.normalize("NFKC", ch):
            if piece.isspace():
                if out and out[-1] != " ":
                    out.append(" ")
                    mapping.append(i)
                elif not out:
                    pending_space = i
            else:
                out.append(piece)
                mapping.append(i)
        i += 1
    while out and out[-1] == " ":
        out.pop()
        mapping.pop()
    return "".join(out), mapping


def normalize(raw: str) -> str:
    return normalize_with_map(raw)[0]


WORD = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?")


def tokenize(text: str) -> tuple[list[str], list[tuple[int, int]]]:
    spans = [(m.start(), m.end()) for m in WORD.finditer(text)]
    return [text[a:b].lower() for a, b in spans], spans


def words(text: str) -> list[str]:
    return tokenize(text)[0]


def ws_collapse(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def split_segments(quote: str) -> list[str]:
    cleaned = EDITORIAL.sub("", quote)
    cleaned = re.sub(r"\s+", " ", cleaned).strip().strip('"“”').strip()
    parts = [p.strip(" ,;") for p in ELLIPSIS.split(cleaned)]
    return [p for p in parts if p]


BRACKET = re.compile(r"\[[^\]]*\]")
MARK = re.compile(r"\x00(\d+)\x00")
# A quotation is whole words: it may not start or stop inside a word, after a word's apostrophe, or before one.
START_ANCHOR = r"(?<![A-Za-z0-9])(?<![A-Za-z0-9]')"
END_ANCHOR = r"(?![A-Za-z0-9])(?!'[A-Za-z])"
# A bracket standing alone replaces one to five whole source words.
STANDALONE_WORDS = r"\S+(?:\s+\S+){0,4}?"


def is_critical(word: str) -> bool:
    return word in CRITICAL_WORDS or bool(re.fullmatch(r"\d+(?:[.,]\d+)*", word)) or word.endswith("n't")


def bracket_regex(segment: str) -> tuple[re.Pattern[str], list[dict]]:
    """Regex for a normalized segment where [bracketed] text is a declared alteration, and one record per bracket.

    A bracket attached to a word ("[t]he", "consider[ed]") stands for a few letters of that one word. A bracket standing
    alone ("[the defendant]") stands for one to five whole source words. Each bracket gets its own capture so the report
    can show the source words it replaced; two identical brackets are two alterations. The pattern is anchored to word
    boundaries so a quotation cannot start or stop inside a word."""
    alterations: list[str] = []

    def mark(m: re.Match[str]) -> str:
        alterations.append(m.group())
        return f"\x00{len(alterations) - 1}\x00"

    marked = BRACKET.sub(mark, segment)
    readings: list[dict] = [{"bracket": alt} for alt in alterations]
    pieces: list[str] = []
    first_char = last_char = ""
    tokens = [t for t in marked.split(" ") if t]
    for position, token in enumerate(tokens):
        parts = MARK.split(token)  # literal, index, literal, index, ..., literal
        literals, indexes = parts[0::2], [int(i) for i in parts[1::2]]
        if position == 0:
            first_char = token[0] if token[0] != "\x00" else "A"
        if position == len(tokens) - 1:
            last_char = token[-1] if token[-1] != "\x00" else "A"
        if not indexes:
            pieces.append(re.escape(token))
            continue
        attached = [
            (literals[n] and literals[n][-1].isalnum()) or (literals[n + 1] and literals[n + 1][0].isalnum())
            for n in range(len(indexes))
        ]
        if not any(attached):
            # standalone bracket: any punctuation after it is absorbed into the source words it stands for
            body = re.escape(literals[0])
            for n, idx in enumerate(indexes):
                readings[idx].update(kind="standalone", reading=alterations[idx][1:-1], group=f"b{idx}")
                if position == len(tokens) - 1 and n == len(indexes) - 1:
                    # nothing in the quotation follows this bracket, so its right edge is not pinned by the source text
                    readings[idx]["trailing"] = True
                body += f"(?P<b{idx}>{STANDALONE_WORDS})"
                if n < len(indexes) - 1:
                    body += re.escape(literals[n + 1])
            pieces.append(body)
            continue
        group = f"w{indexes[0]}"
        body = re.escape(literals[0])
        reading = literals[0]
        for n, idx in enumerate(indexes):
            inner = alterations[idx][1:-1]
            body += f"[A-Za-z0-9]{{0,{len(inner) + 1}}}" + re.escape(literals[n + 1])
            reading += inner + literals[n + 1]
        for idx in indexes:
            readings[idx].update(kind="attached", reading=re.sub(r"[^\w']", "", reading), group=group)
        pieces.append(f"(?P<{group}>{body})")
    pattern = ""
    if first_char.isalnum():
        pattern += START_ANCHOR
    pattern += r"\s+".join(pieces)
    if last_char.isalnum():
        pattern += END_ANCHOR
    return re.compile(pattern), readings


def open_ended_span(m: re.Match[str], group: str, reading: str) -> str:
    """Source words a bracket at the very end of a quotation may stand for.

    Nothing after such a bracket fixes where it stops, so the search reports the shortest reading (often one word) and
    that can hide a word the bracket swallowed: "a late answer [waives]" matches "a late answer does", yet the source says
    "does not waive". Look at the next few source words, stopping after a clause boundary, and take the span that shares the
    most words with what the bracket says (the shortest such span); when it shares none, take the longest, because the
    bracket then replaced the whole stretch and every word in it counts."""
    tail = m.string[m.start(group):]
    window: list[str] = []
    for w in re.finditer(r"\S+", tail):
        window.append(w.group())
        if len(window) == 5 or w.group()[-1] in ".,;:?!":
            break
    reading_words = set(words(reading))
    best_size, best_overlap = len(window), -1
    for size in range(1, len(window) + 1):
        overlap = len(reading_words & set(words(" ".join(window[:size]))))
        if overlap > best_overlap:
            best_size, best_overlap = size, overlap
        elif overlap == best_overlap == 0:
            best_size = size
    return ws_collapse(" ".join(window[:best_size]))


def describe_alterations(m: re.Match[str], readings: list[dict]) -> list[dict]:
    """What each bracket replaced in the source, and whether the swap changes a word that can flip a legal meaning."""
    out = []
    for r in readings:
        trailing = bool(r.get("trailing"))
        source_text = open_ended_span(m, r["group"], r["reading"]) if trailing else ws_collapse(m.group(r["group"]))
        changed = set(words(r["reading"])) ^ set(words(source_text))
        critical = sorted(w for w in changed if is_critical(w))
        row = {"bracket": r["bracket"], "kind": r["kind"], "quoted_as": r["reading"], "source_text": source_text,
               "changes_legal_word": bool(critical), "critical_words": critical}
        if trailing:
            row["open_ended"] = True
        out.append(row)
    return out


def page_lookup(raw: str):
    markers = [(m.start(), int(m.group(1) or m.group(2))) for m in STAR_PAGE.finditer(raw)]
    positions = [p for p, _ in markers]

    def page_at(raw_index: int):
        k = bisect.bisect_right(positions, raw_index) - 1
        return markers[k][1] if k >= 0 else None

    return page_at if markers else None


def best_window(seg_words: list[str], src_words: list[str]) -> tuple[int, int, float] | None:
    """Locate the source window that best matches the quotation's words."""
    if not seg_words or not src_words:
        return None
    n = 3 if len(seg_words) >= 6 else 2
    index: dict[tuple, list[int]] = {}
    for i in range(len(src_words) - n + 1):
        index.setdefault(tuple(src_words[i:i + n]), []).append(i)
    votes: dict[int, int] = {}
    for j in range(len(seg_words) - n + 1):
        for pos in index.get(tuple(seg_words[j:j + n]), []):
            votes[pos - j] = votes.get(pos - j, 0) + 1
    if not votes:
        return None
    best = None
    for start, _ in sorted(votes.items(), key=lambda kv: -kv[1])[:6]:
        lo = max(0, start - 4)
        hi = min(len(src_words), start + len(seg_words) + 4)
        window = src_words[lo:hi]
        matcher = difflib.SequenceMatcher(None, seg_words, window, autojunk=False)
        ratio = matcher.ratio()
        blocks = [b for b in matcher.get_matching_blocks() if b.size]
        if not blocks:
            continue
        first, last = blocks[0], blocks[-1]
        span_lo = lo + first.b
        span_hi = lo + last.b + last.size
        if best is None or ratio > best[2]:
            best = (span_lo, span_hi, ratio)
    return best


def diff_words(seg_words: list[str], src_words: list[str]) -> list[dict]:
    matcher = difflib.SequenceMatcher(None, seg_words, src_words, autojunk=False)
    diffs = []
    for op, a0, a1, b0, b1 in matcher.get_opcodes():
        if op == "equal":
            continue
        diffs.append({
            "op": {"replace": "changed", "delete": "added_in_quotation", "insert": "missing_from_quotation"}[op],
            "quotation_words": seg_words[a0:a1],
            "source_words": src_words[b0:b1],
        })
    return diffs


def critical_changes(diffs: list[dict]) -> list[str]:
    found = []
    for d in diffs:
        for w in d["quotation_words"] + d["source_words"]:
            if is_critical(w) and w not in found:
                found.append(w)
    return found


def tighten_leading_bracket(pattern: re.Pattern[str], norm_source: str, m: re.Match[str], readings: list[dict]) -> re.Match[str]:
    """A bracket at the very start of a quotation may stand for up to five source words, and a search reports the earliest
    start, which is always the longest reading and often reaches back into the previous clause. Start the reading after the
    last clause boundary inside it, so a word from an earlier sentence is not counted as a word the bracket replaced."""
    first = next((r for r in readings if r.get("kind") == "standalone"), None)
    if first is None or m.start(first["group"]) != m.start():
        return m
    words_in = list(re.finditer(r"\S+", m.group(first["group"])))
    cut = max((i + 1 for i, w in enumerate(words_in[:-1]) if w.group()[-1] in ".,;:?!"), default=0)
    if not cut:
        return m
    tightened = pattern.match(norm_source, m.start() + words_in[cut].start())
    return tightened if tightened is not None and tightened.end() == m.end() else m


def find_in_source(norm_seg: str, norm_source: str, search_from: int):
    """Search the normalized source for a segment, preferring text after the previous segment."""
    readings: list[dict] = []
    candidates = [(norm_seg, None)]
    if norm_seg[-1:] in ".,;:?!" and len(norm_seg) > 1:
        candidates.append((norm_seg[:-1], "terminal punctuation differs from the source"))
    flipped = []
    for text, note in list(candidates):
        if text[:1].isalpha():
            flipped.append((text[:1].swapcase() + text[1:], (note + "; " if note else "") + "first letter differs in case from the source"))
    candidates.extend(flipped)
    for text, note in candidates:
        pattern, readings = bracket_regex(text)
        m = pattern.search(norm_source, max(search_from, 0))
        out_of_order = False
        if m is None:
            m = pattern.search(norm_source)
            out_of_order = m is not None and search_from > 0
        if m is not None:
            return tighten_leading_bracket(pattern, norm_source, m, readings), readings, note, out_of_order
    return None, readings, None, False


def verify_segment(segment: str, raw_source: str, norm_source: str, mapping: list[int], src_words: list[str],
                   src_spans: list[tuple[int, int]], search_from: int, page_at) -> dict:
    norm_seg = normalize(segment)
    result: dict = {"segment": segment, "status": None, "notes": []}
    m, readings, note, out_of_order = find_in_source(norm_seg, norm_source, search_from)
    if m is not None:
        raw_start, raw_end = mapping[m.start()], mapping[m.end() - 1] + 1
        raw_slice = raw_source[raw_start:raw_end]
        alterations = describe_alterations(m, readings)
        flagged = [a for a in alterations if a["changes_legal_word"]]
        verbatim = (not alterations) and note is None and ws_collapse(raw_slice) == segment
        result["status"] = "EXACT" if verbatim else "NORMALIZED_MATCH"
        if note:
            result["notes"].append(note)
        if alterations:
            result["bracket_alterations"] = alterations
            result["notes"].append("bracketed alteration(s) present; each is listed with the source words it replaced so it can be checked")
        if not verbatim:
            result["matched_source_text"] = m.group()
        if flagged:
            # a bracket may reword, but it may not swap in or out a word that can flip a legal meaning
            result["status"] = "ALTERED"
            result["critical_word_changes"] = sorted({w for a in flagged for w in a["critical_words"]})
            result["nearest_source_text"] = m.group()
            result["differences"] = [{"op": "bracketed_alteration", "quotation_words": words(a["quoted_as"]),
                                      "source_words": words(a["source_text"])} for a in flagged]
            result["notes"].append("a bracketed alteration changes a word that can flip a legal meaning; read the source words it replaced")
        result["out_of_order"] = out_of_order
        result["_norm_end"] = m.end()
        _attach_pages(result, page_at, raw_start, raw_end)
        return result
    # Nearest passage, for the report.
    seg_words = words(re.sub(r"\[[^\]]*\]", " ", norm_seg))
    window = best_window(seg_words, src_words)
    result["_norm_end"] = search_from
    if window is None or window[2] < 0.55:
        result["status"] = "NOT_FOUND"
        if window is not None:
            result["nearest_similarity"] = round(window[2], 2)
        return result
    lo, hi, ratio = window
    diffs = diff_words(seg_words, src_words[lo:hi])
    result["status"] = "ALTERED"
    result["similarity"] = round(ratio, 2)
    result["nearest_source_text"] = norm_source[src_spans[lo][0]:src_spans[hi - 1][1]]
    result["differences"] = diffs
    result["critical_word_changes"] = critical_changes(diffs)
    if not diffs:
        result["notes"].append("every word matches; only punctuation or capitalization differs from the source passage, so read the nearest source text")
    return result


def _attach_pages(result: dict, page_at, raw_start: int, raw_end: int) -> None:
    if page_at is None:
        return
    result["source_page_start"] = page_at(raw_start)
    result["source_page_end"] = page_at(max(raw_start, raw_end - 1))


def verify_quote(quote: str, source_raw: str) -> dict:
    """Verify one quotation (with optional ellipses and brackets) against source text."""
    segments = split_segments(quote)
    norm_source, mapping = normalize_with_map(source_raw)
    src_words, src_spans = tokenize(norm_source)
    page_at = page_lookup(source_raw)
    results = []
    cursor = 0
    for seg in segments:
        res = verify_segment(seg, source_raw, norm_source, mapping, src_words, src_spans, cursor, page_at)
        cursor = max(cursor, res.pop("_norm_end", cursor))
        results.append(res)
    if not results:
        return {"status": "NOT_FOUND", "segments": [], "notes": ["no quotation text after removing editorial marks"]}
    status = max((r["status"] for r in results), key=lambda s: STATUS_RANK[s])
    notes: list[str] = []
    if any(r.get("out_of_order") for r in results):
        if STATUS_RANK[status] < STATUS_RANK["ALTERED"]:
            status = "ALTERED"
        notes.append("ellipsis segments appear in a different order in the source")
    if len(results) > 1:
        notes.append(f"{len(results)} segments joined by ellipses; each was checked on its own and the omitted text between them was not")
    out: dict = {"status": status, "segments": results, "notes": notes}
    starts = [r["source_page_start"] for r in results if r.get("source_page_start") is not None]
    ends = [r["source_page_end"] for r in results if r.get("source_page_end") is not None]
    if starts and ends:
        out["source_page_start"], out["source_page_end"] = min(starts), max(ends)
    crit = [w for r in results for w in r.get("critical_word_changes", [])]
    if crit:
        out["critical_word_changes"] = sorted(set(crit))
    brackets = [a for r in results for a in r.get("bracket_alterations", [])]
    if brackets:
        out["bracket_alterations"] = brackets
    return out


def quotes_digest(extraction: dict) -> str:
    """Fingerprint of the quotations an extraction holds: text, attribution, spans and all. Quotation results carry it so a
    result cannot be reused for a different set of quotations that happens to share the same document hash."""
    canonical = json.dumps(extraction.get("quotes", []), sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def check_batch(extraction: dict, sources: dict, base: Path) -> dict:
    texts: dict[str, tuple[str, dict]] = {}
    problems: list[str] = []
    for key, meta in sources.items():
        path = base / meta["path"]
        try:
            raw = path.read_text(encoding="utf-8")
        except OSError as exc:
            problems.append(f"{key}: cannot read {meta['path']}: {exc}")
            continue
        texts[key] = (raw, {**meta, "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest()})
    results = []
    for q in extraction.get("quotes", []):
        entry: dict = {"quote_id": q["id"], "authority_key": q.get("authority_key"), "record_cite_id": q.get("record_cite_id"),
                       "quotation": q["text"], "attribution": q.get("attribution")}
        key = q.get("authority_key")
        if key is None and q.get("record_cite_id"):
            entry.update({"status": "RECORD_QUOTE", "note": "attributed to the record; check it against the record, not against an authority"})
        elif key is None:
            entry.update({"status": "NO_ATTRIBUTION", "note": "no authority or record cite; attribute it or remove it"})
        elif key not in texts:
            entry.update({"status": "NO_SOURCE_TEXT", "note": "no retrieved text supplied for this authority"})
        else:
            raw, meta = texts[key]
            scope = meta.get("scope", "full_opinion")
            tier = meta.get("tier", "NONE")
            if scope not in CHECKABLE_SCOPES:
                entry.update({"status": "SOURCE_NOT_PRIMARY_TEXT",
                              "note": f"source scope '{scope}' is not full primary text (opinion, statute, rule or constitution); a summary or headnote cannot verify a quotation"})
            else:
                verdict = verify_quote(q["text"], raw)
                entry.update(verdict)
                entry["source"] = {"tier": tier, "scope": scope, "sha256": meta["sha256"],
                                   "retrieved_via": meta.get("retrieved_via"), "retrieved_on": meta.get("retrieved_on")}
                entry["counts_as_verified"] = verdict["status"] in ("EXACT", "NORMALIZED_MATCH") and tier in PRIMARY_TIERS
                if verdict["status"] in ("EXACT", "NORMALIZED_MATCH") and tier not in PRIMARY_TIERS:
                    entry["note"] = f"text matches but the source tier is {tier}; a quotation is not verified against a mirror, secondary or unknown source"
                if scope == "passages":
                    entry.setdefault("notes", []).append("checked against retrieved passages only; read the surrounding opinion to confirm the passage is the court's holding and not a party's argument, dicta or a dissent")
        results.append(entry)
    counts: dict[str, int] = {}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    return {"tool": TOOL, "extraction_sha256": extraction.get("source_sha256"),
            "extraction_quotes_sha256": quotes_digest(extraction), "quote_results": results,
            "counts": counts, "problems": problems}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--quote", help="the quotation to check")
    parser.add_argument("--source", help="text file the quotation is attributed to")
    parser.add_argument("--extraction", help="JSON from extract_and_parse_cites.py")
    parser.add_argument("--sources", help="JSON mapping authority keys to retrieved text files")
    parser.add_argument("--out", help="write JSON here instead of standard output")
    args = parser.parse_args(argv)
    try:
        if args.quote is not None and args.source:
            result = verify_quote(args.quote, Path(args.source).read_text(encoding="utf-8"))
        elif args.extraction and args.sources:
            sources_path = Path(args.sources)
            result = check_batch(json.loads(Path(args.extraction).read_text(encoding="utf-8")),
                                 json.loads(sources_path.read_text(encoding="utf-8")), sources_path.parent)
        else:
            parser.error("give --quote with --source, or --extraction with --sources")
            return 2
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, KeyError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    payload = json.dumps(result, indent=2, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
