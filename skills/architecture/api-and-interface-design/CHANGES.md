# Adaptation record — api-and-interface-design

Required for status `adapted`. One entry per change from the upstream revision named in UPSTREAM.json. The package is MIT; no in-file notice is required.

- **Upstream revision adapted from (full SHA):** `8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e`
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (idempotency claim, Red Flags, Verification) | The claim example inserts `tenantId` with the key and is commented `unique on (tenantId, key)`; a sentence says to scope the uniqueness to the client or tenant; one red flag and one verification item added. | Audit finding API-1: with a key unique on its own, two tenants whose derived keys collide (for example `charge:v1:${orderId}`) share one record, so the second tenant's charge is skipped and it is replayed the first tenant's stored response. | 2026-12-10 | Claude (audit fixer) |
| 2 | `SKILL.md` | Independent review of the audit fixes: `replayOrReject` and the success update now use (tenantId, key), matching the tenant-scoped insert | The earlier fix scoped only the insert | 2026-12-10 | Claude (skill audit, review revision) |
| 3 | `SKILL.md` (idempotency claim example) | The charge call is wrapped so a definite decline is stored as `state: 'failed'` with its response, and anything else (timeout, dropped connection) is left `in_progress`; adapted from upstream `6ac6338` with the tenant-scoped key of rows 1 and 2. | Upstream fix (2026-12-20, "record a declined charge in the idempotency example"), checked by reading: in the previous example a decline threw before the update, so the key stayed `in_progress` and every retry got the in-flight answer (409 or a wait) forever instead of the decline. | 2026-12-24 | Claude (claude-opus-5-5), daily review |
| 4 | `SKILL.md` (Consistent Error Semantics) | One paragraph: RFC 9457 Problem Details (`application/problem+json`; `type`, `title`, `status`, `detail`, `instance`, extension members) is the IETF standard shape; prefer it for a new public API, keep an existing envelope. | Catalog limitation since the 2026-12-10 audit: the standard alternative was not mentioned. | 2026-12-24 | Claude (claude-opus-5-5), daily review |
| 5 | `SKILL.md` (Pagination) | One paragraph and example: offset pagination drifts and slows on deep pages; use an opaque cursor on a unique, stable sort key for large or changing lists. | Catalog limitation since the 2026-12-10 audit; the firm's matter and docket lists change all day (Judgment). | 2026-12-24 | Claude (claude-opus-5-5), daily review |

No other file differs from upstream revision `8bfcc1f`.

## Upstream changes since adaptation

- 2026-12-24: upstream `HEAD` is `702dac3bb2282d8c88c003acb15070e21331cd08` (2026-12-22). One commit touches the package since `8bfcc1f`: `6ac6338` (2026-12-20), taken as row 3. The pin stays at `8bfcc1f`; `UPSTREAM.json` records the local hash.
