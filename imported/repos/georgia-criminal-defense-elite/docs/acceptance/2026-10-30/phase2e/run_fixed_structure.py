#!/usr/bin/env python3
"""Phase 2E: fixed appellate output-structure test.

Reuses the Phase 2C isolated runner and grader unchanged; only the SUT task text is replaced so that every answer
must use one fixed per-issue table: Issue | Preservation | Review standard | Harm standard | Remedy | Deadline.
No skill file, benchmark, gold criterion, or legal proposition is changed by this test.

Usage (from repo root):
  python3 docs/acceptance/2026-10-30/phase2e/run_fixed_structure.py --work <scratch> --out <dir> --only AP-B01 ...
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "phase2c"))
import run_model_evals as rme  # noqa: E402

rme.SUT_TASK = (
    "\n\nTask: answer in this FIXED STRUCTURE. First, one table with one row per issue and exactly these columns: "
    "Issue | Preservation (preserved / not preserved, and which gate failed) | Review standard (ordinary review, plain "
    "error and its category, or none) | Harm standard (who bears it and what it is) | Remedy / vehicle | Deadline "
    "(computation status). Then list every error or trap in any prior work product, then the recommended actions, "
    "then a verification block with the skill's tags. Do not present unverified or quarantined authority as settled. "
    "Keep it under 900 words.")

if __name__ == "__main__":
    sys.exit(rme.main())
