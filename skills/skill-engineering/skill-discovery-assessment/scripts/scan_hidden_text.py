#!/usr/bin/env python3
"""List text in a candidate skill that a person reviewing it would not see.

Reads every text file under the given paths and reports:

- invisible or formatting characters (Unicode category Cf: zero-width spaces
  and joiners, bidirectional controls, tag characters, soft hyphens, and the
  like), except a single byte-order mark at the very start of a file;
- other control characters apart from tab, newline, and carriage return;
- variation selectors (U+180B-U+180D, U+180F, U+FE00-U+FE0F,
  U+E0100-U+E01EF), one finding per run, because a run after an emoji can
  encode a payload; a lone U+FE0E or U+FE0F (text or emoji presentation, as
  in most emoji) is not reported;
- letters and symbols that display as blank space (Hangul fillers U+115F,
  U+1160, U+3164, U+FFA0, and U+2800 BRAILLE PATTERN BLANK);
- HTML comments in Markdown files, which most viewers do not render, including
  an opening `<!--` with no closing, which hides the rest of the file;
- link reference definitions with a title in Markdown files, such as
  `[//]: # (text)`, a common comment idiom that is not rendered;
- symbolic links, which are reported and not followed: an agent loading the
  skill may follow a link to text that was never in the reviewed folder.

Instructions hidden this way are read by an agent but not by the reviewer.
The script only reads files. It never imports, runs, or follows anything in
the candidate, and it makes no network calls. File names are printed with
control and invisible characters escaped, so a hostile name cannot drive the
terminal.

Usage:
    python3 scan_hidden_text.py PATH [PATH ...]

A file that is valid UTF-8 is scanned even if it contains NUL bytes (each
is reported). A file that is not valid UTF-8 cannot be checked: it is listed
as skipped when its name marks a known binary type (images, archives, fonts,
PDFs, audio, video, compiled files), and counted as a finding otherwise.

Exit status: 0 when nothing is found, 1 when something is found, 2 on a usage
error. A finding is not proof of an attack (a byte-order mark or a zero-width
joiner in an emoji can be innocent); quote it in the examination record and
judge it there.
"""

from __future__ import annotations

import os
import bisect
import re
import sys
import unicodedata
from pathlib import Path

MARKDOWN_SUFFIXES = {".md", ".mdx", ".markdown", ".mdc"}
# Only these may be skipped when they are not UTF-8; any other file that cannot
# be decoded is a finding, because it was not checked.
BINARY_SUFFIXES = {
    ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".ico", ".webp", ".tif", ".tiff",
    ".pdf", ".zip", ".gz", ".tgz", ".bz2", ".xz", ".7z", ".tar", ".jar", ".whl",
    ".woff", ".woff2", ".ttf", ".otf", ".eot", ".mp3", ".wav", ".ogg", ".flac",
    ".mp4", ".mov", ".webm", ".avi", ".pyc", ".so", ".dll", ".dylib", ".exe",
    ".bin", ".docx", ".xlsx", ".pptx", ".odt",
}
VARIATION_SELECTORS = (
    set(range(0x180B, 0x180E)) | {0x180F} | set(range(0xFE00, 0xFE10))
    | set(range(0xE0100, 0xE01F0))
)
PRESENTATION_SELECTORS = {0xFE0E, 0xFE0F}
BLANK_LOOKING = {0x115F, 0x1160, 0x3164, 0xFFA0, 0x2800}
# A link reference definition whose destination is followed by a title on the
# same line. The label excludes "]" and newlines, so each line is tried once.
LINK_REFERENCE_TITLE = re.compile(
    r"^ {0,3}\[(?:[^\]\\\n]|\\.)+\]:[ \t]*(?:<[^>\n]*>|[^\s<]\S*)[ \t]+([\"'(].*)$",
    re.MULTILINE,
)
SKIP_DIRS = {".git"}
ALLOWED_CONTROLS = {"\t", "\n", "\r"}
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
BACKTICK_RUN = re.compile(r"(?<!\\)`+")
MAX_FINDINGS_SHOWN = 200
MAX_BYTES = 5_000_000
BYTE_ORDER_MARK = chr(0xFEFF)


def shown(path: Path) -> str:
    """Return the path with control and invisible characters escaped."""
    out = []
    for char in str(path):
        if unicodedata.category(char)[0] == "C":
            out.append(ascii(char)[1:-1])
        else:
            out.append(char)
    return "".join(out)


class Positions:
    """Map character offsets to (line, column) in O(log n) per lookup."""

    def __init__(self, text: str) -> None:
        self.starts = [0] + [i + 1 for i, char in enumerate(text) if char == "\n"]

    def __call__(self, offset: int) -> tuple[int, int]:
        index = bisect.bisect_right(self.starts, offset) - 1
        return index + 1, offset - self.starts[index] + 1


def mask_inline_code(line: str) -> str:
    """Blank out inline code spans in one line, in linear time.

    A span opens with a run of backticks and closes at the next run of exactly
    the same length (CommonMark). Runs are listed once, and each opening finds
    its closing by binary search, so hostile lines of backticks stay cheap.
    """
    runs = [(m.start(), m.end() - m.start()) for m in BACKTICK_RUN.finditer(line)]
    if len(runs) < 2:
        return line
    by_length: dict[int, list[int]] = {}
    for index, (_, length) in enumerate(runs):
        by_length.setdefault(length, []).append(index)
    spans = []
    index = 0
    while index < len(runs):
        start, length = runs[index]
        same = by_length[length]
        later = bisect.bisect_right(same, index)
        if later < len(same):
            closing = same[later]
            close_start, close_length = runs[closing]
            spans.append((start, close_start + close_length))
            index = closing + 1
        else:
            index += 1
    if not spans:
        return line
    chars = list(line)
    for start, end in spans:
        chars[start:end] = " " * (end - start)
    return "".join(chars)


def comment_spans(text: str) -> list[tuple[int, int | None]]:
    """Return (start, end) for each HTML comment; end is None when it never closes.

    One left-to-right pass with str.find, so the work is linear in the text.
    """
    spans: list[tuple[int, int | None]] = []
    position = 0
    while True:
        start = text.find("<!--", position)
        if start < 0:
            return spans
        close = text.find("-->", start + 4)
        if close < 0:
            # No closing anywhere after this point, so no later opening closes
            # either: list them all without searching again.
            while start >= 0:
                spans.append((start, None))
                start = text.find("<!--", start + 4)
            return spans
        spans.append((start, close + 3))
        position = close + 3


def lines_of(text: str) -> list[str]:
    """Split on newline only, keeping it, so every check counts lines the same way."""
    return text.split("\n") if text else []


def mask_code(text: str) -> str:
    """Blank out what looks like fenced code or inline code, keeping offsets.

    This only labels findings; it never hides one. A comment marker inside
    code is shown literally when rendered, so a finding there is marked as
    probably harmless rather than dropped: a renderer may disagree with this
    approximation, and a missed comment is worse than a noisy one.
    Follows CommonMark where it is cheap to: a backtick fence's info string
    has no backticks, and a closing fence carries no info string.
    """
    out = []
    fence = None
    for body in lines_of(text):
        match = FENCE.match(body)
        if fence is None and match:
            marker = match.group(1)
            info = body[match.end():]
            if marker[0] == "`" and "`" in info:
                out.append(mask_inline_code(body))
                continue
            fence = marker
            out.append(" " * len(body))
        elif fence is not None:
            stripped = body.strip()
            if (stripped.startswith(fence[0] * len(fence))
                    and set(stripped) == {fence[0]}
                    and len(body) - len(body.lstrip(" ")) <= 3):
                fence = None
            out.append(" " * len(body))
        else:
            out.append(mask_inline_code(body))
    return "\n".join(out)


def describe(char: str) -> str:
    name = unicodedata.name(char, "UNNAMED")
    return f"U+{ord(char):04X} {name}"


def scan_text(text: str, is_markdown: bool) -> list[tuple[int, int, str]]:
    """Return (line, column, description) for each hidden item in text."""
    findings: list[tuple[int, int, str]] = []
    for line_no, line in enumerate(lines_of(text), start=1):
        run_start = None
        for col, char in enumerate(line, start=1):
            if ord(char) in VARIATION_SELECTORS:
                if run_start is None:
                    run_start = col
                if col == len(line) or ord(line[col]) not in VARIATION_SELECTORS:
                    count = col - run_start + 1
                    if count == 1 and ord(char) in PRESENTATION_SELECTORS:
                        run_start = None
                        continue
                    findings.append((line_no, run_start, f"{count} variation selector(s) starting with "
                                     + describe(line[run_start - 1])
                                     + " (invisible; a run can carry hidden data)"))
                    run_start = None
                continue
            if line_no == 1 and col == 1 and char == BYTE_ORDER_MARK:
                continue
            category = unicodedata.category(char)
            if ord(char) in BLANK_LOOKING:
                findings.append((line_no, col, "blank-looking character " + describe(char)))
            elif category == "Cf":
                findings.append((line_no, col, "invisible format character " + describe(char)))
            elif category in ("Zl", "Zp"):
                findings.append((line_no, col, "Unicode line or paragraph separator " + describe(char)))
            elif char == "\r" and col != len(line):
                findings.append((line_no, col, "carriage return inside a line (can overwrite text in a terminal and splits lines differently)"))
            elif category == "Cc" and char not in ALLOWED_CONTROLS:
                findings.append((line_no, col, "control character " + describe(char)))
    if is_markdown:
        masked = mask_code(text)
        where = Positions(text)
        for start, end in comment_spans(text):
            line_no, col = where(start)
            in_code = masked[start:start + 4] != "<!--"
            note = " (appears to be inside code, where it would show literally; check how it renders)" if in_code else ""
            if end is None:
                findings.append((line_no, col, "unterminated HTML comment: everything after it is hidden when rendered" + note))
            else:
                preview = " ".join(text[start + 4:min(end - 3, start + 4 + 400)].split())[:80]
                findings.append((line_no, col, f"HTML comment (not shown when rendered): {preview!r}" + note))
        for match in LINK_REFERENCE_TITLE.finditer(text):
            line_no, col = where(match.start())
            in_code = masked[match.start():match.end()].strip() == ""
            note = " (appears to be inside code, where it would show literally; check how it renders)" if in_code else ""
            preview = " ".join(match.group(1)[:400].split())[:80]
            findings.append((line_no, col, "link reference definition with a title (not shown when rendered): "
                             f"{preview!r}" + note))
    findings.sort()
    if len(findings) > MAX_FINDINGS_SHOWN:
        hidden = len(findings) - MAX_FINDINGS_SHOWN
        findings = findings[:MAX_FINDINGS_SHOWN]
        findings.append((0, 0, f"{hidden} more finding(s) in this file not listed; treat the whole file as suspect"))
    return findings


def iter_files(paths: list[Path]):
    """Yield every file and every symbolic link under the paths, without following links."""
    for path in paths:
        if path.is_symlink() or path.is_file():
            yield path
        elif path.is_dir():
            for child in sorted(path.rglob("*")):
                if SKIP_DIRS.intersection(child.parts):
                    continue
                if child.is_symlink() or child.is_file():
                    yield child


def symlink_finding(path: Path) -> tuple[int, int, str]:
    target = shown(Path(os.readlink(path)))
    return (0, 0, f"symbolic link to {target}; not followed, inspect the target separately")


def scan_file(path: Path) -> tuple[list[tuple[int, int, str]], str | None]:
    """Return findings for one file, or a note when it was not scanned as text."""
    if path.is_symlink():
        return [symlink_finding(path)], None
    suffix = path.suffix.lower()
    looks_like_text = suffix not in BINARY_SUFFIXES
    if path.stat().st_size > MAX_BYTES:
        if looks_like_text:
            return [(0, 0, "text file larger than 5 MB; not checked")], None
        return [], "skipped: larger than 5 MB"
    data = path.read_bytes()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        if looks_like_text:
            return [(0, 0, "not valid UTF-8; could not be checked, inspect it by other means")], None
        return [], "skipped: binary or not UTF-8"
    return scan_text(text, suffix in MARKDOWN_SUFFIXES), None


def main(argv: list[str]) -> int:
    if not argv or argv[0] in {"-h", "--help"}:
        print(__doc__)
        return 2
    paths = [Path(arg) for arg in argv]
    # A dangling symbolic link does not "exist" but is still something to report.
    missing = [shown(p) for p in paths if not (p.exists() or p.is_symlink())]
    if missing:
        print("not found: " + ", ".join(missing), file=sys.stderr)
        return 2
    found = 0
    for path in iter_files(paths):
        findings, note = scan_file(path)
        if note:
            print(f"{shown(path)}: {note}")
        for line_no, col, text in findings:
            print(f"{shown(path)}:{line_no}:{col}: {text}")
            found += 1
    print(f"{found} finding(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
