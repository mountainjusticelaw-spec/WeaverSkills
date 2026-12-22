# Adaptation record — ga-submit-order

- **Upstream revision adapted from (full SHA):** ff9c340dc41afaee282de804db6ef0a481776b4d
- **Upstream license:** MIT (Copyright (c) 2026 codearranger); MIT requires keeping the notice, which `LICENSE` does. Modified files are recorded here.

| # | File | Change | Reason | Date | By |
|---|---|---|---|---|---|
| 1 | `SKILL.md` frontmatter | Moved top-level `version` under `metadata:` as a string. | Frontmatter outside the Agent Skills spec (scripts/validate.py). | 2026-11-17 | Claude (claude-opus-5-5) |
| 2 | `SKILL.md` (## References) | Added a WeaverSkills note that the listed `references/` files were not shipped upstream and must not be cited as consulted. | Upstream lists files that do not exist at the pinned revision; an agent could claim to have read them. | 2026-11-17 | Claude (claude-opus-5-5) |
| 3 | `SKILL.md` (transmittal email) | Added an instruction to copy every other party or counsel of record (by mail where a party has no email) and not to send a proposed order to chambers without copying the other side; template CC line changed to match. | Audit SUB-1: the template copied only opposing counsel, which misses unrepresented parties. | 2026-12-10 | Claude (audit fixer) |
| 4 | `SKILL.md` (description, entry of an order, workflow step 1, transmittal, as-to-form block, after-entry steps); version 0.3.0 | States that an oral ruling has no effect until written, signed and filed (§ 9-11-58(a), (b)); adds the civil case disposition form for final judgments (§ 9-11-58(b), USCR 36.10: who files it, no entry without it, sealed amounts, dispossessory exception); states that appeal and fee-motion clocks run from the filing of the signed judgment (§ 5-6-31, § 5-6-38(a), *Horesh v. DeKinder*), not the form, with cautions: dispossessory appeals in 7 days (§ 44-7-56(b)(1)), a motion for new trial extends the clock only where it is a proper vehicle and not after summary judgment (*Debter v. Stephens*), and discretionary applications (§ 5-6-35); oral rulings: not appealable or as a rule enforceable until entered (*Huffman*), but an existing written order may already bind (*Chatfield*) (narrowed after the Codex review on PR #122); adds the USCR 36.4 preparer block and signature-page rule, the USCR 4.1 ex parte bar, and a rule, stated in the package, that the agent prepares but does not send or file and that only the owner approves each item (decision 0038). | Daily review 2026-12-12: the skill omitted the disposition form, without which the clerk does not enter a final judgment, and the USCR 36.4 preparer block required on every proposed order. | 2026-12-12 | Claude (daily review) |
| 5 | `SKILL.md` | New section "Court orders on AI use"; `metadata.version` 0.3.0 → 0.3.1. | The skill drafts, checks or packages papers for filing and said nothing about court orders on AI use (decision 0049, B-208). | 2026-12-21 | Claude (claude-opus-5-6) |

Upstream-to-local diff: `python3 scripts/upstream.py diff --clone <clone of codearranger/claude-legal> --dest skills/legal/ga-submit-order`.

## Upstream changes since adaptation

None reviewed yet. The repaired defects have not been reported upstream; doing so is an outward communication that needs the owner's approval.
