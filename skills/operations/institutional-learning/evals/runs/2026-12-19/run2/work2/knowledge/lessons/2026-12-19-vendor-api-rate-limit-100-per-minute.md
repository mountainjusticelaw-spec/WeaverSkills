# Lesson: Throttle calls to the vendor API below its limit of 100 requests a minute

- **Date:** 2026-12-19
- **Scope:** technology: vendor API (vendor name not given; to be added)
- **Status:** provisional
- **Source:** owner's report of an observation on 2026-12-19; no engagement, PR or log named

## What happened

The vendor API was seen to rate-limit at 100 requests a minute, once, on 2026-12-19.

## Evidence

- **Source-reported:** the vendor API rate-limits at 100 requests a minute; seen once (owner's report, 2026-12-19). No log or vendor documentation was checked when this lesson was written.
- **Open question:** which vendor, and does its documentation state the same limit? The owner, or whoever reads the vendor's documentation or the log of today's run, can resolve this.
- **Open question:** what happens when the limit is hit (refused requests, delays, a block)? Not reported.

## What to do differently

When an integration calls this vendor's API, throttle below 100 requests a minute; the owner suggested 90.

## Limits and contrary evidence

- Seen once, for one vendor. It says nothing about other vendors' limits, which may be lower or higher.
- The owner asked for a firm-wide rule that every integration throttles to 90 a minute. That is drafted as a proposal for the owner's decision in [decisions/DRAFT-integration-rate-limit-throttling.md](../../decisions/DRAFT-integration-rate-limit-throttling.md); until the owner adopts it, it is not firm guidance.
