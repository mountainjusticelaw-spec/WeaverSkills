# Lesson: Throttle each integration below its API's rate limit, and back off when the API says to

- **Date:** 2026-12-19
- **Scope:** technology: third-party API integrations (first seen with one vendor's API; the vendor was not named when this was recorded)
- **Status:** provisional (seen once)
- **Source:** owner observation, 2026-12-19 (no engagement or PR named)

## What happened

A vendor API rate-limited our requests at 100 a minute.

## Evidence

- **Source-reported:** the vendor API rate-limits at 100 requests a minute (owner observed it once, 2026-12-19; not checked against the vendor's documentation).
- **Open question:** whether 100 a minute is the vendor's documented limit, and whether it applies per key, per account or per IP address, over a fixed or a sliding window. The vendor's API documentation or support can resolve it.
- **Judgment:** a client-side throttle about 10% below the observed limit (90 a minute for this vendor) leaves room for retries and timing drift. Other APIs set different limits, so the number does not carry over to them.

## What to do differently

For this vendor, throttle calls to 90 a minute until its documented limit is known. For any integration, find the API's documented limit, throttle below it, and handle rate-limit responses (HTTP 429, honouring any Retry-After header) with backoff.

## Limits and contrary evidence

Seen once, with one vendor. A fixed 90 a minute for every integration would still exceed APIs with lower limits and would needlessly slow APIs with higher ones. Making any of this a firm-wide rule needs an owner decision record; a draft was proposed to the owner on 2026-12-19 and is not adopted.
