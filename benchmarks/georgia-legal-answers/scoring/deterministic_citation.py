"""Deterministic citation-correctness scorer for the answer-quality benchmark.

The LLM judge's citation dimension is too noisy to trust at the per-item level:
scored on identical answer text it swung 0.20 vs 0.70. Any citation or retrieval
fix worth ~0.05-0.2 is invisible under that noise. This module replaces the
judge for the ONE dimension a rule can settle: does each [N] marker point to a
source whose content actually supports the adjacent claim.

Same input always yields the same output, so a fix that moves it moved a real
thing. It reuses the same content-overlap idea the product's citation grounder
uses (word bigrams + distinctive unigrams + title-token overlap), reimplemented
self-contained so the metric stays stable if the grounder changes.

Per marker [N]:
  - out_of_range: N < 1 or N > len(sources)  -> a fabricated index, unsupported.
  - supported:    source N overlaps the claim window at or above SUPPORT_FLOOR.
  - misattributed: source N is weak but another source clearly supports the claim
                   (best_score >= SUPPORT_FLOOR and source N << best).
  - weak_window:  no source strongly matches the cited claim. WeaverSkills change:
                  counted as unsupported, because a citation attached to a claim no
                  source supports is not grounded.

Reported per answer:
  - support_rate: supported / every marker scored; None when the answer has no
    markers (nothing to score, reported as n/a rather than as a perfect 1.0).

WeaverSkills changes (2026-11-18, PR #23 review; see UPSTREAM.md): every marker
occurrence is scored (no de-duplication by source number); grouped markers
"[1,2]" and "[1-3]" are parsed the same way score.py parses them, and other
bracketed text such as "[9-11-41]" is ignored; the claim window is the sentence
the marker belongs to, not a fixed 400/200-character span.
  - best_attribution_rate: fraction of in-range markers that cite the single
    best-overlapping source (a stricter "did it cite the right one").
"""

from __future__ import annotations

import re
from dataclasses import dataclass

_CITE = re.compile(r"\[\s*(\d+(?:\s*[-,–]\s*\d+)*)\s*\]")
_SENT_END = re.compile(r"[.!?](?=\s)|\n")
_ABBREV = frozenset(
    "o.c.g.a ga app ct v u.s s.e s.e.2d s.e.3d no sec ann stat id cf e.g i.e inc corp co jr sr "
    "ff p pp art r civ crim proc evid supp f f.2d f.3d f.4th".split()
)


def expand_marker(group: str) -> list[int]:
    """Numbers named by one bracket group: "1", "1,2", "1-3". Anything else (a
    bracketed code section such as "9-11-41") is not a citation marker."""
    nums: list[int] = []
    for part in group.replace("\u2013", "-").split(","):
        pieces = [p.strip() for p in part.split("-")]
        if len(pieces) == 1 and pieces[0].isdigit():
            nums.append(int(pieces[0]))
        elif len(pieces) == 2 and all(p.isdigit() for p in pieces):
            nums.extend(range(int(pieces[0]), int(pieces[1]) + 1))
        else:
            return []
    return nums
_WORD = re.compile(r"[^\s\[\]\(\)\{\}<>,.;:!?\"'/\\|@#$%^&*+=~`-]+", re.UNICODE)

# A citation is supported if its source overlaps the claim window at or above
# this floor. We deliberately do NOT rank against the best-overlapping source:
# a correct concise statute citation must not be marked wrong just because a
# verbose regulation in the panel happens to share more words. A citation counts
# as misattributed only when its own source is below the floor AND a source above
# the floor existed (the model cited a weak source when a supporting one was
# available). Calibrated on captured answers.
SUPPORT_FLOOR = 4.0

_STOP = frozenset(
    "the of and in to is was that for on with as at by from or an be this which not are "
    "but had has have been were would shall may can will it its also such under said any than "
    "other into upon between after before above below all each every no if so more most only "
    "very same own through during about against over when where while case court section act "
    "order matter law rule federal united states u.s united-states general".split()
)


def _tokenize(text: str) -> list[str]:
    return [w for w in _WORD.findall((text or "").lower()) if len(w) > 2 and w not in _STOP]


def _bigrams(tokens: list[str]) -> set[tuple[str, str]]:
    return {(tokens[i], tokens[i + 1]) for i in range(len(tokens) - 1)}


def _sentence_ends(text: str) -> list[int]:
    """Offsets just past each sentence end, skipping legal abbreviations."""
    ends = []
    for m in _SENT_END.finditer(text):
        if m.group() == ".":
            word = re.findall(r"[A-Za-z0-9.]+$", text[: m.start()])
            if word and (word[0].lower().strip(".") in _ABBREV or len(word[0]) == 1):
                continue
        ends.append(m.end())
    return ends


def _window(text: str, start: int, end: int) -> str:
    """The sentence a marker supports. A marker inside a sentence or just before
    its full stop belongs to that sentence; a marker right after a full stop
    belongs to the sentence it follows. Citation markers are blanked out."""
    ends = _sentence_ends(text)
    before = text[:start].rstrip()
    if before and before[-1] in ".!?" and len(before) in ends:
        claim_end = len(before)
        claim_start = max([e for e in ends if e < claim_end] or [0])
    else:
        claim_start = max([e for e in ends if e <= start] or [0])
        claim_end = min([e for e in ends if e > end] or [len(text)])
    return _CITE.sub(" ", text[claim_start:claim_end])


@dataclass
class CitationReport:
    total_markers: int
    in_range: int
    out_of_range: int
    supported: int
    misattributed: int
    weak_window: int
    best_attributions: int

    @property
    def support_rate(self) -> float | None:
        judged = self.supported + self.out_of_range + self.misattributed + self.weak_window
        return round(self.supported / judged, 4) if judged else None

    @property
    def best_attribution_rate(self) -> float:
        return round(self.best_attributions / self.in_range, 4) if self.in_range else 1.0

    @property
    def out_of_range_rate(self) -> float:
        return round(self.out_of_range / self.total_markers, 4) if self.total_markers else 0.0


def score_citations(answer: str, sources: list[dict]) -> CitationReport:
    """Deterministically score every [N] marker in `answer` against `sources`."""
    n_src = len(sources)

    # Source fingerprints
    src_bigrams: list[set] = []
    src_unigrams: list[set] = []
    src_titles: list[set] = []
    for s in sources:
        toks = _tokenize(s.get("text") or "")
        src_bigrams.append(_bigrams(toks))
        src_unigrams.append(set(toks))
        src_titles.append(set(_tokenize(s.get("title") or s.get("filename") or "")))
    word_count: dict[str, int] = {}
    for u in src_unigrams:
        for w in u:
            word_count[w] = word_count.get(w, 0) + 1
    distinctive = {w for w, c in word_count.items() if c <= 2}

    def overlap(window_bg, window_uni, window_dist, idx) -> float:
        bg = len(window_bg & src_bigrams[idx])
        di = len(window_dist & src_unigrams[idx])
        ti = len(window_uni & src_titles[idx]) if src_titles[idx] else 0
        ti = ti if (bg or di) else 0
        return bg + di * 3.0 + ti * 5.0

    total = in_range = oor = supported = misattr = weak = best_attr = 0
    for m in _CITE.finditer(answer or ""):
        nums = expand_marker(m.group(1))
        if not nums:
            continue
        window = _window(answer, m.start(), m.end())
        w_toks = _tokenize(window)
        w_bg, w_uni, w_dist = _bigrams(w_toks), set(w_toks), set(w_toks) & distinctive
        scores = [overlap(w_bg, w_uni, w_dist, i) for i in range(n_src)]
        best = max(scores) if scores else 0.0
        for n in nums:
            total += 1
            if n < 1 or n > n_src:
                oor += 1
                continue
            in_range += 1
            score_n = scores[n - 1]
            if best > 0 and abs(score_n - best) < 1e-9:
                best_attr += 1
            if score_n >= SUPPORT_FLOOR:
                supported += 1
            elif best >= SUPPORT_FLOOR:
                misattr += 1
            else:
                weak += 1
    return CitationReport(total, in_range, oor, supported, misattr, weak, best_attr)


__all__ = ["CitationReport", "score_citations", "expand_marker", "SUPPORT_FLOOR"]
