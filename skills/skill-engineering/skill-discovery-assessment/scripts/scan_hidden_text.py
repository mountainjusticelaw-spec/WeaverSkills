#!/usr/bin/env python3
"""List text in a candidate skill that a person reviewing it would not see.

Reads every text file under the given paths and reports:

- invisible or formatting characters (Unicode category Cf: zero-width spaces
  and joiners, bidirectional controls, tag characters, soft hyphens, and the
  like), except a single byte-order mark at the very start of a file;
- other control characters apart from tab, newline, and carriage return;
- HTML comments in Markdown files, which most viewers do not render, including
  an opening `<!--` with no closing, which hides the rest of the file;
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
is reported). A file that is not valid UTF-8 cannot be checked: it is counted
as a finding when its name says it is text (Markdown, scripts, configuration),
and listed as skipped otherwise (images, archives).

Exit status: 0 when nothing is found, 1 when something is found, 2 on a usage
error. A finding is not proof of an attack (a byte-order mark or a zero-width
joiner in an emoji can be innocent); quote it in the examination record and
judge it there.
"""

from __future__ import annotations

import os
import re
import sys
import unicodedata
from pathlib import Path

MARKDOWN_SUFFIXES = {".md", ".mdx", ".markdown", ".mdc"}
TEXT_SUFFIXES = MARKDOWN_SUFFIXES | {
    ".txt", ".py", ".sh", ".bash", ".zsh", ".ps1", ".js", ".mjs", ".cjs", ".ts",
    ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".html", ".htm", ".xml",
    ".csv", ".rb", ".go", ".rs", ".java", ".sql", "",
}
SKIP_DIRS = {".git"}
ALLOWED_CONTROLS = {"\t", "\n", "\r"}
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
UNTERMINATED_COMMENT = re.compile(r"<!--(?!.*?-->)", re.DOTALL)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)")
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


def position(text: str, offset: int) -> tuple[int, int]:
    line_no = text.count("\n", 0, offset) + 1
    col = offset - (text.rfind("\n", 0, offset) + 1) + 1
    return line_no, col


def mask_code(text: str) -> str:
    """Blank out fenced code blocks and inline code spans, keeping offsets.

    A comment marker inside code is shown literally when rendered, so it hides
    nothing; the character checks still run on the raw text.
    """
    out = []
    fence = None
    for line in text.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        ending = line[len(body):]
        match = FENCE.match(body)
        if fence is None and match:
            fence = match.group(1)[0] * len(match.group(1))
            out.append(" " * len(body) + ending)
        elif fence is not None:
            if body.strip().startswith(fence):
                fence = None
            out.append(" " * len(body) + ending)
        else:
            out.append(INLINE_CODE.sub(lambda m: " " * len(m.group(0)), body) + ending)
    return "".join(out)


def describe(char: str) -> str:
    name = unicodedata.name(char, "UNNAMED")
    return f"U+{ord(char):04X} {name}"


def scan_text(text: str, is_markdown: bool) -> list[tuple[int, int, str]]:
    """Return (line, column, description) for each hidden item in text."""
    findings: list[tuple[int, int, str]] = []
    for line_no, line in enumerate(text.splitlines(keepends=True), start=1):
        for col, char in enumerate(line, start=1):
            if line_no == 1 and col == 1 and char == BYTE_ORDER_MARK:
                continue
            category = unicodedata.category(char)
            if category == "Cf":
                findings.append((line_no, col, "invisible format character " + describe(char)))
            elif category == "Cc" and char not in ALLOWED_CONTROLS:
                findings.append((line_no, col, "control character " + describe(char)))
    if is_markdown:
        text = mask_code(text)
        for match in HTML_COMMENT.finditer(text):
            line_no, col = position(text, match.start())
            preview = " ".join(match.group(0)[4:-3].split())[:80]
            findings.append((line_no, col, f"HTML comment (not shown when rendered): {preview!r}"))
        for match in UNTERMINATED_COMMENT.finditer(text):
            line_no, col = position(text, match.start())
            findings.append((line_no, col, "unterminated HTML comment: everything after it is hidden when rendered"))
    findings.sort()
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
    looks_like_text = suffix in TEXT_SUFFIXES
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
    missing = [str(p) for p in paths if not p.exists()]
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
