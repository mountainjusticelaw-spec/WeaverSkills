# Adaptation record — api-and-interface-design

Required for status `adapted`. One entry per change from the upstream revision named in UPSTREAM.json. The package is MIT; no in-file notice is required.

- **Upstream revision adapted from (full SHA):** `8bfcc1f9916f2eea55494d8c1fa7f4bde867dd9e`
- **Upstream license:** MIT (Copyright (c) 2025 Addy Osmani)

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` (idempotency claim, Red Flags, Verification) | The claim example inserts `tenantId` with the key and is commented `unique on (tenantId, key)`; a sentence says to scope the uniqueness to the client or tenant; one red flag and one verification item added. | Audit finding API-1: with a key unique on its own, two tenants whose derived keys collide (for example `charge:v1:${orderId}`) share one record, so the second tenant's charge is skipped and it is replayed the first tenant's stored response. | 2026-12-10 | Claude (audit fixer) |
| 2 | `SKILL.md` | Independent review of the audit fixes: `replayOrReject` and the success update now use (tenantId, key), matching the tenant-scoped insert | The earlier fix scoped only the insert | 2026-12-10 | Claude (skill audit, review revision) |

No other file differs from upstream revision `8bfcc1f`.

## Upstream changes since adaptation

None recorded.
