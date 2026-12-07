# Adaptation record — ga-file-packet

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (e-filing section) | Added a WeaverSkills note with e-filing platforms for Fulton, Cobb, and Gwinnett verified 2026-11-17 against court and clerk websites. | Upstream skills contradict each other and two statements are out of date (see INSPECTION.md). | 2026-11-17 | Claude (claude-opus-5-5) |
| 4 | `SKILL.md` (step 1, description) | County platform table rewritten to match the 2026-11-17 note (Fulton Superior: Odyssey eFileGA by standing order; Cobb: PeachCourt plus Tyler; Gwinnett: Odyssey); "Tyler Odyssey backbone" for PeachCourt removed. E-filing mandate stated from § 15-6-11(b)(1) (filings "by an attorney") with the (b)(3)(B) paper-filing exception for non-attorneys; USCR 36.16 named. | The table contradicted the package's own verified note, and the skill told pro se users e-filing was mandatory (Verified: § 15-6-11 on Justia 2025; USCR 36.16 title in the 2025-03-06 official USCR PDF). | 2026-12-07 | Claude (claude-opus-5-5) |
| 5 | `SKILL.md` (steps 2–5, checklist) | "Civil Case Initiation / Disclosure Form" replaced by the civil case filing form of § 9-11-3(b); service rewritten: waiver is § 9-11-4(d) (60-day answer), § 9-11-4.1 is certified process servers, who may serve per § 9-11-4(c), proof within five business days per § 9-11-4(h); unverified portal auto-generation and "/s/" signature claims softened; domestic standing orders marked upstream-asserted, USCR 24.8 seminar by order, USCR 24.2 affidavit served not filed. `metadata.version` 0.1.0 → 0.3.0. | Upstream cited § 9-11-4.1 for acknowledgment/waiver (Verified: firm § 9-11-4 and § 9-11-4.1 snapshots; § 9-11-3(b) on Justia 2025). | 2026-12-07 | Claude (claude-opus-5-5) |
| 6 | `SKILL.md` (step 1, step 3, step 5) | Review fixes: unverified "State courts follow the same scheme by statute" removed; § 15-6-11(e) filing time added (as read by the reviewer); settlement-agreement exception to the USCR 24.2 affidavit and the worksheet on the proposed final judgment added. | Independent review of the 2026-12-07 change; recommendations taken. | 2026-12-07 | Claude (claude-opus-5-5) |
| 7 | `SKILL.md` (description, step 1, step 3) | "File on paper" narrowed to filing in person: § 15-6-11(b)(3)(B) requires a public access terminal only for an attorney or designee and is silent on a non-attorney's filing, so the skill tells the filer to ask the clerk; pauper's affidavit exception (b)(3)(A)(i) added. | Cursor Bugbot on PR #110 said the terminal rule also covers non-attorneys; the 2025 Code text on Justia (read 2026-12-07) applies it only to attorneys and designees, so the finding was partly right ("paper" overstated what the statute says). | 2026-12-07 | Claude (claude-opus-5-5) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-file-packet`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
