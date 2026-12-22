# Lesson: A test harness must pass on unchanged code before planted defects mean anything

- **Date:** 2026-11-12
- **Scope:** general (testing)
- **Status:** provisional (seen once)
- **Source:** engagement kernel-work, task K-4 (synthetic)

## What happened

A planted-defect script reported every defect caught. The harness could not import the tests, so every run failed, including runs of unchanged code.

## Evidence

- **Verified:** the unchanged code also failed with an import error in the same harness (K-4 log).

## What to do differently

Run the unchanged code through the same command first, and stop unless it passes with a nonzero test count.

## Limits and contrary evidence

Seen once, with Python unittest.
