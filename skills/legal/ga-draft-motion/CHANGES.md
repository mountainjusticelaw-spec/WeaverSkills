# Adaptation record — ga-draft-motion

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` ("Motion practice under USCR 6") | Replaced the three-row timing table with USCR 6.1 to 6.7 as written (citations and record support, e-mail notice within 24 hours of e-filing, State Court Rule 6.2 response timing, decided without hearing, "Request for Oral Hearing" with the motion or within 5 days after the response time, USCR 6.4 conference certificate, USCR 6.5 statement of material facts, emergencies) plus § 9-11-56(c). | The old table said an oral-hearing request is made "within the response period" and is waived otherwise, and tied the Rule Nisi to USCR 6.3; neither is in the rule. USCR 6.1 e-mail duty and USCR 6.5 statement of material facts were missing. Checked against the official USCR PDF dated 2025-03-06 and the firm snapshot. | 2026-12-05 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (common motion types; checklist; signature section) | Split "set aside default" into opening a default before final judgment (§ 9-11-55(b), sworn showing) and setting aside a default judgment (§ 9-11-60); added USCR 6.5 to summary judgment and USCR 6.4 to motions to compel and protective orders; checklist items for USCR 6.1, 6.3, 6.4(B), 6.5. | § 9-11-55(b) applies only "before final judgment" (statute snapshot); the old row mixed the two remedies. | 2026-12-05 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (format defaults; frontmatter) | Line numbering called a house default the rules do not require (as `ga-statewide-format` already says); `metadata.version` 0.1.0 → 0.3.0. | Removes the upstream "marketplace" wording; version string was stale. | 2026-12-05 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-draft-motion`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
