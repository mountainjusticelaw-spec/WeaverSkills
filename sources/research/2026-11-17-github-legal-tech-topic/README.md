# GitHub `legal-tech` topic sweep — owner-supplied review, checked

- **Input:** `report.md` in this folder. The owner attached it on 2026-11-17 with no instruction; it is stored unchanged (byte-identical to the upload). It is a third pass over the GitHub `legal-tech` topic, prepared for the owner's law office: 1,000 repositories by stars, 22 recommended, 17 to watch.
- **Status of its contents:** source-reported. It is a research input, not an adopted list. Nothing in it was installed or run, by its author or by this check.
- **What was checked here (2026-11-17):** a fresh shallow clone of each top pick, reading the last commit date and the license file. Five were read in more depth: CaseCite and DocuChat earlier the same day (see `sources/tools.md`), and evolsb/claude-legal-skill (`sources/candidates.md`).

## Main correction: "updated" is not "maintained"

The report's "updated" dates come from GitHub's repository `updated_at` field. That field changes with stars and other metadata, not only with code. Its line that 994 of 1,000 repositories were updated in 2026 therefore says little about maintenance. The last commit is the better signal, and for several picks it is much older:

| Repository | Report: "updated" | Verified last commit | License, verified |
|---|---|---|---|
| open-legal-products/mike | 2026-11-16 | 2026-11-16 (`4cbf434`) | AGPL-3.0 |
| thomasunise/casecite | 2026-11-17 | 2026-11-04 (`bf235d4`) | **Split:** Apache-2.0 only on `main` after v1.3.0; every tagged release is Elastic License 2.0 (report says Apache-2.0) |
| janderswag/docuchat.app | 2026-11-13 | **2026-07-12** (`f37a93e`); dormant four months, no real attorney users by its own board brief | MIT, but the macOS app bundles AGPL PyMuPDF |
| oktopeak/clio-mcp | 2026-11-13 | 2026-11-03 (`753da45`) | MIT |
| lawyered0/clio-mcp | 2026-11-05 | 2026-11-05 (`d38aef4`) | MIT |
| JSv4/Python-Redlines | 2026-11-17 | 2026-10-24 (`e639de8`) | MIT |
| kirinccchang/citereview | 2026-10-22 | **2026-05-06** (`d07657c`) | AGPL-3.0 |
| open-agreements/open-agreements | 2026-11-17 | 2026-11-06 (`e8b894a`) | Apache-2.0 (code) |
| Vaquill-AI/open-us-law | 2026-11-14 | 2026-10-31 (`f17f1a8`) | Apache-2.0 (code); data terms not checked here |
| clay-good/vaulytica | 2026-11-08 | 2026-11-16 (`7e74cda`) | MIT |
| stemma-sh/stemma | 2026-11-15 | 2026-11-13 (`141ca3c`) | MIT or Apache-2.0 |
| sure-scale/doc-haus | 2026-11-13 | 2026-11-14 (`b0149a1`) | GPL-3.0 |
| Exculpata/exculpata | 2026-11-12 | 2026-11-17 (`cfb8749`) | Apache-2.0 |
| evolsb/claude-legal-skill | 2026-11-16 | **2026-07-23** (`bca0d2e`); 15 commits | MIT |

## Other points to correct or carry forward

- **Its picks 2 and 3 should drop.** CaseCite (license split, a hosted application to run, its citation check is a negative-wording scan) and DocuChat (dormant, macOS-only) were assessed separately the same day: neither is recommended for adoption now; both supply ideas worth reusing.
- **codearranger/claude-legal** is listed as "watch, licence not asserted". Its `ga-court-docs` plugin was already imported under MIT (B-059, PR #21) and repaired; the report did not know that.
- **lexifina/georgia-law** is the country of Georgia, as the report says. The US state is `lexifina/global-law` under `united-states/georgia` (B-064, B-065).
- **ThomasMoreAI/legal-skills-open** and **shcherbak-ai/contextgem** were assessed earlier (rejected as a source; B-066 prototype).
- **Licensing advice in the report is broadly right but loose:** AGPL obligations reach network use of a *modified* version, so unmodified self-hosting is fine; the report's "only if the firm modifies and distributes" understates the network clause.
- **Vaulytica's "zero privacy risk"** rests on its README's statement that it runs in the browser with no upload. Not verified here; check the network traffic of the hosted page, or run it locally, before using it on client documents.
- **"Pilot with a read-only Clio API key"** (oktopeak/clio-mcp): read-only access is set by the scopes of the Clio developer app the office registers, not by a key type. Creating or changing that app is a Tier 2 access change.
- Every pilot that touches client documents, installs software in the office, or spends money is Tier 2 (AUTHORIZATION.md items 3, 6, 9). The report's suggested order is a proposal for the owner, not a plan this firm has adopted.

## Suggested next step (judgment)

The report's own first three steps are the cheapest and lowest-risk: Vaulytica on a non-client document, Python-Redlines and stemma on a sample redline, citereview on a public brief. Each needs an owner decision before anything touches client material.
