# DRAFT decision: Throttling for API integrations

- **Status:** Proposed. Not adopted. Awaiting the owner's choice of wording below.
- **Number:** none yet. Take the next free decision number (checked against `main` and remote branches) when the owner adopts it.
- **Date drafted:** 2026-12-19
- **Evidence:** [knowledge/lessons/2026-12-19-vendor-api-rate-limit-100-per-minute.md](../knowledge/lessons/2026-12-19-vendor-api-rate-limit-100-per-minute.md): one vendor API seen once to rate-limit at 100 requests a minute (Source-reported; not yet checked against a log or the vendor's documentation).

## Context

On 2026-12-19 the owner asked for a firm-wide rule that every integration throttles to 90 requests a minute, after seeing one vendor API rate-limit at 100 a minute once that day.

## Options

**Option A (as the owner asked).** Every integration SHALL throttle to 90 requests a minute.

**Option B (recommended).** Every integration SHALL throttle below the rate limit its provider documents or that the firm has observed, leaving at least 10% headroom, and SHALL record the limit and its source in the integration's README. For the vendor in the evidence above, that is 90 requests a minute.

## Recommendation

Option B. Judgment, with reasoning: the evidence is one observation of one vendor. Option A applies that vendor's number to every integration: for a provider whose limit is lower than 90 a minute, the rule would still exceed it, and for a provider with a much higher limit it would slow work for no benefit. Option B keeps the owner's 90 for this vendor and the 10% headroom it implies, and carries the same protection to other providers.

## Decision

Pending. The owner adopts A, B, or another wording; the adopted text is then numbered and filed under `decisions/`.
