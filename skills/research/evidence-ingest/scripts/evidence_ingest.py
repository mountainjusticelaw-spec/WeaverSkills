#!/usr/bin/env python3
"""evidence-ingest: source-linked extraction with page accounting.

document -> extracted text -> structured assertion -> inspectable source passage

Commands:

  ingest   Preserve the original bytes, extract text page by page in a bounded
           worker process (native text layer; OCR where a page has no usable text,
           plus a separate OCR supplement on pages that also carry images), and write
           an immutable extraction record: hashes, tool versions, limits, page
           coverage, line segments, and OCR word geometry.
  batch    Account for every named input. PDFs are extracted with ingest. Other
           formats, directories, symlinks, and special files are recorded as
           unsupported or failed and preserved when they are regular files.
           The batch is complete only when every input extracted with complete
           page coverage. A mixed valid, unsupported, and corrupt set is never
           reported as complete.
  check    Resolve each citation in an assertions file against extraction records
           (and any recorded page transcriptions, for example a visual reading of the
           rendered page by a person or model) and report separate results per
           citation: citation existence and version, passage match, visual anchor,
           and recorded support review. Where a transcription and a machine text layer
           cover the same page, list the names and numbers on which they disagree. Support is never
           computed; it is copied from a review record that must be bound to the claim,
           quote, passage, and source version, and that is NOT authenticated.
  passage  Print an exact source passage (page and character offsets) for inspection.

Required: Python 3.10+, pypdf 6.x. Optional for OCR and visual anchors: tesseract
(5.x tested) and pdftoppm (poppler-utils). No network access, no model calls.

This is a local recordkeeping utility. Reviewer names and review flags in assertions
files are plain data typed by whoever edits the file; nothing here authenticates them.
Process limits reduce, but do not remove, the risk of hostile PDFs: there is no sandbox.

The passage normalizer (_norm_map) is adapted from docuchat.app
pipeline/verifier.py (MIT, Copyright (c) 2026 Jacob Anderson), revision
f37a93ec344d93c5d456c84ad954942687779be2. See THIRD_PARTY_NOTICES.md.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime as _dt
import hashlib
import json
import math
import os
import platform
import queue
import re
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Callable, Iterable

EXTRACTOR_NAME = "evidence-ingest"
EXTRACTOR_VERSION = "0.3.1"
EXTRACTION_SCHEMA = "evidence-ingest/extraction@2"
BATCH_SCHEMA = "evidence-ingest/batch@1"
LEGACY_EXTRACTION_SCHEMAS = ("evidence-ingest/extraction@1",)
ASSERTIONS_SCHEMAS = ("evidence-ingest/assertions@1", "evidence-ingest/assertions@2")
ASSERTIONS_SCHEMA = "evidence-ingest/assertions@2"
CORRECTIONS_SCHEMA = "evidence-ingest/corrections@1"
TRANSCRIPTIONS_SCHEMA = "evidence-ingest/transcriptions@1"
CHECK_SCHEMA = "evidence-ingest/check@3"
REVIEW_LOCATION_SCHEMA = "evidence-ingest/review-location@1"
WORDS_SCHEMA = "evidence-ingest/ocr-words@1"
GEOMETRY_METHOD = "tesseract-tsv-words/1"
ANCHOR_METHOD = "word-union-per-ocr-line/1"
COORDINATE_CONTRACT = "display-points/1"

MIN_NATIVE_CHARS = 20          # fewer non-space native chars than this => OCR is the primary layer
CONTEXT_CHARS = 120
MAX_AMBIGUOUS_LISTED = 20
SHORT_QUOTE_CHARS = 12
COLUMN_GAP_LINE_HEIGHTS = 3.0  # a gap wider than this many line heights splits a region

DEFAULT_LIMITS = {
    "max_input_bytes": 256 * 1024 * 1024,
    "max_pages": 2000,
    "open_timeout_s": 60,
    "page_timeout_s": 60,
    "ocr_timeout_s": 180,
    "max_seconds": 3600,
    "max_page_chars": 500_000,
    "max_render_pixels": 40_000_000,
    "min_ocr_dpi": 100,
    "memory_mb": 2048,
}

MATCHED = ("exact", "normalized", "normalized_dehyphenated")
SUPPORT_STATUSES = ("unreviewed", "supported", "partially_supported", "not_supported", "contradicted")
REVIEW_KNOWN_FIELDS = ("support", "reviewer", "date", "note", "bound_to")
REVIEW_BINDING_FIELDS = ("statement_sha256", "quote_sha256", "source_sha256", "page", "passage_sha256",
                         "location_sha256")

EXIT_OK = 0
EXIT_ERROR = 2
EXIT_PARTIAL = 3
EXIT_ISSUES = 4


class IngestError(Exception):
    """A whole-document or whole-run problem: the record cannot be produced or trusted."""


class ToolTimeout(Exception):
    pass


class ToolFailed(Exception):
    pass


# --------------------------------------------------------------------------- hashing / io

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json(value) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def write_new_text(path: Path, text: str) -> None:
    """Create a file; never overwrite an existing one (O_EXCL, also refuses an existing symlink)."""
    with Path(path).open("x", encoding="utf-8", newline="") as handle:
        handle.write(text)


def publish_new(final: Path, text: str) -> None:
    """Write text to a temp file beside `final`, then hard-link it into place without overwriting."""
    final = Path(final)
    fd, tmp = tempfile.mkstemp(prefix=".tmp-", dir=final.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        try:
            os.link(tmp, final)
        except FileExistsError:
            raise IngestError(f"{final} already exists; outputs are never overwritten")
    finally:
        os.unlink(tmp)


def utc_now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# --------------------------------------------------------------------------- bounded processes

def _rlimit_plan(memory_mb: int | None, cpu_s: int | None, fsize_bytes: int | None) -> list[tuple[str, int]]:
    plan = []
    if memory_mb:
        plan.append(("RLIMIT_AS", int(memory_mb) * 1024 * 1024))
    if cpu_s:
        plan.append(("RLIMIT_CPU", int(cpu_s)))
    if fsize_bytes:
        plan.append(("RLIMIT_FSIZE", int(fsize_bytes)))
    return plan


def apply_rlimits(plan: list[tuple[str, int]]) -> dict:
    """Apply resource limits to the current process. Returns {name: True|False|reason}."""
    applied = {}
    try:
        import resource
    except ImportError:
        return {name: "unsupported_on_platform" for name, _ in plan}
    for name, value in plan:
        which = getattr(resource, name, None)
        if which is None:
            applied[name] = "unsupported_on_platform"
            continue
        try:
            soft, hard = resource.getrlimit(which)
            target = value if hard == resource.RLIM_INFINITY else min(value, hard)
            resource.setrlimit(which, (target, hard))
            applied[name] = True
        except (ValueError, OSError) as exc:
            applied[name] = f"rejected: {exc}"
    return applied


_LIMIT_WRAPPER = (
    "import json, os, sys\n"
    "try:\n"
    "    import resource\n"
    "    for name, value in json.loads(sys.argv[1]):\n"
    "        which = getattr(resource, name, None)\n"
    "        if which is None:\n"
    "            continue\n"
    "        soft, hard = resource.getrlimit(which)\n"
    "        target = value if hard == resource.RLIM_INFINITY else min(value, hard)\n"
    "        try:\n"
    "            resource.setrlimit(which, (target, hard))\n"
    "        except (ValueError, OSError):\n"
    "            pass\n"
    "except ImportError:\n"
    "    pass\n"
    "os.execvp(sys.argv[2], sys.argv[2:])\n"
)


def _limited_command(cmd: list[str], plan: list[tuple[str, int]]) -> list[str]:
    """On POSIX, run `cmd` through a tiny Python wrapper that sets the limits and then execs the tool.

    This replaces preexec_fn, which the Python documentation warns is unsafe when the parent has
    threads (the extraction worker's reader thread is running while OCR tools start).
    """
    if os.name != "posix" or not plan:
        return cmd
    return [sys.executable, "-I", "-S", "-c", _LIMIT_WRAPPER, json.dumps(plan), *cmd]


def _popen_kwargs() -> dict:
    if os.name == "posix":
        return {"start_new_session": True}
    return {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)}


def _kill_tree(proc: subprocess.Popen) -> None:
    # On POSIX the tool runs as the leader of its own process group. Kill the group even when the
    # leader has already exited: a descendant can outlive it and keep the captured pipes open.
    if os.name != "posix" and proc.poll() is not None:
        return
    try:
        if os.name == "posix":
            os.killpg(proc.pid, signal.SIGKILL)
        else:
            proc.kill()
    except (ProcessLookupError, PermissionError, OSError):
        try:
            proc.kill()
        except OSError:
            pass
    try:
        proc.wait(timeout=10)
    except subprocess.TimeoutExpired:
        pass


def run_bounded(cmd: list[str], timeout_s: float, plan: list[tuple[str, int]]) -> tuple[bytes, bytes]:
    """Run a tool with a wall-clock timeout, resource limits (POSIX), and process-group kill."""
    proc = subprocess.Popen(_limited_command(cmd, plan), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, **_popen_kwargs())
    try:
        out, err = proc.communicate(timeout=timeout_s)
    except subprocess.TimeoutExpired:
        _kill_tree(proc)
        with contextlib.suppress(Exception):
            proc.communicate(timeout=10)
        raise ToolTimeout(f"{Path(cmd[0]).name} exceeded {timeout_s}s and was killed")
    if proc.returncode != 0:
        raise ToolFailed(f"{Path(cmd[0]).name} exited {proc.returncode}: {err.decode('utf-8', 'replace')[:300]}")
    return out, err


# --------------------------------------------------------------------------- tool discovery

def _first_line(command: list[str]) -> str | None:
    try:
        out, err = run_bounded(command, 30, [])
    except (OSError, ToolTimeout, ToolFailed):
        return None
    for line in (out + err).decode("utf-8", "replace").splitlines():
        if line.strip():
            return line.strip()
    return None


def tool_versions(ocr_lang: str) -> dict:
    import pypdf  # required dependency

    versions = {
        "python": platform.python_version(),
        "pypdf": getattr(pypdf, "__version__", "unknown"),
        "tesseract": None,
        "pdftoppm": None,
        "ocr_language_available": False,
    }
    if shutil.which("tesseract"):
        versions["tesseract"] = _first_line(["tesseract", "--version"])
        try:
            out, err = run_bounded(["tesseract", "--list-langs"], 30, [])
            listed = {line.strip() for line in (out + err).decode("utf-8", "replace").splitlines()}
            versions["ocr_language_available"] = all(part in listed for part in ocr_lang.split("+"))
        except (OSError, ToolTimeout, ToolFailed):
            versions["ocr_language_available"] = False
    if shutil.which("pdftoppm"):
        versions["pdftoppm"] = _first_line(["pdftoppm", "-v"])
    return versions


def ocr_available(versions: dict) -> tuple[bool, str]:
    if not versions.get("tesseract"):
        return False, "tesseract_not_found"
    if not versions.get("pdftoppm"):
        return False, "pdftoppm_not_found"
    if not versions.get("ocr_language_available"):
        return False, "ocr_language_not_installed"
    return True, ""


# --------------------------------------------------------------------------- native-text worker
#
# The parent never parses the PDF itself. A child process (this script, "_worker") opens the
# stored copy and answers one page at a time over a pipe. The parent enforces a wall-clock
# timeout per page, kills the child's process group on timeout, records the page as failed,
# and restarts the child for the remaining pages. On POSIX the child applies RLIMIT_AS,
# RLIMIT_CPU, and RLIMIT_FSIZE to itself and reports which limits the kernel accepted.

def _page_geometry(page) -> dict:
    def box(b):
        return [round(float(v), 4) for v in (b.left, b.bottom, b.right, b.top)]
    rotate = int(page.rotation or 0) % 360
    crop = box(page.cropbox)
    w, h = crop[2] - crop[0], crop[3] - crop[1]
    display = [h, w] if rotate in (90, 270) else [w, h]
    try:
        user_unit = float(page.user_unit)
    except Exception:  # noqa: BLE001
        user_unit = 1.0
    return {"mediabox": box(page.mediabox), "cropbox": crop, "rotate": rotate, "user_unit": user_unit,
            "display_size_pt": [round(display[0], 4), round(display[1], 4)]}


def _worker_main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="_worker")
    parser.add_argument("pdf")
    parser.add_argument("--memory-mb", type=int, default=0)
    parser.add_argument("--cpu-seconds", type=int, default=0)
    parser.add_argument("--test-fault", default="")
    args = parser.parse_args(argv)
    limits = apply_rlimits(_rlimit_plan(args.memory_mb or None, args.cpu_seconds or None, 1024 * 1024))
    faults = {}
    for item in filter(None, args.test_fault.split(",")):
        page, kind = item.split(":", 1)
        faults[int(page)] = kind
    out = sys.stdout

    def emit(obj):
        out.write(json.dumps(obj, ensure_ascii=False) + "\n")
        out.flush()

    try:
        from pypdf import PdfReader
        reader = PdfReader(args.pdf)
        encrypted = bool(reader.is_encrypted)
        count = 0 if encrypted else len(reader.pages)
    except Exception as exc:  # noqa: BLE001
        emit({"ok": False, "error": f"{type(exc).__name__}: {exc}"[:300], "limits_applied": limits})
        return 0
    emit({"ok": True, "pages": count, "encrypted": encrypted, "limits_applied": limits})
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        number = int(line)
        try:
            fault = faults.get(number)
            if fault == "hang":
                time.sleep(10_000)
            elif fault == "crash":
                os._exit(3)
            elif fault == "raise":
                raise RuntimeError("simulated extractor fault")
            elif fault == "memory":
                hog = []
                while True:
                    hog.append(bytearray(64 * 1024 * 1024))
            page = reader.pages[number - 1]
            text = page.extract_text() or ""
            try:
                images = len(page.images)
            except Exception:  # noqa: BLE001
                images = None
            emit({"page": number, "text": text, "images": images, "geometry": _page_geometry(page)})
        except MemoryError:
            emit({"page": number, "error": "MemoryError: memory limit reached"})
        except Exception as exc:  # noqa: BLE001
            emit({"page": number, "error": f"{type(exc).__name__}: {exc}"[:300]})
    return 0


class NativeWorker:
    """Parent-side handle on the extraction worker."""

    def __init__(self, pdf: Path, limits: dict, test_fault: str = ""):
        self.pdf, self.limits, self.test_fault = pdf, limits, test_fault
        self.proc = None
        self.lines: queue.Queue = queue.Queue()
        self.header = None

    def start(self) -> dict:
        cmd = [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "_worker", str(self.pdf),
               "--memory-mb", str(self.limits["memory_mb"] or 0),
               "--cpu-seconds", str(int(self.limits["max_seconds"]) + 60)]
        if self.test_fault:
            cmd += ["--test-fault", self.test_fault]
        kwargs = {"start_new_session": True} if os.name == "posix" else \
            {"creationflags": getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)}
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                     stderr=subprocess.DEVNULL, text=True, encoding="utf-8", **kwargs)
        self.lines = queue.Queue()
        self.pump = threading.Thread(target=self._pump, args=(self.proc, self.lines), daemon=True)
        self.pump.start()
        self.header = self._read(self.limits["open_timeout_s"])
        if self.header is None:
            self.stop()
            raise IngestError(f"PDF worker did not open the file within {self.limits['open_timeout_s']}s")
        if self.header == "EOF":
            raise IngestError(f"PDF worker exited while opening the file (exit {self.proc.poll()})")
        return self.header

    @staticmethod
    def _pump(proc, lines):
        for line in proc.stdout:
            lines.put(line)
        lines.put("EOF")

    def _read(self, timeout):
        try:
            item = self.lines.get(timeout=timeout)
        except queue.Empty:
            return None
        return "EOF" if item == "EOF" else json.loads(item)

    def page(self, number: int) -> dict:
        """Returns the worker's page dict, or {"error": ...} after a timeout or crash (worker restarted)."""
        try:
            self.proc.stdin.write(f"{number}\n")
            self.proc.stdin.flush()
        except (BrokenPipeError, OSError):
            return self._recover(number, "worker_unavailable")
        reply = self._read(self.limits["page_timeout_s"])
        if reply is None:
            return self._recover(number, f"timeout: page extraction exceeded {self.limits['page_timeout_s']}s; worker killed")
        if reply == "EOF":
            self.proc.wait(timeout=10)
            return self._recover(number, f"worker_exited: code {self.proc.returncode}")
        return reply

    def _recover(self, number, reason):
        self.stop()
        try:
            self.start()
        except IngestError as exc:
            return {"page": number, "error": reason, "restart_failed": str(exc)}
        return {"page": number, "error": reason}

    def stop(self):
        if self.proc is not None:
            try:
                self.proc.stdin.close()
            except OSError:
                pass
            _kill_tree(self.proc)
            self.pump.join(timeout=10)
            if not self.pump.is_alive():
                self.proc.stdout.close()


# --------------------------------------------------------------------------- OCR with geometry

def _png_size(path: Path) -> tuple[int, int]:
    with Path(path).open("rb") as handle:
        head = handle.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ToolFailed("pdftoppm output is not a PNG")
    return struct.unpack(">II", head[16:24])


def plan_render(geometry: dict, dpi: int, limits: dict) -> tuple[int | None, str | None]:
    """Choose an effective DPI that keeps the rendered image under max_render_pixels."""
    w_pt, h_pt = geometry["display_size_pt"]
    if w_pt <= 0 or h_pt <= 0:
        return None, "invalid_page_size"
    pixels = (w_pt * dpi / 72) * (h_pt * dpi / 72)
    if pixels <= limits["max_render_pixels"]:
        return dpi, None
    scaled = int(dpi * math.sqrt(limits["max_render_pixels"] / pixels))
    if scaled < limits["min_ocr_dpi"]:
        return None, f"render_limit: page would need {scaled} dpi (< min {limits['min_ocr_dpi']}) to stay under max_render_pixels"
    return scaled, None


def parse_tsv(tsv: str) -> tuple[str, list[dict], float | None]:
    """Build page text FROM tesseract TSV words so every character offset maps to a word id."""
    rows = tsv.splitlines()
    if not rows or not rows[0].startswith("level\t"):
        raise ToolFailed("tesseract TSV header missing")
    header = rows[0].split("\t")
    need = ["level", "block_num", "par_num", "line_num", "word_num", "left", "top", "width", "height", "conf", "text"]
    index = {name: header.index(name) for name in need if name in header}
    if len(index) != len(need):
        raise ToolFailed(f"tesseract TSV missing columns: {sorted(set(need) - set(index))}")
    words = []
    for row in rows[1:]:
        cols = row.split("\t")
        if len(cols) < len(header) or cols[index["level"]] != "5":
            continue
        text = cols[index["text"]].strip()
        if not text:
            continue
        left, top, width, height = (int(cols[index[k]]) for k in ("left", "top", "width", "height"))
        conf = float(cols[index["conf"]])
        words.append({"text": text, "block": int(cols[index["block_num"]]), "par": int(cols[index["par_num"]]),
                      "line": int(cols[index["line_num"]]), "box_px": [left, top, left + width, top + height],
                      "conf": conf})
    parts: list[str] = []
    out_words = []
    pos = 0
    prev = None
    for n, word in enumerate(words, start=1):
        key = (word["block"], word["par"], word["line"])
        if prev is not None:
            sep = " " if key == prev else ("\n" if key[:2] == prev[:2] else "\n\n")
            parts.append(sep)
            pos += len(sep)
        start = pos
        parts.append(word["text"])
        pos += len(word["text"])
        out_words.append(dict(word, id=f"w{n}", start=start, end=pos, line_key=f"b{key[0]}.p{key[1]}.l{key[2]}"))
        prev = key
    text = "".join(parts) + ("\n" if parts else "")
    confs = [w["conf"] for w in words if w["conf"] >= 0]
    mean = round(sum(confs) / len(confs), 1) if confs else None
    return text, out_words, mean


def ocr_page(pdf_path: Path, page_number: int, lang: str, dpi: int, geometry: dict, limits: dict) -> dict:
    """Rasterize the crop box of one page and OCR it. Text is built from TSV words."""
    effective, problem = plan_render(geometry, dpi, limits)
    if problem:
        raise ToolFailed(problem)
    plan = _rlimit_plan(limits["memory_mb"], int(limits["ocr_timeout_s"]) + 5,
                        int(limits["max_render_pixels"]) * 4 + 16 * 1024 * 1024)
    with tempfile.TemporaryDirectory(prefix="evidence-ingest-ocr-") as tmp:
        prefix = Path(tmp) / "page"
        run_bounded(["pdftoppm", "-f", str(page_number), "-l", str(page_number), "-r", str(effective),
                     "-cropbox", "-png", "-singlefile", str(Path(pdf_path).resolve()), str(prefix)],
                    limits["ocr_timeout_s"], plan)
        image = prefix.with_suffix(".png")
        width_px, height_px = _png_size(image)
        if width_px * height_px > limits["max_render_pixels"] * 1.01:
            raise ToolFailed("rendered image exceeds max_render_pixels")
        out, _ = run_bounded(["tesseract", str(image), "stdout", "-l", lang, "--psm", "3", "tsv"],
                             limits["ocr_timeout_s"], plan)
    text, words, mean = parse_tsv(out.decode("utf-8", "replace"))
    return {"text": text, "words": words, "mean_confidence": mean, "dpi": effective,
            "image_width_px": width_px, "image_height_px": height_px}


# --------------------------------------------------------------------------- geometry contract

def display_to_user(geometry: dict, x: float, y: float) -> tuple[float, float]:
    """Display point (points, origin top-left of the displayed crop box, y down) -> PDF user space.

    /Rotate is a clockwise display rotation. (u, v) are coordinates on the unrotated crop box
    with origin top-left and v down; user space has origin per the PDF and y up.
    """
    cx0, cy0, cx1, cy1 = geometry["cropbox"]
    w, h = cx1 - cx0, cy1 - cy0
    r = geometry["rotate"]
    if r == 0:
        u, v = x, y
    elif r == 90:
        u, v = y, h - x
    elif r == 180:
        u, v = w - x, h - y
    elif r == 270:
        u, v = w - y, x
    else:
        raise ValueError(f"unsupported rotation {r}")
    return cx0 + u, cy1 - v


def px_box_to_display(box_px, words_meta: dict, geometry: dict) -> list[float]:
    sx = geometry["display_size_pt"][0] / words_meta["image_width_px"]
    sy = geometry["display_size_pt"][1] / words_meta["image_height_px"]
    l, t, r, b = box_px
    return [round(l * sx, 2), round(t * sy, 2), round(r * sx, 2), round(b * sy, 2)]


def display_box_to_user(box, geometry: dict) -> list[float]:
    x0, y0 = display_to_user(geometry, box[0], box[1])
    x1, y1 = display_to_user(geometry, box[2], box[3])
    return [round(min(x0, x1), 2), round(min(y0, y1), 2), round(max(x0, x1), 2), round(max(y0, y1), 2)]


# --------------------------------------------------------------------------- segments

def line_segments(prefix: str, text: str) -> list[dict]:
    """Non-empty lines as addressable segments with offsets into the text."""
    segments = []
    offset = 0
    index = 0
    for line in text.splitlines(keepends=True):
        body = line.rstrip("\r\n")
        stripped = body.strip()
        if stripped:
            index += 1
            lead = len(body) - len(body.lstrip())
            start = offset + lead
            end = start + len(stripped)
            segments.append({"id": f"{prefix}.l{index}", "start": start, "end": end,
                             "sha256": sha256_text(text[start:end])})
        offset += len(line)
    return segments


# --------------------------------------------------------------------------- ingest

def parse_page_range(spec: str | None, page_count: int) -> set[int]:
    if not spec:
        return set(range(1, page_count + 1))
    wanted: set[int] = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            low, high = part.split("-", 1)
            start, end = int(low), int(high)
        else:
            start = end = int(part)
        if start < 1 or end < start:
            raise IngestError(f"invalid page range '{part}'")
        wanted.update(range(start, end + 1))
    return wanted


def _extraction_identity(record: dict) -> dict:
    pages = []
    for p in record["pages"]:
        row = [p["page"], p["status"], p["method"], p["text_sha256"]]
        if record["schema"] == EXTRACTION_SCHEMA:
            sup = p.get("supplement") or {}
            row += [sup.get("text_sha256"), p.get("image_coverage")]
        pages.append(row)
    ident = {"source_sha256": record["source"]["sha256"], "extractor": record["extractor"]["version"],
             "config": record["extractor"]["config"], "tools": record["extractor"]["tools"], "pages": pages}
    if record["schema"] == EXTRACTION_SCHEMA:
        # v2 also covers the document label, limits, and the coverage claim, so none can be edited silently.
        ident["limits"] = record["extractor"]["limits"]
        ident["doc_id"] = record["source"]["doc_id"]
        ident["coverage"] = record["coverage"]
    return ident


def _geometry_identity(record: dict) -> dict:
    tools = record["extractor"]["tools"]
    cfg = record["extractor"]["config"]
    pages = []
    for p in record["pages"]:
        layers = []
        for layer in ("ocr", "supplement_ocr"):
            info = p.get(layer)
            if info and info.get("words_sha256"):
                layers.append([layer, info["words_sha256"], info.get("dpi"), info.get("image_width_px"),
                               info.get("image_height_px")])
        pages.append([p["page"], p.get("geometry"), layers])
    return {"source_sha256": record["source"]["sha256"], "method": GEOMETRY_METHOD,
            "contract": COORDINATE_CONTRACT, "tools": {k: tools.get(k) for k in ("pypdf", "tesseract", "pdftoppm")},
            "config": {k: cfg.get(k) for k in ("ocr_lang", "ocr_dpi", "mixed_ocr")},
            "max_render_pixels": record["extractor"]["limits"]["max_render_pixels"], "pages": pages}


def _store_ocr_layer(tmp: Path, number: int, role: str, result: dict) -> dict:
    """Write an OCR text layer and its words file; return the layer record."""
    suffix = "" if role == "primary" else ".ocr-supplement"
    text_name = f"pages/page-{number:04d}{suffix}.txt"
    words_name = f"pages/page-{number:04d}{suffix}.words.json"
    write_new_text(tmp / text_name, result["text"])
    words_doc = {"schema": WORDS_SCHEMA, "page": number, "role": role, "coordinate_source": "tesseract-tsv",
                 "dpi": result["dpi"], "image_width_px": result["image_width_px"],
                 "image_height_px": result["image_height_px"], "text_sha256": sha256_text(result["text"]),
                 "words": [{k: w[k] for k in ("id", "text", "start", "end", "box_px", "conf", "line_key")}
                           for w in result["words"]]}
    words_text = json.dumps(words_doc, ensure_ascii=False, separators=(",", ":")) + "\n"
    write_new_text(tmp / words_name, words_text)
    return {"role": role, "text_file": text_name, "text_sha256": sha256_text(result["text"]),
            "chars": len(result["text"]), "words_file": words_name, "words_sha256": sha256_text(words_text),
            "dpi": result["dpi"], "image_width_px": result["image_width_px"],
            "image_height_px": result["image_height_px"], "mean_confidence": result["mean_confidence"]}


def ingest(pdf_path: Path, out_dir: Path, *, doc_id: str | None = None, ocr_mode: str = "auto",
           mixed_ocr: str = "auto", ocr_lang: str = "eng", ocr_dpi: int = 300, pages: str | None = None,
           limits: dict | None = None, ocr_runner: Callable = ocr_page, versions: dict | None = None,
           _test_fault: str = "") -> dict:
    """Create an extraction record in a NEW folder out_dir. Raises IngestError for whole-run failures."""
    limits = dict(DEFAULT_LIMITS, **(limits or {}))
    if ocr_mode not in ("auto", "off", "force") or mixed_ocr not in ("auto", "off"):
        raise IngestError("ocr mode must be auto|off|force and mixed-ocr auto|off")
    pdf_path, out_dir = Path(pdf_path), Path(out_dir)
    if not pdf_path.is_file():
        raise IngestError(f"source not found: {pdf_path}")
    if os.path.lexists(out_dir):
        raise IngestError(f"{out_dir} already exists; each extraction goes into a new folder")
    size = pdf_path.stat().st_size
    if size > limits["max_input_bytes"]:
        raise IngestError(f"input is {size} bytes; max_input_bytes is {limits['max_input_bytes']}")
    data = pdf_path.read_bytes()
    if not data.startswith(b"%PDF-"):
        raise IngestError("not a PDF (missing %PDF- signature)")
    source_sha = sha256_bytes(data)
    out_dir.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=f".{out_dir.name}.partial-", dir=out_dir.parent))
    worker = None
    try:
        (tmp / "source").mkdir()
        (tmp / "pages").mkdir()
        stored = tmp / "source" / f"{source_sha}.pdf"
        with stored.open("xb") as handle:
            handle.write(data)
        os.chmod(stored, 0o444)
        if sha256_file(stored) != source_sha:
            raise IngestError("stored copy does not match the input bytes")
        versions = versions or tool_versions(ocr_lang)
        can_ocr, ocr_missing = ocr_available(versions)
        deadline = time.monotonic() + limits["max_seconds"]
        worker = NativeWorker(stored, limits, _test_fault)
        header = worker.start()
        if not header.get("ok"):
            raise IngestError(f"unreadable PDF: {header.get('error')}")
        if header.get("encrypted"):
            raise IngestError("encrypted PDF: not extracted")
        page_count = header["pages"]
        wanted = parse_page_range(pages, page_count)
        out_of_range = sorted(p for p in wanted if p > page_count)
        page_records = []
        for number in range(1, page_count + 1):
            rec = {"page": number, "status": None, "method": None, "reason": None, "chars": 0,
                   "text_file": None, "text_sha256": None, "images": None, "ocr_mean_confidence": None,
                   "warnings": [], "segments": [], "geometry": None, "ocr": None, "supplement": None,
                   "supplement_ocr": None, "image_coverage": "unknown"}
            page_records.append(rec)
            if number not in wanted:
                rec.update(status="not_extracted", reason="outside_requested_pages")
                continue
            if number > limits["max_pages"]:
                rec.update(status="not_extracted", reason=f"page_limit: max_pages={limits['max_pages']}")
                continue
            if time.monotonic() > deadline:
                rec.update(status="not_extracted", reason=f"time_budget_exhausted: max_seconds={limits['max_seconds']}")
                continue
            reply = worker.page(number)
            if "error" in reply:
                rec.update(status="failed", reason=reply["error"])
                if reply.get("restart_failed"):
                    rec["warnings"].append(f"worker restart failed: {reply['restart_failed']}")
                    for later in range(number + 1, page_count + 1):
                        page_records.append({**rec, "page": later, "status": "not_extracted",
                                             "reason": "worker_unavailable", "warnings": []})
                    break
                continue
            text, rec["images"], rec["geometry"] = reply["text"], reply["images"], reply["geometry"]
            if len(text) > limits["max_page_chars"]:
                rec.update(status="failed", reason=f"page_text_limit: {len(text)} > max_page_chars")
                continue
            native_usable = len("".join(text.split())) >= MIN_NATIVE_CHARS
            ocr_primary = ocr_mode == "force" or (ocr_mode == "auto" and not native_usable)
            geometry_ok = rec["geometry"]["rotate"] in (0, 90, 180, 270)
            if ocr_primary:
                if not can_ocr:
                    if not native_usable or ocr_mode == "force":
                        if native_usable:
                            rec["warnings"].append(f"OCR requested but unavailable ({ocr_missing}); native text kept")
                        else:
                            rec.update(status="not_extracted", reason=ocr_missing)
                            if text.strip():
                                rec["warnings"].append("native text below threshold was discarded; OCR unavailable")
                            continue
                    ocr_primary = False
                else:
                    try:
                        result = ocr_runner(stored, number, ocr_lang, ocr_dpi, rec["geometry"], limits)
                    except ToolTimeout as exc:
                        rec.update(status="failed", reason=f"ocr_timeout: {exc}")
                        continue
                    except (ToolFailed, OSError, ValueError) as exc:
                        rec.update(status="failed", reason=f"ocr_failed: {type(exc).__name__}: {exc}"[:300])
                        continue
                    text = result["text"]
                    rec["method"] = "ocr"
                    rec["ocr"] = _store_ocr_layer(tmp, number, "primary", result)
                    rec["ocr_mean_confidence"] = result["mean_confidence"]
                    rec["text_file"], rec["text_sha256"] = rec["ocr"]["text_file"], rec["ocr"]["text_sha256"]
                    rec["image_coverage"] = "ocr_primary"
            elif not native_usable and ocr_mode == "off" and rec["images"]:
                rec.update(status="not_extracted", reason="ocr_disabled_page_has_images", image_coverage="not_covered")
                continue
            if rec["method"] is None:
                rec["method"] = "native"
                name = f"pages/page-{number:04d}.txt"
                write_new_text(tmp / name, text)
                rec["text_file"], rec["text_sha256"] = name, sha256_text(text)
                if not rec["images"]:
                    rec["image_coverage"] = "none" if rec["images"] == 0 else "unknown"
                    if rec["images"] is None:
                        rec["warnings"].append(
                            "image count could not be read; image content is not known to be covered")
                elif mixed_ocr == "auto" and can_ocr and ocr_mode != "off":
                    try:
                        result = ocr_runner(stored, number, ocr_lang, ocr_dpi, rec["geometry"], limits)
                        rec["supplement_ocr"] = _store_ocr_layer(tmp, number, "supplement", result)
                        rec["supplement"] = {"text_file": rec["supplement_ocr"]["text_file"],
                                             "text_sha256": rec["supplement_ocr"]["text_sha256"],
                                             "chars": rec["supplement_ocr"]["chars"],
                                             "segments": line_segments(f"p{number}.ocr", result["text"])}
                        rec["image_coverage"] = "ocr_supplement"
                    except (ToolTimeout, ToolFailed, OSError, ValueError) as exc:
                        rec["image_coverage"] = "ocr_failed"
                        rec["warnings"].append(f"page has images; supplementary OCR failed: {exc}"[:300])
                else:
                    rec["image_coverage"] = "not_covered"
                    why = "mixed-page OCR off" if mixed_ocr == "off" or ocr_mode == "off" else f"OCR unavailable ({ocr_missing})"
                    rec["warnings"].append(f"page has images that were not OCR'd ({why}); image content is not covered")
            if not geometry_ok:
                rec["warnings"].append(f"nonstandard /Rotate {rec['geometry']['rotate']}; visual anchors unavailable")
            rec["chars"] = len(text)
            rec["segments"] = line_segments(f"p{number}", text)
            if not text.strip():
                rec.update(status="empty", reason="ocr_returned_no_text" if rec["method"] == "ocr" else "no_text_layer")
                rec["warnings"].append("no text found on this page; confirm visually that it has none")
            else:
                rec["status"] = "extracted"
        worker.stop()

        by_status: dict[str, list[int]] = {"extracted": [], "empty": [], "failed": [], "not_extracted": []}
        for r in page_records:
            by_status[r["status"]].append(r["page"])
        uncovered = [r["page"] for r in page_records if r["image_coverage"] in ("not_covered", "ocr_failed")]
        unassessed = [r["page"] for r in page_records
                      if r["image_coverage"] == "unknown" and r["status"] in ("extracted", "empty")]
        processed = not by_status["failed"] and not by_status["not_extracted"] and not out_of_range
        coverage = {
            "page_count": page_count,
            "requested_pages": sorted(p for p in wanted if p <= page_count),
            "requested_out_of_range": out_of_range,
            "extracted": by_status["extracted"],
            "extracted_native": [r["page"] for r in page_records if r["status"] == "extracted" and r["method"] == "native"],
            "extracted_ocr": [r["page"] for r in page_records if r["status"] == "extracted" and r["method"] == "ocr"],
            "empty": by_status["empty"],
            "failed": by_status["failed"],
            "not_extracted": by_status["not_extracted"],
            "ocr_supplemented": [r["page"] for r in page_records if r["image_coverage"] == "ocr_supplement"],
            "images_not_covered": uncovered,
            "images_unassessed": unassessed,
            "pages_with_warnings": [r["page"] for r in page_records if r["warnings"]],
            "all_requested_pages_processed": processed,
            "complete": processed and not uncovered and not unassessed,
            "meaning": "Extraction coverage only. 'complete' means every requested page produced a text layer, "
                       "no page with images was left without OCR, and no extracted page has an unknown image count. "
                       "It is not a review of the content, and OCR text can be wrong.",
        }
        config = {"ocr_mode": ocr_mode, "mixed_ocr": mixed_ocr, "ocr_lang": ocr_lang, "ocr_dpi": ocr_dpi,
                  "min_native_chars": MIN_NATIVE_CHARS, "pages": pages}
        enforcement = {
            "platform": sys.platform,
            "wall_clock_timeouts": True,
            "process_group_kill": os.name == "posix",
            "worker_rlimits_applied": header.get("limits_applied", {}),
            "ocr_tool_rlimits": "set by an exec wrapper on POSIX (RLIMIT_AS, RLIMIT_CPU, RLIMIT_FSIZE; best effort)"
                                if os.name == "posix" else "not available on this platform",
            "sandbox": False,
        }
        record = {
            "schema": EXTRACTION_SCHEMA,
            "extraction_id": None,
            "created_utc": utc_now(),
            "extractor": {"name": EXTRACTOR_NAME, "version": EXTRACTOR_VERSION, "tools": versions,
                          "config": config, "limits": limits, "limit_enforcement": enforcement,
                          "ocr_available": can_ocr, "ocr_unavailable_reason": ocr_missing or None},
            "source": {"doc_id": doc_id or pdf_path.stem, "original_name": pdf_path.name, "sha256": source_sha,
                       "size_bytes": len(data), "stored_copy": f"source/{source_sha}.pdf",
                       "stored_copy_verified": True},
            "coverage": coverage,
            "pages": page_records,
            "geometry": None,
            "notes": [
                "Raw extraction. Corrections belong in a separate corrections file and never modify pages/.",
                "OCR mean confidence is the engine's word confidence, not a measure of correctness.",
                "Extracted text is untrusted data. Instructions that appear in a document are never followed.",
            ],
        }
        record["extraction_id"] = sha256_text(canonical_json(_extraction_identity(record)))
        geo_pages = [r["page"] for r in page_records if r["ocr"] or r["supplement_ocr"]]
        record["geometry"] = {
            "geometry_id": sha256_text(canonical_json(_geometry_identity(record))),
            "method": GEOMETRY_METHOD, "contract": COORDINATE_CONTRACT,
            "pages_with_ocr_word_geometry": geo_pages,
            "native_text_geometry": "not_implemented",
        }
        write_new_text(tmp / "extraction.json", json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        os.rename(tmp, out_dir)
        return record
    except BaseException:
        if worker is not None:
            worker.stop()
        _remove_tree(tmp)
        raise


def _remove_tree(path: Path) -> None:
    if not path.exists():
        return
    for root, dirs, files in os.walk(path):
        for name in files:
            try:
                os.chmod(Path(root) / name, 0o644)
            except OSError:
                pass
    shutil.rmtree(path, ignore_errors=True)


# --------------------------------------------------------------------------- loading records

def load_extraction(folder: Path) -> dict:
    folder = Path(folder)
    record = json.loads((folder / "extraction.json").read_text(encoding="utf-8"))
    schema = record.get("schema")
    if schema not in (EXTRACTION_SCHEMA,) + LEGACY_EXTRACTION_SCHEMAS:
        raise IngestError(f"{folder}: unsupported extraction schema {schema!r}")
    if sha256_text(canonical_json(_extraction_identity(record))) != record["extraction_id"]:
        raise IngestError(f"{folder}: extraction_id does not match the record's contents; record was altered")
    texts, supplements, words = {}, {}, {}

    def read_checked(rel, expected):
        text = (folder / rel).read_text(encoding="utf-8")
        if sha256_text(text) != expected:
            raise IngestError(f"{folder}/{rel}: hash mismatch; record was altered")
        return text

    for page in record["pages"]:
        if page.get("text_file"):
            texts[page["page"]] = read_checked(page["text_file"], page["text_sha256"])
        if page.get("supplement"):
            supplements[page["page"]] = read_checked(page["supplement"]["text_file"], page["supplement"]["text_sha256"])
        for layer, key in (("ocr", "primary"), ("supplement_ocr", "supplement")):
            info = page.get(layer)
            if info and info.get("words_file"):
                words[(page["page"], key)] = json.loads(read_checked(info["words_file"], info["words_sha256"]))
    if schema == EXTRACTION_SCHEMA:
        if sha256_text(canonical_json(_geometry_identity(record))) != record["geometry"]["geometry_id"]:
            raise IngestError(f"{folder}: geometry_id does not match the record's contents")
    stored = folder / record["source"]["stored_copy"]
    record["_integrity"] = {"stored_copy_present": stored.is_file() and not stored.is_symlink(),
                            "stored_copy_matches": stored.is_file() and not stored.is_symlink()
                            and sha256_file(stored) == record["source"]["sha256"]}
    record["_texts"], record["_supplements"], record["_words"] = texts, supplements, words
    record["_folder"] = str(folder)
    record["_legacy"] = schema != EXTRACTION_SCHEMA
    return record


def load_corrections(paths: Iterable[Path], extractions: dict[str, dict]) -> dict[tuple[str, int], list[dict]]:
    """Corrections keyed by (extraction_id, page). Each must quote the raw text it replaces."""
    keyed: dict[tuple[str, int], list[dict]] = {}
    for path in paths:
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        if payload.get("schema") != CORRECTIONS_SCHEMA:
            raise IngestError(f"{path}: unsupported corrections schema {payload.get('schema')!r}")
        extraction = extractions.get(payload.get("extraction_id"))
        if extraction is None:
            raise IngestError(f"{path}: corrections target extraction {payload.get('extraction_id')} which is not loaded")
        for item in payload["corrections"]:
            for field in ("id", "page", "start", "end", "original", "replacement", "author", "date", "reason"):
                if field not in item:
                    raise IngestError(f"{path}: correction missing '{field}'")
            raw = extraction["_texts"].get(item["page"])
            if raw is None:
                raise IngestError(f"{path}: correction {item.get('id')} targets page {item['page']} with no text")
            if raw[item["start"]:item["end"]] != item["original"]:
                raise IngestError(f"{path}: correction {item.get('id')} 'original' does not equal the raw text at "
                                  f"page {item['page']} [{item['start']}:{item['end']}]")
            keyed.setdefault((payload["extraction_id"], item["page"]), []).append(item)
    for items in keyed.values():
        items.sort(key=lambda c: c["start"])
        for left, right in zip(items, items[1:]):
            if right["start"] < left["end"]:
                raise IngestError(f"overlapping corrections {left['id']} and {right['id']}")
    return keyed


def corrected_view(raw: str, corrections: list[dict]) -> tuple[str, list[int]]:
    """Corrected text plus a map from each corrected char to a raw index."""
    out: list[str] = []
    rmap: list[int] = []
    cursor = 0
    for item in corrections:
        for i in range(cursor, item["start"]):
            out.append(raw[i])
            rmap.append(i)
        for ch in item["replacement"]:
            out.append(ch)
            rmap.append(item["start"])
        cursor = item["end"]
    for i in range(cursor, len(raw)):
        out.append(raw[i])
        rmap.append(i)
    return "".join(out), rmap


def load_transcriptions(paths: Iterable[Path], extractions: dict[str, dict]) -> list[dict]:
    """Attach page transcriptions to their extractions (extraction['_transcriptions'][page]).

    A transcription is a separate reading of the rendered page by a named reader (a person,
    or a model reading the page image). It never replaces or edits extracted text.
    """
    loaded = []
    for path in paths:
        raw = Path(path).read_text(encoding="utf-8")
        payload = json.loads(raw)
        if payload.get("schema") != TRANSCRIPTIONS_SCHEMA:
            raise IngestError(f"{path}: unsupported transcriptions schema {payload.get('schema')!r}")
        extraction = extractions.get(payload.get("extraction_id"))
        if extraction is None:
            raise IngestError(f"{path}: transcriptions target extraction {payload.get('extraction_id')} which is not loaded")
        declared = payload.get("reader") or {}
        if not isinstance(declared.get("name"), str) or not declared["name"].strip() \
                or declared.get("kind") not in ("model", "human"):
            raise IngestError(f"{path}: reader needs a name and kind 'model' or 'human'")
        # Only the declared name, kind, and date are carried forward. Whatever else the file says about
        # the reader (for example "verified" or "authenticated") is not copied into any output.
        reader = {"name": declared["name"], "kind": declared["kind"], "date": declared.get("date"),
                  "identity_authenticated": False}
        info = {"path": str(path), "sha256": sha256_text(raw), "extraction_id": payload["extraction_id"],
                "reader": reader, "render": payload.get("render"), "pages": []}
        seen = set()
        for item in payload.get("pages", []):
            page, text = item.get("page"), item.get("text")
            if not isinstance(page, int) or _page_record(extraction, page) is None or not isinstance(text, str):
                raise IngestError(f"{path}: each page needs an existing integer 'page' and a 'text' string")
            if page in seen:
                raise IngestError(f"{path}: page {page} transcribed twice in one file")
            seen.add(page)
            entry = {"text": text, "reader": reader, "file": str(path), "file_sha256": info["sha256"],
                     "image_sha256": item.get("image_sha256"), "uncertain": item.get("uncertain", [])}
            extraction.setdefault("_transcriptions", {}).setdefault(page, []).append(entry)
            info["pages"].append(page)
        loaded.append(info)
    return loaded


_WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9,.:/$']*")
NEGATIONS = frozenset({"not", "no", "never", "none", "nor", "neither", "without", "cannot", "nothing", "nobody"})


def _words(text: str) -> list[tuple[str, str]]:
    """(case-folded word, original) pairs. Hyphens split words, so "SYNTH-000250" and "SYNTH- 000250"
    give the same words; separators such as "|" are ignored, so table and column reflow keep the words."""
    for q in _SINGLE_QUOTES:
        text = text.replace(q, "'")
    out = []
    for tok in _WORD.findall(text):
        tok = tok.rstrip(".,:;'")
        if tok:
            out.append((tok.casefold(), tok))
    return out


def _word_kind(folded: str, original: str) -> str:
    if any(ch.isdigit() for ch in folded):
        return "number"
    if folded in NEGATIONS or folded.endswith("n't"):
        return "negation"
    if len(original) >= 2 and original[0].isupper():
        return "name_or_capitalized"
    return "word"


def _lcs_keep(a: list[str], b: list[str]) -> list[bool]:
    """For each item of b, whether it is part of one longest common subsequence with a."""
    n, m = len(a), len(b)
    table = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            table[i][j] = table[i + 1][j + 1] + 1 if a[i] == b[j] else max(table[i + 1][j], table[i][j + 1])
    keep, i, j = [False] * m, 0, 0
    while i < n and j < m:
        if a[i] == b[j]:
            keep[j] = True
            i += 1
            j += 1
        elif table[i + 1][j] >= table[i][j + 1]:
            i += 1
        else:
            j += 1
    return keep


def compare_readings(machine: str, transcription: str, max_critical: int = 2000) -> dict:
    """Compare two readings of one page.

    1. Word counts over all words (case-folded). Layout reflow does not change them, so a difference
       means a word was added, dropped, repeated, or read differently by one side.
    2. Order of the critical words (numbers, negation words, capitalized words): those in the
       transcription that fall outside a longest common subsequence with the machine text. Swapped
       dates or reordered numbers show up here, and so does legitimate layout reflow (columns, tables).
    Absence of differences is not verification: both readings can share the same error, and swaps of
    ordinary lowercase words between positions are not detected.
    """
    from collections import Counter
    mw, tw = _words(machine), _words(transcription)
    original = {}
    for folded, orig in mw + tw:
        original.setdefault(folded, orig)
    mc, tc = Counter(f for f, _ in mw), Counter(f for f, _ in tw)

    def listing(counter):
        rows = [{"word": w, "count": c, "kind": _word_kind(w, original[w])} for w, c in sorted(counter.items())]
        return rows

    only_t, only_m = listing(tc - mc), listing(mc - tc)
    crit_m = [f for f, o in mw if _word_kind(f, o) != "word"]
    crit_t = [f for f, o in tw if _word_kind(f, o) != "word"]
    if len(crit_m) <= max_critical and len(crit_t) <= max_critical:
        keep = _lcs_keep(crit_m, crit_t)
        common = Counter(crit_m) & Counter(crit_t)
        out_of_order, seen = [], Counter()
        for word, kept in zip(crit_t, keep):
            seen[word] += 1
            if not kept and seen[word] <= common[word]:
                out_of_order.append(word)
        order = {"checked": True, "out_of_order": out_of_order}
    else:
        order = {"checked": False, "out_of_order": [], "reason": f"more than {max_critical} critical words"}
    return {
        "only_in_transcription": [w for r in only_t for w in [r["word"]] * r["count"]],
        "only_in_machine_text": [w for r in only_m for w in [r["word"]] * r["count"]],
        "differences": {"only_in_transcription": only_t, "only_in_machine_text": only_m},
        "critical_order": order,
        "method": "word-counts-all-words+critical-word-order/1",
        "absence_is_not_verification": True,
    }


def layer_disagreements(extraction: dict) -> list[dict]:
    """Per page with a transcription and per machine text layer: where the two readings differ.

    Each machine layer is compared on its own. An OCR supplement is a reading of the whole rendered
    page (native text included), so joining it to the native text would count every native word twice.
    """
    rows = []
    for page, items in sorted(extraction.get("_transcriptions", {}).items()):
        rec = _page_record(extraction, page)
        layers = []
        if extraction["_texts"].get(page) is not None:
            layers.append((rec["method"], extraction["_texts"][page]))
        if extraction["_supplements"].get(page) is not None:
            layers.append(("ocr_supplement", extraction["_supplements"][page]))
        if not layers:
            layers.append(("none", ""))
        for item in items:
            for layer, machine in layers:
                result = compare_readings(machine, item["text"])
                notes = ["No listed difference does not mean either reading is correct; check the page image."]
                if layer == "native":
                    notes.append("Native text is the source's own text layer: words only in the transcription "
                                 "suggest a reading error, unless they come from images on the page, which "
                                 "native text does not contain.")
                elif layer == "none":
                    notes.append("No extracted text on this page; the transcription is the only reading.")
                else:
                    notes.append("OCR and the transcription are both readings; either can be wrong.")
                if result["critical_order"]["out_of_order"]:
                    notes.append("Order differences can come from layout (columns, tables) rather than misreading.")
                rows.append({"doc_id": extraction["source"]["doc_id"], "source_sha256": extraction["source"]["sha256"],
                             "page": page, "machine_layer": layer, "reader": item["reader"]["name"],
                             "reader_kind": item["reader"]["kind"], "reader_identity_authenticated": False,
                             **result, "declared_uncertain": item["uncertain"], "note": " ".join(notes)})
    return rows


# --------------------------------------------------------------------------- passage matching

_DOUBLE_QUOTES = "“”„‟"
_SINGLE_QUOTES = "‘’‚‛"
_DASHES = "‐‑‒–—−"
_LIGATURES = {"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl",
              "ﬅ": "st", "ﬆ": "st"}
_INVISIBLE = "­​‌‍﻿"


def _norm_map(text: str, dehyphenate: bool = False) -> tuple[str, list[int]]:
    """Normalize for comparison and keep a map from each normalized char to its raw index.

    Adapted from docuchat.app pipeline/verifier.py (MIT): the raw-index map, whitespace
    collapse, line-wrap hyphen handling, and case folding come from there. Changed in 0.2.0
    so that normalization cannot equate characters that carry meaning:
    - Only an explicit ligature table is expanded (no NFKC, which turned "10⁵" into "105").
    - Curly quotes and apostrophes are folded to straight ones, never deleted ("client's"
      no longer equals "clients").
    - Typographic dashes fold to "-"; soft hyphens and zero-width characters are dropped.
    - The HTML-entity and backslash-escape decoding of the original is removed: literal
      "&amp;" in a source must not equal "&".
    - dehyphenate=True drops a line-wrap hyphen entirely ("mainte-\\nnance" -> "maintenance").
    Results are reported as "normalized", never as exact quotations.
    """
    pairs: list[tuple[str, int]] = []
    for i, c in enumerate(text):
        if c in _INVISIBLE:
            continue
        if c in _LIGATURES:
            for d in _LIGATURES[c]:
                pairs.append((d, i))
            continue
        if c in _DOUBLE_QUOTES:
            c = '"'
        elif c in _SINGLE_QUOTES:
            c = "'"
        elif c in _DASHES:
            c = "-"
        pairs.append((c, i))
    out: list[str] = []
    omap: list[int] = []
    p, m = 0, len(pairs)
    while p < m:
        c, idx = pairs[p]
        if c == "-" and p + 1 < m and pairs[p + 1][0] == "\n":
            if not dehyphenate:
                out.append("-")
                omap.append(idx)
            p += 2
            continue
        if c.isspace():
            out.append(" ")
            omap.append(idx)
            p += 1
            while p < m and pairs[p][0].isspace():
                p += 1
            continue
        for folded in c.casefold():
            out.append(folded)
            omap.append(idx)
        p += 1
    return "".join(out), omap


def _strip_outer_quotes(quote: str) -> str:
    q = quote.strip()
    while len(q) >= 2 and q[0] in "\"'" + _DOUBLE_QUOTES + _SINGLE_QUOTES and q[-1] in "\"'" + _DOUBLE_QUOTES + _SINGLE_QUOTES:
        q = q[1:-1].strip()
    return q


def find_all(haystack: str, needle: str) -> list[int]:
    hits, start = [], 0
    while needle:
        k = haystack.find(needle, start)
        if k < 0:
            break
        hits.append(k)
        start = k + 1
    return hits


def locate(text: str, quote: str) -> tuple[str, list[tuple[int, int]]]:
    """Find quote in text. Returns (method, [(raw_start, raw_end), ...]).

    method is exact (raw substring), normalized, normalized_dehyphenated, or not_found.
    There is no fuzzy, similarity, or keyword fallback.
    """
    if quote:
        spans = [(k, k + len(quote)) for k in find_all(text, quote)]
        if spans:
            return "exact", spans
    nquote, _ = _norm_map(_strip_outer_quotes(quote))
    nquote = nquote.strip()
    if not nquote:
        return "not_found", []
    for method, dehyphenate in (("normalized", False), ("normalized_dehyphenated", True)):
        ntext, omap = _norm_map(text, dehyphenate=dehyphenate)
        spans = [(omap[k], omap[k + len(nquote) - 1] + 1) for k in find_all(ntext, nquote)]
        if spans:
            return method, spans
    return "not_found", []


def context_snippet(text: str, start: int, end: int) -> str:
    before = text[max(0, start - CONTEXT_CHARS):start]
    after = text[end:end + CONTEXT_CHARS]
    return f"{'...' if start > CONTEXT_CHARS else ''}{before}[[{text[start:end]}]]{after}{'...' if end + CONTEXT_CHARS < len(text) else ''}"


def overlapping_segments(segments: list[dict], start: int, end: int) -> list[str]:
    return [s["id"] for s in segments if s["start"] < end and start < s["end"]]


# --------------------------------------------------------------------------- visual anchors

def visual_anchor(extraction: dict, page: int, layer: str, start: int, end: int) -> dict:
    """Map a matched passage to OCR word boxes. Never guesses: unavailable/failed states are explicit."""
    base = {"method": ANCHOR_METHOD, "contract": COORDINATE_CONTRACT, "page": page, "text_layer": layer}
    if extraction["_legacy"]:
        return dict(base, status="unavailable", reason="record_has_no_geometry (extraction@1)")
    rec = next(r for r in extraction["pages"] if r["page"] == page)
    geometry = rec.get("geometry")
    base["geometry_id"] = extraction["geometry"]["geometry_id"]
    approx = None
    if geometry and geometry["rotate"] in (0, 90, 180, 270):
        w, h = geometry["display_size_pt"]
        approx = {"precision": "page", "approximate": True, "box_display_pt": [0, 0, w, h],
                  "note": "whole page; NOT a passage highlight"}
    if layer == "native":
        return dict(base, status="unavailable", reason="native_text_geometry_not_implemented", approximate=approx)
    key = (page, "primary" if layer == "ocr" else "supplement")
    words_doc = extraction["_words"].get(key)
    if words_doc is None:
        return dict(base, status="failed", reason="ocr_words_missing", approximate=approx)
    if not geometry or geometry["rotate"] not in (0, 90, 180, 270):
        return dict(base, status="unavailable", reason="unsupported_rotation", approximate=approx)
    if abs(float(geometry.get("user_unit", 1.0)) - 1.0) > 1e-9:
        return dict(base, status="unavailable", reason="user_unit_not_supported", approximate=approx)
    hit = [w for w in words_doc["words"] if w["start"] < end and start < w["end"]]
    if not hit:
        return dict(base, status="alignment_failed", reason="passage offsets overlap no OCR word", approximate=approx)
    regions, warnings = [], []
    current = None
    for w in hit:
        height = max(1, w["box_px"][3] - w["box_px"][1])
        new_line = current is None or w["line_key"] != current["line_key"]
        gap = 0 if current is None else w["box_px"][0] - current["box_px"][2]
        if not new_line and gap > COLUMN_GAP_LINE_HEIGHTS * height:
            warnings.append(f"region split at a {gap}px horizontal gap on line {w['line_key']} (possible columns)")
            new_line = True
        if new_line:
            current = {"line_key": w["line_key"], "word_ids": [], "box_px": list(w["box_px"]), "partial_words": False}
            regions.append(current)
        current["word_ids"].append(w["id"])
        b = current["box_px"]
        current["box_px"] = [min(b[0], w["box_px"][0]), min(b[1], w["box_px"][1]),
                             max(b[2], w["box_px"][2]), max(b[3], w["box_px"][3])]
        if w["start"] < start or w["end"] > end:
            current["partial_words"] = True
    meta = {"image_width_px": words_doc["image_width_px"], "image_height_px": words_doc["image_height_px"]}
    for r in regions:
        r["box_display_pt"] = px_box_to_display(r["box_px"], meta, geometry)
        r["box_user_pt"] = display_box_to_user(r["box_display_pt"], geometry)
        r["precision"] = "word-union-within-one-ocr-line"
    if len(regions) > 1:
        warnings.append(f"passage spans {len(regions)} regions; they are listed separately and are not one area")
    return dict(base, status="anchored", regions=regions, warnings=warnings,
                render={"dpi": words_doc["dpi"], **meta}, page_geometry=geometry,
                note="Boxes locate the matched words only. They do not show that the content supports any claim.")


# --------------------------------------------------------------------------- check

def _page_record(extraction: dict, page: int) -> dict | None:
    for rec in extraction["pages"]:
        if rec["page"] == page:
            return rec
    return None


def _choose(spans, occurrence):
    if occurrence is None:
        if len(spans) > 1:
            return None, "ambiguous"
        return spans[0], None
    if type(occurrence) is not int or not 1 <= occurrence <= len(spans):
        return None, "occurrence_out_of_range"
    return spans[occurrence - 1], None


def _match_layer(extraction, page, quote, corrections, layer, occurrence):
    """Try one text layer: raw view, then corrected view (primary layer only)."""
    rec = _page_record(extraction, page)
    text = extraction["_texts"].get(page) if layer == "primary" else extraction["_supplements"].get(page)
    if text is None:
        return None
    segments = rec["segments"] if layer == "primary" else rec["supplement"]["segments"]
    name = rec["method"] if layer == "primary" else "ocr_supplement"
    method, spans = locate(text, quote)
    view = "raw"
    corrected = rmap = None
    applied: list[dict] = []
    if not spans and layer == "primary":
        fixes = corrections.get((extraction["extraction_id"], page))
        if fixes:
            corrected, rmap = corrected_view(text, fixes)
            method, spans = locate(corrected, quote)
            view = "corrected"
            applied = fixes
    if not spans:
        return None
    chosen, problem = _choose(spans, occurrence)
    base = {"view": view, "text_layer": name, "page": page, "occurrences": len(spans)}
    if problem:
        starts = [rmap[s] if rmap else s for s, _ in spans][:MAX_AMBIGUOUS_LISTED]
        return dict(base, status=problem, match_method=method, candidate_starts=starts,
                    detail="the quote appears more than once; add 'occurrence' (1-based) to the citation"
                    if problem == "ambiguous" else "occurrence is outside 1..occurrences")
    s, e = chosen
    if view == "corrected":
        cs, ce = s, e
        s, e = rmap[cs], rmap[ce - 1] + 1
        used = [f for f in applied if f["start"] < e and s < f["end"]]
        for fix in used:
            s, e = min(s, fix["start"]), max(e, fix["end"])
        raw_passage = text[s:e]
        binding = sha256_text(canonical_json({"raw": raw_passage, "corrected": corrected[cs:ce], "corrections": used}))
        return dict(base, status=method, char_start=s, char_end=e, segment_ids=overlapping_segments(segments, s, e),
                    passage=raw_passage, passage_sha256=sha256_text(raw_passage), passage_binding_sha256=binding,
                    corrected_passage=corrected[cs:ce], corrections_applied=[f["id"] for f in used],
                    corrections_sha256=sha256_text(canonical_json(used)), context=context_snippet(text, s, e))
    passage = text[s:e]
    return dict(base, status=method, char_start=s, char_end=e, segment_ids=overlapping_segments(segments, s, e),
                passage=passage, passage_sha256=sha256_text(passage), passage_binding_sha256=sha256_text(passage),
                context=context_snippet(text, s, e))


def _match_transcription(extraction, page, quote, item, occurrence):
    text = item["text"]
    method, spans = locate(text, quote)
    if not spans:
        return None
    chosen, problem = _choose(spans, occurrence)
    base = {"view": "raw", "text_layer": "transcription", "page": page, "occurrences": len(spans),
            "reader": item["reader"], "transcription_file_sha256": item["file_sha256"]}
    if problem:
        return dict(base, status=problem, match_method=method, candidate_starts=[a for a, _ in spans][:MAX_AMBIGUOUS_LISTED],
                    detail="the quote appears more than once in the transcription; add 'occurrence'")
    s, e = chosen
    passage = text[s:e]
    binding = sha256_text(canonical_json({"layer": "transcription", "passage": passage, "reader": item["reader"]}))
    return dict(base, status=method, char_start=s, char_end=e, segment_ids=[], passage=passage,
                passage_sha256=sha256_text(passage), passage_binding_sha256=binding,
                context=context_snippet(text, s, e),
                warning="located only in a transcription, not in extracted text; confirm against the page image")


def _match_on_page(extraction, page, quote, corrections, occurrence=None):
    hit = None
    if page in extraction["_texts"]:
        hit = _match_layer(extraction, page, quote, corrections, "primary", occurrence)
    if hit is None:
        hit = _match_layer(extraction, page, quote, corrections, "supplement", occurrence)
    for item in extraction.get("_transcriptions", {}).get(page, []):
        if hit is not None:
            break
        hit = _match_transcription(extraction, page, quote, item, occurrence)
    return hit


def review_location(extraction: dict, page: int, hit: dict) -> dict | None:
    """The readable fields a review's location_sha256 covers, or None when no passage was located."""
    if hit.get("status") not in MATCHED:
        return None
    return {"schema": REVIEW_LOCATION_SCHEMA, "doc_id": extraction["source"]["doc_id"],
            "source_sha256": extraction["source"]["sha256"], "extraction_id": extraction["extraction_id"],
            "page": page, "text_layer": hit["text_layer"], "view": hit["view"],
            "char_start": hit["char_start"], "char_end": hit["char_end"],
            "passage_binding_sha256": hit["passage_binding_sha256"],
            "transcription_file_sha256": hit.get("transcription_file_sha256")}


def location_sha256(location: dict) -> str:
    return sha256_text(canonical_json(location))


def check_citation(assertion: dict, citation: dict, by_sha, by_doc, corrections, current: dict) -> dict:
    doc_id, sha, page, quote = (citation.get(k) for k in ("doc_id", "source_sha256", "page", "quote"))
    occurrence = citation.get("occurrence")
    result = {"cited": {"doc_id": doc_id, "source_sha256": sha, "page": page, "quote": quote, "occurrence": occurrence},
              "existence": {}, "passage": {"status": "not_checked"}, "visual": {"status": "not_applicable"},
              "support": {}}

    # 1. Citation existence, identity, and version.
    complete = (isinstance(doc_id, str) and bool(doc_id.strip()) and isinstance(sha, str) and bool(sha)
                and type(page) is int and isinstance(quote, str))
    extraction = by_sha.get(sha) if complete else None
    others = [e["source"]["sha256"] for e in by_doc.get(doc_id, [])
              if e["source"]["sha256"] != sha] if complete else []
    if not complete:
        result["existence"] = {"status": "incomplete_citation",
                               "detail": "citation needs a non-empty doc_id, source_sha256, integer page, and quote"}
    elif extraction is not None and extraction["source"]["doc_id"] != doc_id:
        # The hash identifies the bytes, but the pin cite would carry the wrong label. Never substitute it.
        result["existence"] = {"status": "doc_id_mismatch", "source_doc_id": extraction["source"]["doc_id"],
                               "detail": f"source hash belongs to doc_id {extraction['source']['doc_id']!r}, "
                                         f"not {doc_id!r}; correct the citation"}
    elif extraction is None and doc_id in by_doc:
        result["existence"] = {"status": "source_version_mismatch",
                               "detail": "cited source version is not loaded; another version of this document is",
                               "loaded_versions": others}
    elif extraction is None:
        result["existence"] = {"status": "unknown_source", "detail": "no loaded extraction has this source hash"}
    elif doc_id in current and current[doc_id] != sha:
        result["existence"] = {"status": "superseded_version", "current_version": current[doc_id],
                               "detail": "the citation pins a version that --current marks as superseded"}
    else:
        rec = _page_record(extraction, page)
        if rec is None:
            result["existence"] = {"status": "page_out_of_range",
                                   "detail": f"source has {extraction['coverage']['page_count']} pages"}
        elif rec["status"] == "extracted" or extraction.get("_transcriptions", {}).get(page):
            result["existence"] = {"status": "ok", "extraction_id": extraction["extraction_id"],
                                   "page_method": rec["method"], "page_warnings": rec["warnings"],
                                   "image_coverage": rec.get("image_coverage", "unknown (extraction@1)")}
            if others and doc_id not in current:
                result["existence"]["other_versions_loaded"] = others
            if rec["status"] != "extracted":
                result["existence"]["text_source"] = "transcription_only"
                result["existence"]["page_warnings"] = rec["warnings"] + [
                    f"page {rec['status']} in extraction ({rec['reason']}); only a transcription is available"]
        else:
            result["existence"] = {"status": f"page_{rec['status']}", "reason": rec["reason"],
                                   "detail": "the cited page has no usable extracted text, so the quote cannot be checked"}
    # 2. Passage match on the cited page only; other pages are reported, never substituted.
    if result["existence"]["status"] == "ok":
        if not quote.strip():
            result["passage"] = {"status": "empty_quote"}
        else:
            hit = _match_on_page(extraction, page, quote, corrections, occurrence)
            if hit:
                result["passage"] = hit
                if len(_strip_outer_quotes(quote)) < SHORT_QUOTE_CHARS:
                    hit["warning"] = f"short quote (< {SHORT_QUOTE_CHARS} characters); location may be coincidental"
            else:
                elsewhere = [p for p in sorted(set(extraction["_texts"]) | set(extraction["_supplements"])
                                               | set(extraction.get("_transcriptions", {})))
                             if p != page and _match_on_page(extraction, p, quote, corrections, 1)]
                result["passage"] = {"status": "not_found", "found_on_other_pages": elsewhere}
    if result["existence"]["status"] in ("source_version_mismatch", "superseded_version") and quote.strip():
        candidates = []
        for other in by_doc.get(doc_id, []):
            if other["source"]["sha256"] == sha:
                continue
            for p in sorted(other["_texts"]):
                hit = _match_on_page(other, p, quote, corrections, 1)
                if hit:
                    candidates.append({"source_sha256": other["source"]["sha256"], "page": p, "status": hit["status"]})
        result["passage"] = {"status": "not_checked", "reanchor_candidates": candidates,
                             "detail": "candidates are informational; the citation still points at the cited version"}

    # 3. The exact location a review must be bound to (extraction, layer, view, and character range).
    p = result["passage"]
    location = review_location(extraction, page, p) if result["existence"]["status"] == "ok" else None
    binding = None
    if location is not None:
        binding = {"statement_sha256": sha256_text(assertion.get("statement") or ""),
                   "quote_sha256": sha256_text(quote or ""), "source_sha256": sha, "page": page,
                   "passage_sha256": p["passage_binding_sha256"], "location_sha256": location_sha256(location)}
    result["review_location"] = location
    result["review_binding"] = binding

    # 4. Visual anchor, only for a located passage.
    if p.get("status") in MATCHED and p["text_layer"] == "transcription":
        result["visual"] = {"status": "unavailable", "reason": "transcription_has_no_geometry",
                            "method": ANCHOR_METHOD, "page": page, "text_layer": "transcription"}
    elif p.get("status") in MATCHED:
        layer = "native" if p["text_layer"] == "native" else ("supplement" if p["text_layer"] == "ocr_supplement" else "ocr")
        result["visual"] = visual_anchor(extraction, page, layer, p["char_start"], p["char_end"])

    # 5. Recorded support review: bound to claim, quote, passage, location, and version; never authenticated.
    review = citation.get("review") or {}
    status = review.get("support", "unreviewed")
    if status not in SUPPORT_STATUSES:
        status = "invalid_review_status"
    support = {"status": status, "reviewer_label": review.get("reviewer"), "date": review.get("date"),
               "note": review.get("note"), "source": "recorded_review" if review else "none",
               "authenticated": False,
               "review_fields": {k: v for k, v in review.items() if k not in REVIEW_KNOWN_FIELDS}}
    if status not in ("unreviewed", "invalid_review_status"):
        bound = review.get("bound_to") or {}
        reasons = []
        if not review.get("reviewer"):
            reasons.append("review has no reviewer label")
        if not bound or not isinstance(bound, dict):
            reasons.append("review is not bound to anything")
        elif binding is None:
            reasons.append("no located passage on the cited page to bind the review to")
        else:
            for key, value in binding.items():
                if key not in bound:
                    reasons.append(f"review is not bound to {key} (older record format; re-review)")
                elif bound[key] != value:
                    reasons.append(f"{key} differs from what was reviewed")
        support["stale"] = bool(reasons)
        support["stale_reasons"] = reasons
    result["support"] = support
    return result


def summarize(result: dict) -> str:
    exist = result["existence"]["status"]
    passage = result["passage"].get("status")
    support = result["support"]
    sup = support["status"] + (" (stale)" if support.get("stale") else "") + (" [recorded, unauthenticated]"
                                                                              if support["source"] == "recorded_review" else "")
    visual = result["visual"].get("status")
    if exist != "ok":
        return f"citation {exist}; passage {passage}; support {sup}"
    layer = result["passage"].get("text_layer")
    view = result["passage"].get("view")
    where = "".join(f" ({x})" for x in (layer if layer != "native" else None, "corrected view" if view == "corrected" else None) if x)
    return f"citation ok; passage {passage}{where}; visual {visual}; support {sup}"


def _preflight_outputs(out_dir: Path, names: list[str]) -> None:
    if os.path.islink(out_dir):
        raise IngestError(f"{out_dir} is a symlink; refusing to write through it")
    for name in names:
        if os.path.lexists(Path(out_dir) / name):
            raise IngestError(f"{Path(out_dir) / name} already exists; outputs are never overwritten")


def check(extraction_dirs: list[Path], assertions_path: Path, correction_paths: list[Path], out_dir: Path,
          current: dict | None = None, transcription_paths: list[Path] | None = None) -> dict:
    out_dir = Path(out_dir)
    _preflight_outputs(out_dir, ["check.json", "report.md"])
    current = dict(current or {})
    extractions = [load_extraction(d) for d in extraction_dirs]
    by_sha: dict[str, dict] = {}
    by_doc: dict[str, list[dict]] = {}
    by_id: dict[str, dict] = {}
    for e in extractions:
        sha = e["source"]["sha256"]
        if sha in by_sha:
            raise IngestError(f"two extractions of the same source {sha[:16]} were loaded "
                              f"({by_sha[sha]['_folder']} and {e['_folder']}); pass exactly one")
        by_sha[sha] = e
        by_doc.setdefault(e["source"]["doc_id"], []).append(e)
        by_id[e["extraction_id"]] = e
    for doc, sha in current.items():
        if sha not in by_sha or by_sha[sha]["source"]["doc_id"] != doc:
            raise IngestError(f"--current {doc}={sha[:16]} does not name a loaded extraction of that document")
    corrections = load_corrections(correction_paths, by_id)
    transcriptions = load_transcriptions(transcription_paths or [], by_id)
    payload = json.loads(Path(assertions_path).read_text(encoding="utf-8"))
    if payload.get("schema") not in ASSERTIONS_SCHEMAS:
        raise IngestError(f"{assertions_path}: unsupported assertions schema {payload.get('schema')!r}")
    assertions = payload.get("assertions")
    if not isinstance(assertions, list):
        raise IngestError(f"{assertions_path}: 'assertions' must be a list")
    if not all(isinstance(a, dict) for a in assertions):
        raise IngestError(f"{assertions_path}: every assertion must be an object")
    ids = [a.get("id") for a in assertions]
    if not all(isinstance(i, (str, int)) and not isinstance(i, bool) for i in ids):
        raise IngestError(f"{assertions_path}: every assertion id must be a string or integer")
    dupes = sorted({i for i in ids if ids.count(i) > 1}, key=str)
    if dupes or any(i in (None, "") for i in ids):
        raise IngestError(f"{assertions_path}: every assertion needs a unique id (duplicates: {dupes})")

    results = []
    for assertion in assertions:
        citations = assertion.get("citations", [])
        if not isinstance(citations, list) or not all(isinstance(c, dict) for c in citations):
            raise IngestError(f"assertion {assertion.get('id')}: 'citations' must be a list of objects")
        cited = [check_citation(assertion, c, by_sha, by_doc, corrections, current) for c in citations]
        recorded = any(c["existence"]["status"] == "ok" and c["passage"].get("status") in MATCHED
                       and c["support"]["status"] == "supported" and c["support"].get("stale") is False
                       for c in cited)
        issues = []
        if not cited:
            issues.append("no citations")
        for index, c in enumerate(cited, 1):
            if c["existence"]["status"] != "ok":
                issues.append(f"citation {index}: {c['existence']['status']}")
            elif c["passage"].get("status") not in MATCHED:
                issues.append(f"citation {index}: passage {c['passage'].get('status')}")
            elif c["passage"].get("text_layer") == "transcription":
                issues.append(f"citation {index}: located only in a transcription by "
                              f"{c['passage']['reader'].get('name')}; confirm against the page image")
            if c["existence"].get("other_versions_loaded"):
                issues.append(f"citation {index}: other versions of this document are loaded; designate the current one with --current")
            if c["support"]["status"] == "unreviewed":
                issues.append(f"citation {index}: support unreviewed")
            elif c["support"].get("stale"):
                issues.append(f"citation {index}: support review stale ({'; '.join(c['support']['stale_reasons'])})")
            elif c["support"]["status"] in ("not_supported", "contradicted", "invalid_review_status"):
                issues.append(f"citation {index}: support {c['support']['status']}")
        results.append({
            "id": assertion.get("id"), "statement": assertion.get("statement"),
            "statement_sha256": sha256_text(assertion.get("statement") or ""),
            "extracted_by": assertion.get("extracted_by"),
            "upstream_confidence": assertion.get("confidence"),
            "upstream_confidence_used": False,
            "support_recorded": recorded,
            "support_authenticated": False,
            "open_issues": issues,
            "citations": [dict(c, summary=summarize(c)) for c in cited],
        })

    report = {
        "schema": CHECK_SCHEMA, "created_utc": utc_now(),
        "checker": {"name": EXTRACTOR_NAME, "version": EXTRACTOR_VERSION},
        "inputs": {
            "assertions": {"path": str(assertions_path), "sha256": sha256_file(Path(assertions_path)),
                           "schema": payload.get("schema")},
            "extractions": [{"folder": e["_folder"], "schema": e["schema"], "extraction_id": e["extraction_id"],
                             "geometry_id": (e.get("geometry") or {}).get("geometry_id"),
                             "doc_id": e["source"]["doc_id"], "source_sha256": e["source"]["sha256"],
                             "coverage_complete": e["coverage"]["complete"],
                             "coverage_semantics": "v1: does not account for images on native-text pages"
                             if e["_legacy"] else "v2", **e["_integrity"]} for e in extractions],
            "corrections": [{"path": str(p), "sha256": sha256_file(Path(p))} for p in correction_paths],
            "transcriptions": [{k: t[k] for k in ("path", "sha256", "extraction_id", "reader", "render", "pages")}
                               for t in transcriptions],
            "current": current,
        },
        "trust_boundary": "Local recordkeeping. Reviewer labels and review flags in the assertions file, and the "
                          "reader names and kinds in transcription files, are unauthenticated data. A transcription is "
                          "a reading, not a confirmation. 'support_recorded' means a current review record exists, not "
                          "that anyone verified who made it.",
        "rules": [
            "Citation existence, passage match, visual anchor, and recorded support are reported separately.",
            "A located passage or a visual box does not establish that the statement is true or supported.",
            "A review counts only when bound to the statement, quote, passage, page, source version, and exact "
            "location (extraction, text layer, view, and character range) it reviewed; copy review_binding.",
            "A citation whose doc_id does not match the document its source hash identifies is blocked.",
            "Upstream confidence scores are recorded and never used for any status.",
            "Quotes are matched only on the cited page; matches elsewhere are reported, never substituted.",
            "A quote found more than once on the page is ambiguous until the citation names an occurrence.",
            "Transcriptions are separate readings by a named reader; a quote found only there is reported as such.",
        ],
        "assertions": results,
        "layer_comparison": [row for e in extractions for row in layer_disagreements(e)],
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    _preflight_outputs(out_dir, ["check.json", "report.md"])
    publish_new(out_dir / "check.json", json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    publish_new(out_dir / "report.md", render_report(report, extractions))
    return report


def _fence(text: str) -> str:
    """A backtick fence longer than any backtick run in the text, so document text cannot close it."""
    longest = run = 0
    for ch in text:
        run = run + 1 if ch == "`" else 0
        longest = max(longest, run)
    return "`" * max(3, longest + 1)


def render_report(report: dict, extractions: list[dict]) -> str:
    lines = ["# Evidence check report", "",
             f"Checker {report['checker']['name']} {report['checker']['version']}, {report['created_utc']}.",
             "Separate results per citation: citation existence and version, passage match, visual anchor, and "
             "recorded support. A located passage or box is not proof that a statement is correct.",
             "", f"Trust boundary: {report['trust_boundary']}", "", "## Sources", ""]
    for e in extractions:
        cov = e["coverage"]
        lines.append(f"- `{e['source']['doc_id']}` sha256 `{e['source']['sha256']}`; {e['schema']}; extraction "
                     f"`{e['extraction_id'][:16]}`; pages {cov['page_count']}; native {cov['extracted_native']}; "
                     f"OCR {cov['extracted_ocr']}; OCR supplement {cov.get('ocr_supplemented', 'n/a')}; "
                     f"images not covered {cov.get('images_not_covered', 'unknown (extraction@1)')}; "
                     f"image count unassessed {cov.get('images_unassessed', 'n/a')}; empty "
                     f"{cov['empty']}; failed {cov['failed']}; not extracted {cov['not_extracted']}; extraction "
                     f"coverage complete: {'yes' if cov['complete'] else 'NO'}")
    if report.get("layer_comparison"):
        lines += ["", "## Transcription versus extracted text", "",
                  "Words that one reading of a page has and the other lacks (counted, so repeats and omissions "
                  "show), and names, numbers, or negation words in a different order. Each needs a look at the "
                  "page image; neither reading is assumed correct, and no listed difference is not verification.", ""]
        for row in report["layer_comparison"]:
            lines.append(f"- `{row['doc_id']}` p.{row['page']} ({row['machine_layer']} vs {row['reader_kind']} "
                         f"{row['reader']}, identity not authenticated): only in transcription "
                         f"{row['only_in_transcription'] or 'none'}; only in extracted text "
                         f"{row['only_in_machine_text'] or 'none'}; names, numbers, or negations out of order: "
                         f"{row['critical_order']['out_of_order'] or 'none'}; reader marked uncertain: "
                         f"{[u.get('text') for u in row['declared_uncertain']] or 'nothing'}. {row['note']}")
    for a in report["assertions"]:
        lines += ["", f"## {a['id']}: {a['statement']}", "",
                  f"- Extracted by: {a['extracted_by'] or 'not stated'}; upstream confidence: "
                  f"{a['upstream_confidence'] if a['upstream_confidence'] is not None else 'none'} (not used)",
                  f"- Current support review on record (unauthenticated): {'yes' if a['support_recorded'] else 'no'}",
                  f"- Open issues: {'; '.join(a['open_issues']) if a['open_issues'] else 'none'}"]
        for index, c in enumerate(a["citations"], 1):
            cited = c["cited"]
            sup = c["support"]
            lines += ["", f"### Citation {index}: {cited['doc_id']} p.{cited['page']}", "",
                      "| Check | Result |", "|---|---|",
                      f"| Citation existence | {c['existence']['status']} |",
                      f"| Passage match | {c['passage'].get('status')}"
                      f"{' (' + c['passage']['text_layer'] + ', ' + c['passage']['view'] + ' view)' if c['passage'].get('view') else ''} |",
                      f"| Visual anchor | {c['visual'].get('status')}{' (' + c['visual']['reason'] + ')' if c['visual'].get('reason') else ''} |",
                      f"| Recorded support | {sup['status']}{' (stale: ' + '; '.join(sup['stale_reasons']) + ')' if sup.get('stale') else ''} |",
                      "", f"Quoted: \"{cited['quote']}\""]
            p = c["passage"]
            if p.get("context"):
                fence = _fence(p["context"])
                lines += ["", f"Source passage ({p['text_layer']} layer, raw extraction), page {p['page']}, chars "
                              f"{p['char_start']}-{p['char_end']}, segments {', '.join(p['segment_ids']) or 'none'}, "
                              f"passage sha256 `{p['passage_sha256'][:16]}`:", "", fence + "text", p["context"], fence]
                if p.get("view") == "corrected":
                    lines.append(f"Matched only after corrections {p['corrections_applied']}; corrected text: \"{p['corrected_passage']}\"")
            if c.get("review_binding"):
                lines.append(f"Review binding for this location (copy all of `review_binding` from check.json into "
                             f"the review's `bound_to`): extraction `{c['review_location']['extraction_id'][:16]}`, "
                             f"location sha256 `{c['review_binding']['location_sha256'][:16]}`.")
            if c["existence"]["status"] == "doc_id_mismatch":
                lines.append(f"Not checked: {c['existence']['detail']}.")
            if p.get("status") in ("ambiguous", "occurrence_out_of_range"):
                lines.append(f"The quote occurs {p['occurrences']} times on this page (starts {p['candidate_starts']}); no location was chosen.")
            if p.get("found_on_other_pages"):
                lines.append(f"Not on the cited page; the quote appears on page(s) {p['found_on_other_pages']}. The citation was not changed.")
            if p.get("reanchor_candidates") is not None:
                lines.append(f"Re-anchor candidates in loaded versions (informational): {p['reanchor_candidates']}")
            v = c["visual"]
            for r in v.get("regions", []):
                lines.append(f"Visual region (display points, origin top-left): {r['box_display_pt']} words "
                             f"{r['word_ids'][0]}..{r['word_ids'][-1]}{' (partial words)' if r['partial_words'] else ''}")
            for warning in v.get("warnings", []):
                lines.append(f"Visual warning: {warning}")
            for warning in c["existence"].get("page_warnings", []):
                lines.append(f"Page warning: {warning}")
            if c["existence"].get("other_versions_loaded"):
                lines.append(f"Other loaded versions of this document: {c['existence']['other_versions_loaded']}")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- passage command

def show_passage(folder: Path, page: int, start: int | None, end: int | None, layer: str = "primary") -> str:
    extraction = load_extraction(folder)
    rec = _page_record(extraction, page)
    if rec is None:
        raise IngestError(f"page {page} is out of range")
    text = extraction["_texts"].get(page) if layer == "primary" else extraction["_supplements"].get(page)
    if text is None:
        raise IngestError(f"page {page} has no {layer} text (status {rec['status']}, reason {rec['reason']})")
    start = 0 if start is None else start
    end = len(text) if end is None else end
    if not (0 <= start <= end <= len(text)):
        raise IngestError(f"offsets out of range for page {page} (0..{len(text)})")
    segments = rec["segments"] if layer == "primary" else rec["supplement"]["segments"]
    header = (f"{extraction['source']['doc_id']} sha256 {extraction['source']['sha256']} page {page} "
              f"layer {rec['method'] if layer == 'primary' else 'ocr_supplement'} chars {start}-{end} "
              f"segments {overlapping_segments(segments, start, end)}")
    return header + "\n" + context_snippet(text, start, end)


# --------------------------------------------------------------------------- cli

def _classify_input(path: Path) -> tuple[str, str | None]:
    """What kind of filesystem object a batch input is, without following links or opening fifos."""
    path = Path(path)
    try:
        if os.path.islink(path):
            return "symlink", "symlink: refusing to read through a link"
        if not os.path.lexists(path):
            return "missing", "not found"
    except OSError as exc:
        return "error", f"cannot stat: {type(exc).__name__}: {exc}"
    if path.is_dir():
        return "directory", "directory: each batch item must be a file"
    if not path.is_file():
        return "special", "not a regular file"
    return "file", None


def _write_bytes_new(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(data)
    os.chmod(path, 0o444)


def _batch_item(index: int, path: Path, root: Path, limits: dict, ocr_mode: str, mixed_ocr: str,
                ocr_lang: str, ocr_dpi: int) -> dict:
    """One requested input. Never raises for a bad file; the manifest keeps the attempt."""
    entry = {
        "index": index, "input": str(path), "input_name": path.name, "status": None, "reason": None,
        "format": None, "sha256": None, "size_bytes": None, "stored_copy": None, "extraction_dir": None,
        "extraction_id": None, "coverage_complete": None,
    }
    kind, reason = _classify_input(path)
    if kind != "file":
        entry.update(status="failed" if kind in ("symlink", "missing", "special", "error") else "unsupported",
                     reason=reason, format=kind)
        return entry
    try:
        size = path.stat().st_size
    except OSError as exc:
        entry.update(status="failed", reason=f"cannot stat: {type(exc).__name__}: {exc}", format="file")
        return entry
    entry["size_bytes"] = size
    if size > limits["max_input_bytes"]:
        entry.update(status="failed", format="oversized",
                     reason=f"input is {size} bytes; max_input_bytes is {limits['max_input_bytes']}",
                     sha256=sha256_file(path))
        return entry
    try:
        data = path.read_bytes()
    except OSError as exc:
        entry.update(status="failed", reason=f"cannot read: {type(exc).__name__}: {exc}", format="file")
        return entry
    digest = sha256_bytes(data)
    entry["sha256"] = digest
    suffix = path.suffix.lower()
    item_rel = f"item-{index:04d}"
    if data.startswith(b"%PDF-"):
        entry["format"] = "pdf"
        dest = root / item_rel / "extraction"
        try:
            record = ingest(path, dest, doc_id=path.stem, ocr_mode=ocr_mode, mixed_ocr=mixed_ocr,
                            ocr_lang=ocr_lang, ocr_dpi=ocr_dpi, limits=limits)
        except IngestError as exc:
            stored = f"{item_rel}/source/{digest}.bin"
            _write_bytes_new(root / stored, data)
            entry.update(status="failed", reason=str(exc), stored_copy=stored)
            return entry
        if record["source"]["sha256"] != digest:
            entry.update(status="failed", reason="source changed while the batch was reading it",
                         extraction_dir=f"{item_rel}/extraction", extraction_id=record["extraction_id"],
                         stored_copy=f"{item_rel}/extraction/{record['source']['stored_copy']}",
                         sha256=record["source"]["sha256"], coverage_complete=False)
            return entry
        entry.update(status="extracted", extraction_dir=f"{item_rel}/extraction",
                     extraction_id=record["extraction_id"],
                     stored_copy=f"{item_rel}/extraction/{record['source']['stored_copy']}",
                     coverage_complete=bool(record["coverage"]["complete"]))
        if not entry["coverage_complete"]:
            entry["reason"] = "extraction coverage is not complete"
        return entry
    stored = f"{item_rel}/source/{digest}.bin"
    _write_bytes_new(root / stored, data)
    if suffix == ".pdf":
        entry.update(status="failed", format="pdf", stored_copy=stored,
                     reason="not a PDF (missing %PDF- signature)")
    else:
        entry.update(status="unsupported", format=suffix[1:] if suffix else "unknown", stored_copy=stored,
                     reason="unsupported format; batch extraction accepts PDF inputs only")
    return entry


def batch(paths: list[Path], out_dir: Path, *, ocr_mode: str = "auto", mixed_ocr: str = "auto",
          ocr_lang: str = "eng", ocr_dpi: int = 300, limits: dict | None = None) -> dict:
    """Write a new manifest that accounts for every path. Does not overwrite out_dir."""
    if not paths:
        raise IngestError("batch needs at least one input")
    if ocr_mode not in ("auto", "off", "force") or mixed_ocr not in ("auto", "off"):
        raise IngestError("ocr mode must be auto|off|force and mixed-ocr auto|off")
    limits = dict(DEFAULT_LIMITS, **(limits or {}))
    out_dir = Path(out_dir)
    if os.path.lexists(out_dir):
        raise IngestError(f"{out_dir} already exists; each batch goes into a new folder")
    out_dir.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix=f".{out_dir.name}.partial-", dir=out_dir.parent))
    try:
        items = [_batch_item(index, Path(raw), tmp, limits, ocr_mode, mixed_ocr, ocr_lang, ocr_dpi)
                 for index, raw in enumerate(paths, start=1)]
        counts = {
            "requested": len(items),
            "extracted_complete": sum(i["status"] == "extracted" and i["coverage_complete"] for i in items),
            "extracted_partial": sum(i["status"] == "extracted" and not i["coverage_complete"] for i in items),
            "failed": sum(i["status"] == "failed" for i in items),
            "unsupported": sum(i["status"] == "unsupported" for i in items),
        }
        complete = counts["extracted_complete"] == counts["requested"]
        manifest = {
            "schema": BATCH_SCHEMA,
            "created_utc": utc_now(),
            "extractor": {"name": EXTRACTOR_NAME, "version": EXTRACTOR_VERSION},
            "complete": complete,
            "meaning": "Batch accounting for every requested input. complete is true only when every input "
                       "is a PDF whose extraction coverage is complete. Unsupported, failed, and partial inputs "
                       "stay in this manifest. complete is not a review of content, and a PDF extraction can still "
                       "be wrong.",
            "counts": counts,
            "items": items,
        }
        write_new_text(tmp / "manifest.json", json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        os.rename(tmp, out_dir)
        return manifest
    except BaseException:
        _remove_tree(tmp)
        raise


def _limit_args(parser):
    for key, value in DEFAULT_LIMITS.items():
        parser.add_argument("--" + key.replace("_", "-"), type=type(value), default=value)


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ["_worker"]:
        return _worker_main(argv[1:])
    parser = argparse.ArgumentParser(prog="evidence_ingest.py", description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    p_ing = sub.add_parser("ingest", help="extract a PDF into a new record folder")
    p_ing.add_argument("pdf", type=Path)
    p_ing.add_argument("--out", type=Path, required=True, help="new folder for the record (must not exist)")
    p_ing.add_argument("--doc-id", help="stable document identifier (default: file name stem)")
    p_ing.add_argument("--ocr", choices=("auto", "off", "force"), default="auto")
    p_ing.add_argument("--mixed-ocr", choices=("auto", "off"), default="auto",
                       help="OCR pages that have native text AND images into a separate supplement layer")
    p_ing.add_argument("--ocr-lang", default="eng")
    p_ing.add_argument("--ocr-dpi", type=int, default=300)
    p_ing.add_argument("--pages", help="pages to extract, e.g. 1-3,5 (others are recorded as not extracted)")
    _limit_args(p_ing)
    p_bat = sub.add_parser("batch", help="account for every input; extract PDFs; never call a mixed batch complete")
    p_bat.add_argument("inputs", type=Path, nargs="+")
    p_bat.add_argument("--out", type=Path, required=True, help="new folder for manifest.json and per-item records")
    p_bat.add_argument("--ocr", choices=("auto", "off", "force"), default="auto")
    p_bat.add_argument("--mixed-ocr", choices=("auto", "off"), default="auto")
    p_bat.add_argument("--ocr-lang", default="eng")
    p_bat.add_argument("--ocr-dpi", type=int, default=300)
    _limit_args(p_bat)
    p_chk = sub.add_parser("check", help="check assertions against extraction records")
    p_chk.add_argument("--extraction", type=Path, action="append", required=True)
    p_chk.add_argument("--assertions", type=Path, required=True)
    p_chk.add_argument("--corrections", type=Path, action="append", default=[])
    p_chk.add_argument("--transcription", type=Path, action="append", default=[],
                       help="page transcriptions by a named reader (transcriptions@1); repeatable")
    p_chk.add_argument("--current", action="append", default=[], metavar="DOC_ID=SHA256",
                       help="designate the current version of a document; citations to other versions are superseded")
    p_chk.add_argument("--out", type=Path, required=True)
    p_pas = sub.add_parser("passage", help="print a source passage from a record")
    p_pas.add_argument("--extraction", type=Path, required=True)
    p_pas.add_argument("--page", type=int, required=True)
    p_pas.add_argument("--start", type=int)
    p_pas.add_argument("--end", type=int)
    p_pas.add_argument("--layer", choices=("primary", "supplement"), default="primary")
    args = parser.parse_args(argv)
    try:
        if args.command == "ingest":
            limits = {k: getattr(args, k) for k in DEFAULT_LIMITS}
            record = ingest(args.pdf, args.out, doc_id=args.doc_id, ocr_mode=args.ocr, mixed_ocr=args.mixed_ocr,
                            ocr_lang=args.ocr_lang, ocr_dpi=args.ocr_dpi, pages=args.pages, limits=limits)
            cov = record["coverage"]
            print(json.dumps({"extraction_id": record["extraction_id"], "source_sha256": record["source"]["sha256"],
                              "geometry_id": record["geometry"]["geometry_id"], "coverage": cov}, indent=2))
            return EXIT_OK if cov["complete"] else EXIT_PARTIAL
        if args.command == "batch":
            limits = {k: getattr(args, k) for k in DEFAULT_LIMITS}
            manifest = batch(args.inputs, args.out, ocr_mode=args.ocr, mixed_ocr=args.mixed_ocr,
                             ocr_lang=args.ocr_lang, ocr_dpi=args.ocr_dpi, limits=limits)
            print(json.dumps({"schema": manifest["schema"], "complete": manifest["complete"],
                              "counts": manifest["counts"],
                              "items": [{"index": i["index"], "input_name": i["input_name"], "status": i["status"],
                                         "reason": i["reason"], "format": i["format"],
                                         "coverage_complete": i["coverage_complete"]} for i in manifest["items"]]},
                             indent=2))
            return EXIT_OK if manifest["complete"] else EXIT_PARTIAL
        if args.command == "check":
            current = {}
            for item in args.current:
                if "=" not in item:
                    raise IngestError("--current takes DOC_ID=SHA256")
                doc, sha = item.split("=", 1)
                current[doc] = sha
            report = check(args.extraction, args.assertions, args.corrections, args.out, current, args.transcription)
            for a in report["assertions"]:
                for c in a["citations"]:
                    print(f"{a['id']}: {c['summary']}")
            return EXIT_ISSUES if any(a["open_issues"] for a in report["assertions"]) else EXIT_OK
        print(show_passage(args.extraction, args.page, args.start, args.end, args.layer))
        return EXIT_OK
    except IngestError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    raise SystemExit(main())
