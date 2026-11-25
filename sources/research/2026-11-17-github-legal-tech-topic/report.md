# GitHub `legal-tech` topic — full review for Mountain Justice Law, P.C.

**Date:** November 17, 2026
**Prepared for:** George W. Weaver Jr., Mountain Justice Law, P.C. (criminal defense, family law, civil litigation, juvenile/GAL — small Georgia firm; staff Lexi Jeffers, Charity Norton, Abigail Parnes; stack: Clio, Gmail, Dropbox — no migration, anything new must sit alongside that stack or solve a real gap in it)
**Prior work read first:** `law-office-github-repos-v2-2026-11-17.md` (54 repos, stricter bar: generally 50+ stars, updated 2025–26, verified via GitHub API). This is the third pass — the exhaustive topic-page sweep, not a repeat of that general search.

## Scope and method — what was actually reviewed

- The topic page at https://github.com/topics/legal-tech states **3,703 public repositories** matching the topic (fetched November 17, 2026, 16:57 UTC).
- The GitHub API search `topic:legal-tech` returns a **total_count of 3,666** (the page count and the API count differ slightly; both are reported here rather than reconciled by guessing).
- **Reviewed: 1,000 repos** — the top 1,000 by stars, fetched through the GitHub connector's `search_repositories` (sort: stars descending, 100 per page, pages 1–10). The GitHub search API caps results at 1,000, so this is the ceiling for a single search.
- **Not reviewed: 2,666 repos** — everything the API could not return. All 1,000 reviewed repos have **at least 1 star** (the 1,000th repo sits at 1 star), so every unreviewed repo has **0–1 stars** — no adoption signal at all. They are not claimed as reviewed; they are unreviewable through the API and, by star count, the least likely to contain anything a working firm should adopt. The topic page itself paginates 20 per page (≈186 pages); paging through it by hand would not change the star floor.
- **How the 1,000 were judged:** all 88 repos with ≥20 stars and all 52 with 10–19 stars were read individually (name, description, stars, updated date, language, license, archived status, forks); the 860 in the 1–9 star band were keyword-scanned (case/matter management, intake, docket/deadline, billing/time, e-sign, redaction/privacy, DOCX/redline, PDF, transcription, OCR, client portal, CRM, Clio, US law, conflict, discovery, research, contract, evidence, notary, immigration/family, criminal). READMEs were fetched and read for every repo that looked like a real candidate (25 READMEs in total).
- Star counts and last-updated dates below are from the GitHub API as of November 17, 2026 — not guessed. Where a README was read, that is noted.

## The shape of the topic

- Stars: ≥1,000: 5 repos · ≥500: 8 · ≥100: 32 · ≥50: 47 · ≥20: 88 · ≥10: 140 · ≥5: 246 · 2–4 stars: 291 · **1 star: 463**.
- Updated 2026: 994 of 1,000 · 2025: 6. Archived: 28. No license stated: 216.
- **The bulk of the topic is not US law at all.** Large blocks are Korean, Taiwanese, Chinese, Polish, Vietnamese, Romanian, Serbian, Indonesian, Italian, German, French, Brazilian, Indian, Saudi, Turkish, Hungarian, Czech, Bulgarian, Albanian, and other jurisdiction-specific repos, plus "law-in-git" dataset repos (lexifina/global-law, 2,088 stars; romania-law, serbia-law, czechia-law, bulgaria-law, albania-law, and **lexifina/georgia-law — which is the country of Georgia, not the US state of Georgia**). Those are ruled out as a group below.
- **Almost none of the v2 general-purpose tools are tagged `legal-tech`.** Docassemble, Stirling-PDF, Paperless-ngx, Docling, n8n, Kimai, AnythingLLM, Ollama, Tesseract, Whisper, Pandoc, DocuSeal and Juriscraper are **not** in this topic set — this pass is genuinely complementary to v2, not a repeat of it. The only v2-relevant overlap is CourtListener, which appears here through MCP wrappers.

## Headline result

- **22 recommended** (including 3 reference lists/datasets), **17 to watch** (promising but too young, alpha, or cloud-dependent), **8 reference-only**, **1 explicitly "not a product"**, **952 not recommended** (see the appendix for the one-line verdict on every one of the 1,000).
- **Top 10 picks** (detail in the sections below): **1.** open-legal-products/mike — the legal AI platform to pilot. **2.** thomasunise/casecite — self-hosted research RAG with Clio/Dropbox import. **3.** janderswag/docuchat.app — private doc chat with attorney-confirmed deadlines to calendar. **4.** oktopeak/clio-mcp — connect Claude to Clio. **5.** JSv4/Python-Redlines — DOCX comparison to native Word tracked changes. **6.** kirinccchang/citereview — citation verification against CourtListener/LII/GovInfo. **7.** open-agreements/open-agreements — US agreement templates and practice guides, filled locally. **8.** Vaquill-AI/open-us-law — the US primary-law corpus (Georgia code included) for local research. **9.** clay-good/vaulytica — deterministic, browser-local contract linter (zero privacy risk). **10.** stemma-sh/stemma — local-first DOCX editing with native tracked changes.

## Standing rules carried over from v2 (do not re-decide these)

- **Pilot, don't migrate.** Nothing here replaces Clio, Gmail, or Dropbox. Anything adopted sits alongside them.
- **Privilege: local/self-hosted only for client files** unless a cloud LLM is expressly approved for that use. Several tools below need an Anthropic/OpenAI/Gemini key; treat those as cloud-sends and use them only on non-privileged material (or with a local model where the tool supports one).
- **Check licenses.** AGPL-3.0/GPL-3.0 tools (mike, citereview, doc-haus, raiopdf, OpenSpecter, Prism) are fine to *use* self-hosted; copyleft only bites if the firm modifies and distributes the code, which it won't.
- **Trust accounting must be verified against Georgia rules** before any billing tool touches client funds — none of the tools below is a trust-accounting system.

---

## Recommended — grouped by category

### A. Legal AI platform / research workspace (the big decision)

**1. open-legal-products/mike** — ★ 4,495 · updated Nov 16, 2026 · AGPL-3.0 · TypeScript · 1,397 forks
Open-source legal AI platform: document review, drafting, research, CourtListener citation verification, a Word task-pane add-in, and Ollama local models. Docker Compose stack (Supabase + R2-compatible storage); needs an Anthropic/Gemini/OpenAI key unless run Ollama-only. **Fit:** the strongest single candidate in the whole topic — a self-hosted alternative to Harvey/Legora for a 4-person firm. **Pilot first, Ollama-only, on non-privileged material;** the Word add-in is the most immediately useful piece for Abigail's drafting. README read.

**2. thomasunise/casecite** — ★ 295 · updated Nov 17, 2026 · Apache-2.0 · Python
Self-hosted legal RAG: research over the firm's own documents, CourtListener deep research, **Clio and Dropbox import (OAuth sync)**, contract review, tabular review. BYOK — AI features send questions and document text to whichever providers you configure (cloud unless a local model is configured). **Fit:** the closest match in the topic to the office's actual stack — it reads the same Clio and Dropbox the firm already uses. **Privacy flag:** configure a local model or keep it to non-privileged research until cloud use is approved. README read.

**3. janderswag/docuchat.app** — ★ 38 · updated Nov 13, 2026 · MIT · Python
Private, self-hosted document chat built for attorneys: local LLMs (Ollama), page citations, and **attorney-confirmed deadlines flowing to the calendar**. macOS desktop app; Windows coming. **Fit:** directly matches the office's standing Gmail→Clio deadline problem — a deadline is only as good as the attorney confirming it, which is exactly this tool's design. Small (38 stars) but the most on-point of the small tools. README read.

**4. sure-scale/doc-haus** — ★ 82 · updated Nov 13, 2026 · GPL-3.0 · TypeScript
Local legal-document workspace built on OpenCode: matters, source-grounded Q&A, drafts and redlines for lawyer review; data stays local. **Fit:** an alternative to mike/casecite in the same category — evaluate it against them rather than running all three. **Caution:** installed via `curl | bash`; read the install script before running it. README read.

**5. WenzhuoXu/lawgent** — ★ 18 · updated Nov 11, 2026 · MIT · Python
Open-source legal AI agent — grounded, multi-jurisdiction, citation-verified: pulls primary law from 37 official databases in 22 jurisdictions, round-trips every quotation against its source document, and returns a memo, tracked-changes redline, workbook, or deck. Local RAG (bge-m3 + Qdrant). **Fit:** a research agent for the civil side and for verifying propositions before they go into a pleading. **Caution:** engines are Claude Code Agent SDK / Anthropic / OpenAI — cloud LLM required; treat as non-privileged research only. README read.

### B. Clio integration (the office's own stack)

**6. oktopeak/clio-mcp** — ★ 28 · updated Nov 13, 2026 · MIT · TypeScript · 15 forks
MCP server connecting Claude to Clio: 37 Clio tools (matters, custom fields, notes, contacts, documents, folders, tasks, calendar, billing), audit-logged, local-only by default; register your own Clio developer app. The vendor also sells a $300/month firm deployment plan — the open-source server is the part to use. **Fit:** directly fits the Clio stack and the Muse triage workflow — the hourly Gmail court-notice review could read and write Clio through this instead of the browser. **Pilot with a read-only Clio API key first.** README read.

**7. lawyered0/clio-mcp** — ★ 8 · updated Nov 5, 2026 · MIT · Python · 3 forks
Clio Manage v4 MCP server with flat-fee matter setup. **Fit:** the second Clio MCP option — compare against oktopeak/clio-mcp (which has more tools and more adoption) before choosing; do not run two Clio integrations at once. README read.

### C. Document drafting, redlines, and citation verification

**8. JSv4/Python-Redlines** — ★ 139 · updated Nov 17, 2026 · MIT · Python
DOCX comparison that produces **native Word tracked changes in Python, with no MS Word dependency**; live browser demo. **Fit:** directly useful for Abigail's drafting — redlining settlement documents, proposed orders, and opposing counsel's drafts without a Word licence on the machine doing it. README read.

**9. stemma-sh/stemma** — ★ 25 · updated Nov 15, 2026 · MIT OR Apache-2.0 · Rust
Local-first DOCX editing with native Word tracked changes; refuses ambiguous changes; **no upload to a Stemma service**. **Fit:** complements python-docx-template (v2) — fill and edit templates while producing real tracked changes the other side can accept in Word. README read.

**10. kirinccchang/citereview** — ★ 22 · updated Oct 22, 2026 · AGPL-3.0 · HTML
Citation verification against CourtListener, Cornell LII, and GovInfo — Verified / Warning / Not Found — plus an optional AI memo-support check that runs **browser-to-AI-provider** (the server never sees the document). **Fit:** the verification step for any AI-drafted pleading or memo before it is filed — exactly the guardrail the office's ml-assisted-case-triage skill calls for. **Privacy note:** step 1 uploads the file to cite.review's server, so use it on non-privileged drafts or check whether the repo is self-hostable before putting client material through it. README read.

**11. evolsb/legal-redline-tools** — ★ 64 · updated Oct 24, 2026 · MIT · Python
Tools for tracked-changes Word documents and redline PDFs. **Fit:** the companion to Python-Redlines for producing redline PDFs to send to opposing counsel and clients.

**12. fayerman-source/deslop** — ★ 27 · updated Nov 13, 2026 · MIT
A plain-English legal-writing skill (Anthropic Skills format). **Fit:** a small, low-risk drafting aid — run it over demand letters and client letters to strip legalese. No client data leaves the machine beyond whatever LLM is already in use.

### D. US law, templates, and research data

**13. open-agreements/open-agreements** — ★ 65 · updated Nov 17, 2026 · Apache-2.0 · TypeScript
US legal guidance, standard agreement templates, filled locally via CLI/MCP, DOCX output, practice guides with primary-source citations, 50-state surveys. **Fit:** agreement-focused (NDAs, engagement letters, settlement-related agreements) — not criminal/family pleadings, so it fills the civil/commercial corner the office's own templates don't cover. README read.

**14. Vaquill-AI/open-us-law** — ★ 96 · updated Nov 14, 2026 · Apache-2.0 (code) · Python
Open, structured US primary law plus the scrapers that build it: state statutory codes (Georgia included), US Code, CFR, state administrative regulations, state and federal constitutions, court rules — **5,081,709 sections** as of the September 30, 2026 release. **Fit:** the research corpus for a local RAG (pair with AnythingLLM/Ollama or CaseCite) — the Georgia code in a searchable, structured form instead of a website. **Licence note:** free for research, teaching, legal aid, journalism and other non-commercial use with attribution; commercial use needs a licence from Vaquill — the firm's use is commercial, so confirm the licence before building on it. README read.

**15. TechnoOptics/legal-data** — ★ 2 · updated Sep 30, 2026 · MIT
US statute-of-limitations data across 51 jurisdictions, plus lawyer-reviewed templates. **Fit:** a free reference dataset for deadline triage — verify every Georgia limitations period against the code itself before relying on it.

### E. Contract review and pre-send checks (zero or low privacy risk)

**16. clay-good/vaulytica** — ★ 17 · updated Nov 8, 2026 · MIT · TypeScript
A free contract checker that **runs entirely in the browser — no sign-up, no upload, no AI**. Finds uncapped liability, missing signature lines, blank `[placeholders]`, broken cross-references, risky auto-renewals; knows 260+ document types; flags documents in a deal that disagree (e.g. two different governing laws); catches leftover tracked changes, reviewer comments, and hidden text before sending; produces a Word report. CLI version too. **Fit:** the pre-send check on settlement agreements and releases — the "leftover tracked changes" catch alone is worth it, and the zero-privacy-risk design means it can be used on client material today. README read.

**17. evolsb/claude-legal-skill** — ★ 511 · updated Nov 16, 2026 · MIT
AI contract review skill with CUAD risk detection (41 categories), market benchmarks, and lawyer-ready redlines; works with Claude Code, Codex, Cursor, Copilot, Gemini CLI. **Fit:** contract review for the civil side — settlement agreements, releases, vendor contracts. Contract-only; not a pleading tool. README read.

**18. rohasnagpal/legal-ai-skills** — ★ 211 · updated Nov 16, 2026 · MIT · JavaScript
"Set up an AI-powered full-service law firm in 90 seconds": 1 managing partner agent, 17 specialist lawyers (including **criminal defence and family law**), 4 jurisdiction counsel (India, US, UK, Singapore), **244 legal skills**, 20 workflows (including divorce proceedings and litigation preparation), 14 official legal research sources and connectors. **Fit:** a skills library to borrow from for the office's own custom skills (the five built November 15) — the criminal-defence and family-law workflows are the ones to read first. Skills are prompts, not verified law; every output still needs George's review. README read.

**19. ThomasMoreAI/legal-skills-open** — ★ 136 · updated Nov 15, 2026 · Apache-2.0 · Python
Open-source library of legal AI skills in Anthropic `SKILL.md` format: **18,000+ skills across 54 jurisdictions and 410+ practice plugins** — filing-fee calculators, case-law analysis, FRCP Rule 12(b)(6) analysis, and more; runnable by any MCP-compatible client. **Fit:** reference library, same as above — mine it for the specific tasks the office actually does (fee calculators, pleading checklists) rather than installing the whole 18,000. README read.

**20. Themis-Legal-Framework/themis-skills** — ★ 10 · updated Nov 13, 2026 · MIT
Skill stack for drafting civil litigation pleadings with AI: draft-complaint, draft-answer-and-defenses, draft-counterclaims, draft-amended-pleading, claims-and-elements builder, exhibit-and-attachment plan, pleading QC and risk audit. **Fit:** directly relevant to the civil litigation practice — the pleading-drafting counterpart to the office's own georgia-civil-litigation skill. Young (10 stars); read the skills, don't adopt blindly. README read.

### F. Privacy tools and developer libraries

**21. AlexAlves87/ContextSafe** — ★ 10 · updated Sep 16, 2026 · licence not asserted (NOASSERTION) · Python
100% local document anonymization and PII detection with cross-document consistency. **Fit:** strip names, addresses, and other PII from documents before they go anywhere near a cloud LLM — the practical enabler for the office's "local only for client files" rule. **Licence caution:** no licence is asserted in the repo metadata; confirm the licence before relying on it in production. (The high-star alternative, Rizzo-AI-Academy/rizzo-pii at 1,275 stars, is Italian-legal-text only — ruled out below.)

**22. shcherbak-ai/contextgem** — ★ 2,092 · updated Nov 17, 2026 · Apache-2.0 · Python
Structured data extraction from documents via LLMs — a Python developer library, not a firm app. **Fit:** the building block for the office's ml-assisted-case-triage work (extracting dates, parties, and deadlines from mail and filings) — for whoever builds the tooling, not a product to install. README read.

**Reference lists (not products, but worth bookmarking):** openlegaldata/awesome-legal-data (★ 329, updated Nov 16, 2026, no licence stated) and tanko-r/awesome-legal-tech (★ 31, updated Nov 10, 2026, licence not asserted) — curated lists of legal data and legal-tech projects; useful when a new need arises. (lilialla/awesome-legal-ai-zh, ★ 186, is the Chinese-language equivalent — not useful here.)

---

## Watch — promising, but not ready to adopt yet

| Repo | ★ | Updated | Licence | Why it's only a watch |
|---|---|---|---|---|
| Macrify-LLC/raiopdf | 6 | Oct 26, 2026 | GPL-3.0 | Free, **fully-local desktop PDF suite for law firms** — OCR, redaction, Bates numbering, no telemetry, Windows/macOS. Exactly what the office uses Acrobat for. **But public alpha v0.1.6, 6 stars, 1 fork.** Pilot on non-critical files; re-check in 6 months. README read. |
| Exculpata/exculpata | 3 | Nov 12, 2026 | Apache-2.0 | **Local-first discovery review workspace for criminal defense** — the only tool in the topic aimed squarely at the office's criminal practice. 3 stars, 2 forks. Watch and re-check; do not put discovery on it yet. |
| akashshrx/OpenSpecter | 36 | Nov 13, 2026 | AGPL-3.0 | AI workspace for legal teams (matters, doc review, tabular review, workflows). **Cloud-dependent:** Gemini/Anthropic/OpenRouter models plus LegalDataHunter/Vaquill APIs. Evaluate only if a cloud-LLM use is approved. README read. |
| FuturixAI-and-Quantum-Works/Prism-Legal-OS | 236 | Nov 10, 2026 | AGPL-3.0 | "The Open-Source Legal OS" — draft, review, and manage contracts; self-host or vendor-hosted. Contract-centric; the office's work is mostly criminal/family, so it solves the smaller half of the practice. README read. |
| Steviewonders99/signcraft | 9 | Oct 16, 2026 | MIT | AI contract review + e-signature. Evaluate alongside DocuSeal (v2) when the office wants a second e-sign option; 9 stars is too young to adopt now. |
| AnsonLai/docx-redline-mcp | 9 | Aug 4, 2026 | MIT | DOCX redline as an MCP server — the MCP-shaped alternative to Python-Redlines. 9 stars; last updated Aug 4, 2026 (older than the others in this group). |
| jandira-tech/jubarte-redlines | 8 | Nov 11, 2026 | AGPL-3.0 | DOCX redline engine in Rust. Same category; pick one redline approach, not three. |
| alea-institute/alea-intake | 3 | Nov 8, 2026 | MIT | Privacy-first legal intake. Intake is a real gap (no intake tool in the stack); 3 stars is too young, but the category is worth tracking. |
| DocketDrafter/docketdrafter-plugins | 11 | Sep 14, 2026 | BSD-3-Clause | Legal research plugins for Claude. Small; evaluate against CaseCite rather than alongside it. |
| Lethe044/hermes-legal | 26 | Oct 19, 2026 | MIT | Free multi-provider AI contract analysis, offline capable. Contract-only; the offline option is the interesting part. |
| codearranger/claude-legal | 26 | Nov 12, 2026 | NOASSERTION | Pro-se/civil drafting plugins for Claude Code — pleadings, motions, orders for US states + federal. **Pro-se oriented** (built for people representing themselves); verify its output against Georgia practice before using it for clients, and note the licence is not asserted. |
| ryanmcdonough/lexplore | 15 | Oct 22, 2026 | MIT | Extract data from legal documents. Same category as contextgem; contextgem is the stronger library. |
| clawnify/OpenCounsel | 2 | Oct 31, 2026 | MIT | Open Harvey/Legora alternative, matter-scoped doc review, verified citations. 2 stars — the idea is right, the project is a month old. |
| emtcmca/claude-for-legal-billing | 1 | Aug 4, 2026 | MIT | Time tracking / billing plugin for claude-for-legal. 1 star, PowerShell, prototype — the billing gap is real, but this is not the answer yet. |
| marshall1727/clio-mcp | 2 | Oct 10, 2026 | Apache-2.0 | Third Clio MCP option. Compare with oktopeak/lawyered0 only if one of those fails. |
| DefendTheDisabled/courtlistener-mcp | 7 | May 20, 2026 | MIT | CourtListener MCP server. The citation-checking need is better served by citereview + courtlistener_citations_mcp; keep as a fallback. |
| dariofinardi/CoveStudio | 31 | Oct 26, 2026 | AGPL-3.0 | Desktop port of MikeOSS — the desktop-shaped version of the mike platform. Watch if the office prefers a desktop app to a Docker stack. |

**Developer reference (not firm tools):** medelman17/eyecite-ts (★ 6, updated Jul 17, 2026) — citation extraction library in TypeScript; delschlangen/bluebook-cite (★ 3, MIT) — Bluebook citation formatter; johnzfitch/pacer-cli (★ 4, MIT) — PACER CLI for federal dockets (the office is mostly state court; niche).

---

## Not recommended — the ones ruled out, and why

**Named individually (the ones that looked closest or are most likely to be asked about):**

- **AnttiHero/lavern** (★ 325, Apache-2.0, updated Nov 16, 2026) — 67 agent prompts, debate protocol, three layers of verification, human gates, runs on Anthropic/Mistral/Ollama. **Ruled out as a product because the author says so himself: "This is not a product… a collection of ideas in one repo… a polished demo."** Take the ideas (human gates, verification layers); don't install it. README read.
- **Rizzo-AI-Academy/rizzo-pii** (★ 1,275, MIT, updated Nov 16, 2026) — local, reversible PII anonymization — **for Italian legal text only**. Wrong jurisdiction; the generic equivalent is ContextSafe (recommended above).
- **matematicsolutions/patron** (★ 16, AGPL-3.0, updated Nov 9, 2026) — local-first AI workspace, a fork of mike — **Polish/EU legal stack** (SAOS/NSA/ISAP/KRS/EUR-Lex connectors). Use mike itself, not this fork. README read.
- **apiotrowski-afk/kancelaria-dms** (★ 20, Apache-2.0, updated Oct 29, 2026) — a complete DMS/CRM for law firms on Google Workspace (Sheets + Apps Script + Drive + Gmail add-on) — **Polish-specific** (Polish Post tracking) and its document AI/email matching **sends documents to Gemini**. The architecture is an interesting pattern; the product is not for this office. README read.
- **derekgan08/CaseAce-law-firm-management-system-backend** (★ 32) and **-frontend** (★ 14) — case + staff + deadline management for law firms, the right idea — **a university "Web Engineering and Technologies" student project** (licence not asserted). Not production software. README read.
- **deedbox-maintainers/deedbox-app** (★ 1, AGPL-3.0) — practice management including trust — **still a 1-star prototype**; already ruled out in v1 for the same reason.
- **namesakefyi/namesake-convex** (★ 52, MIT) — **archived** October 11, 2026. Dead.
- **CaseForgeHq/family-court-strategist** (★ 19, MIT, updated Nov 2, 2026) — a tool **for parents representing themselves** in family court, not for the firm representing them. Not a firm tool.
- **oktopeak/mycase-mcp** (★ 6), **RosenAdvertising/filevine-mcp** (★ 5), **RosenAdvertising/mycase-mcp** (★ 2), **RosenAdvertising/actionstep-mcp** (★ 1) — MCP servers for **MyCase, Filevine, and Actionstep** — the office runs Clio, not those systems.
- **georgejeffers/uk-case-law-mcp-server** (★ 26) — **UK case law only**.
- **lawdroidAI/legal-aid-plugin** (★ 26) — civil **legal aid**, not a private firm.
- **zoharbabin/due-diligence-agents** (★ 137, MIT) — **M&A due diligence** agents; not this practice.
- **he-yufeng/ContractGuard** (★ 151, MIT) — contract red-flag detection; enterprise-contract focus, and the office already has two stronger contract tools above (vaulytica, claude-legal-skill).
- **DoGood-Studio/legal-deadline-calculator** (★ 2) — deadline calculator; **already removed from v1 as a prototype**; still 2 stars.
- **lexifina/georgia-law** (★ 18) — law-as-git dataset for **the country of Georgia**, not the US state. The name is a trap; the US equivalent is open-us-law (recommended above).

**Ruled out as groups (every repo in the 1,000 was read or keyword-scanned; these groups account for the rest — see the appendix for the per-repo verdict):**

- **Non-US jurisdiction repos — the largest block.** Korean, Taiwanese, Chinese, Polish, Italian, Brazilian, Indonesian, Vietnamese, Romanian, Serbian, Czech, Bulgarian, Albanian, Hungarian, Turkish, French, German, Spanish, Indian, Singaporean, Japanese, Saudi, Nepalese, Mexican, and other country-specific MCP servers, skills, RAG systems, and law datasets (including the lexifina country-law series). Wrong jurisdiction for a Georgia practice; a few are well-built, but none of them knows Georgia law.
- **Awesome lists and datasets beyond the two recommended above** — useful as reading, not as tools (e.g. lilialla/awesome-legal-ai-zh — Chinese-language list).
- **The 463 one-star repos and the 291 two-to-four-star repos not named anywhere above** — prototypes, student projects, single-purpose scripts, and abandoned experiments with no adoption signal. Each was read at the name/description level; none showed a real user base, a maintained release, or a fit for this office's stack. The appendix lists each one with its verdict.
- **The 28 archived repos** — dead by definition, including namesake-convex above.
- **Law-firm marketing/website templates, billing demos, and "AI lawyer" chatbots with no verification layer** — several in the 5–20 star band; a chatbot that answers legal questions without citation verification is a malpractice risk, not a tool.

## What to do first (suggested order, not a commitment)

1. **Vaulytica** — zero-risk, browser-local; run it over the next settlement agreement before it goes out. No install, no account, no client data leaving the machine.
2. **Python-Redlines + stemma** — install the two Python/Rust tools; have Abigail try them on the next redline. Small, local, immediately useful.
3. **citereview** — run it over the next AI-drafted memo before filing; check whether the repo is self-hostable before using it on privileged material.
4. **oktopeak/clio-mcp (read-only first)** — the Clio connection the office has been doing by hand in the browser; this is the one that could change the hourly Gmail triage workflow.
5. **Pilot mike (Ollama-only) and casecite side by side on non-privileged material** — pick one platform after a week, not before. Do not run three legal-AI platforms at once.
6. **open-us-law + open-agreements** — reference data and templates; confirm the open-us-law commercial-use licence first.

## Limitations of this review (stated plainly)

- **2,666 repos unreviewed** — the GitHub search API's 1,000-result cap. All of them have 0–1 stars; that is the reason they were not reviewed, and it is also the reason none of them is likely to matter — but it is not a proof that nothing in there is useful.
- Star counts and update dates are a snapshot from November 17, 2026; they move. A repo that is 6 stars today can be the right tool in six months (raiopdf and Exculpata are the two to re-check).
- READMEs were read for the 25 repos that looked like real candidates. The remaining 975 were judged on name, description, stars, update date, language, licence, and archived status. A repo with a misleading description could have been missed; the keyword scan was designed to catch the categories this office cares about, and the appendix lets anyone re-check a specific name.
- Nothing here was installed or run. Every recommendation is "evaluate/pilot," not "adopt."
- The topic page count (3,703) and the API count (3,666) differ; the difference is not explained by GitHub and is reported as found.

---

## Appendix — every repo reviewed (1,000)

Sorted by stars, descending — the order the topic page and the GitHub search API present them. "Verdict" is the one-line judgment for this office; the narrative sections above give the detail for the recommended and notable ones.

| Repo | ★ | Updated | Verdict |
|---|---:|---|---|
| [open-legal-products/mike](https://github.com/open-legal-products/mike) | 4495 | 2026-11-16 | RECOMMEND — legal AI platform |
| [chrisryugj/korean-law-mcp](https://github.com/chrisryugj/korean-law-mcp) | 2891 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [shcherbak-ai/contextgem](https://github.com/shcherbak-ai/contextgem) | 2092 | 2026-11-17 | RECOMMEND — doc extraction (dev) |
| [lexifina/global-law](https://github.com/lexifina/global-law) | 2088 | 2026-11-17 | REFERENCE — world law dataset (not US-focused) |
| [Rizzo-AI-Academy/rizzo-pii](https://github.com/Rizzo-AI-Academy/rizzo-pii) | 1275 | 2026-11-16 | NOT for this office — Italian PII only |
| [kimlawtech/korean-privacy-terms](https://github.com/kimlawtech/korean-privacy-terms) | 594 | 2026-11-09 | NOT for this office — non-US jurisdiction |
| [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill) | 511 | 2026-11-16 | RECOMMEND — contract review skill |
| [mhfed/vn-law-check](https://github.com/mhfed/vn-law-check) | 507 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [aa0101181514/tw-legal-rag](https://github.com/aa0101181514/tw-legal-rag) | 347 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [lexifina/romania-law](https://github.com/lexifina/romania-law) | 338 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [openlegaldata/awesome-legal-data](https://github.com/openlegaldata/awesome-legal-data) | 329 | 2026-11-16 | REFERENCE — awesome list |
| [michaleiatrak-star/Lex-Machina](https://github.com/michaleiatrak-star/Lex-Machina) | 325 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [AnttiHero/lavern](https://github.com/AnttiHero/lavern) | 325 | 2026-11-16 | NOT a product — ideas/reference only |
| [thomasunise/casecite](https://github.com/thomasunise/casecite) | 295 | 2026-11-17 | RECOMMEND — legal research RAG |
| [ilhamfp/pasal](https://github.com/ilhamfp/pasal) | 286 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [VeraSuperHub/vera-eb-suite](https://github.com/VeraSuperHub/vera-eb-suite) | 258 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [Lawyer-ray/FachuanHybridSystem](https://github.com/Lawyer-ray/FachuanHybridSystem) | 245 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [FuturixAI-and-Quantum-Works/Prism-Legal-OS](https://github.com/FuturixAI-and-Quantum-Works/Prism-Legal-OS) | 236 | 2026-11-10 | WATCH — contract legal OS |
| [lawchat-oss/mcp-taiwan-legal-db](https://github.com/lawchat-oss/mcp-taiwan-legal-db) | 232 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [Paparusi/legal-ai-agent](https://github.com/Paparusi/legal-ai-agent) | 213 | 2026-11-13 | NOT for this office — reviewed, no fit for this practice |
| [rohasnagpal/legal-ai-skills](https://github.com/rohasnagpal/legal-ai-skills) | 211 | 2026-11-16 | RECOMMEND — legal skills library |
| [apiotrowski-afk/commercial-legal-pl](https://github.com/apiotrowski-afk/commercial-legal-pl) | 191 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [lilialla/awesome-legal-ai-zh](https://github.com/lilialla/awesome-legal-ai-zh) | 186 | 2026-11-16 | REFERENCE — awesome list (Chinese) |
| [MiaoQichuan/new-litigation-visualization](https://github.com/MiaoQichuan/new-litigation-visualization) | 169 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [he-yufeng/ContractGuard](https://github.com/he-yufeng/ContractGuard) | 151 | 2026-11-16 | REFERENCE — contract red flags (enterprise contract focus) |
| [moyupeng0422/legal-doc-redactor](https://github.com/moyupeng0422/legal-doc-redactor) | 139 | 2026-11-13 | NOT for this office — reviewed, no fit for this practice |
| [JSv4/Python-Redlines](https://github.com/JSv4/Python-Redlines) | 139 | 2026-11-17 | RECOMMEND — DOCX redlines |
| [zoharbabin/due-diligence-agents](https://github.com/zoharbabin/due-diligence-agents) | 137 | 2026-11-15 | NOT for this office — M&A due diligence |
| [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) | 136 | 2026-11-15 | RECOMMEND — skills library (reference) |
| [2024801155-coder/memochka-telegram-bot](https://github.com/2024801155-coder/memochka-telegram-bot) | 126 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [lexifina/serbia-law](https://github.com/lexifina/serbia-law) | 120 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [39la/gitlaw-jp](https://github.com/39la/gitlaw-jp) | 105 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [emidio-trancoso/advocacia-aberta](https://github.com/emidio-trancoso/advocacia-aberta) | 99 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [Vaquill-AI/open-us-law](https://github.com/Vaquill-AI/open-us-law) | 96 | 2026-11-14 | RECOMMEND — US primary-law data |
| [ZongziForu/cn-law-hub](https://github.com/ZongziForu/cn-law-hub) | 94 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [sure-scale/doc-haus](https://github.com/sure-scale/doc-haus) | 82 | 2026-11-13 | RECOMMEND — local legal-doc workspace |
| [bsab/italia-mcp-servers](https://github.com/bsab/italia-mcp-servers) | 80 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [adityaprasad-sudo/ExploreSingapore](https://github.com/adityaprasad-sudo/ExploreSingapore) | 79 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [yuc16/PatentRadar](https://github.com/yuc16/PatentRadar) | 71 | 2026-11-13 | NOT for this office — reviewed, no fit for this practice |
| [open-agreements/open-agreements](https://github.com/open-agreements/open-agreements) | 65 | 2026-11-17 | RECOMMEND — US agreement templates |
| [evolsb/legal-redline-tools](https://github.com/evolsb/legal-redline-tools) | 64 | 2026-10-24 | RECOMMEND — redline tools |
| [lexifina/czechia-law](https://github.com/lexifina/czechia-law) | 64 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [AI4CharityPL/kancelaria-lex](https://github.com/AI4CharityPL/kancelaria-lex) | 60 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [kimlawtech/korean-contracts](https://github.com/kimlawtech/korean-contracts) | 60 | 2026-10-26 | NOT for this office — non-US jurisdiction |
| [leo123-tto/case-board](https://github.com/leo123-tto/case-board) | 58 | 2026-11-14 | NOT for this office — reviewed, no fit for this practice |
| [namesakefyi/namesake-convex](https://github.com/namesakefyi/namesake-convex) | 52 | 2026-10-11 | NOT for this office — archived |
| [vivy-yi/Greater-China-Legal](https://github.com/vivy-yi/Greater-China-Legal) | 50 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [namesakefyi/namesake](https://github.com/namesakefyi/namesake) | 48 | 2026-11-16 | NOT for this office — reviewed, no fit for this practice |
| [lttxzmj/chinese-law-corpus](https://github.com/lttxzmj/chinese-law-corpus) | 44 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [janderswag/docuchat.app](https://github.com/janderswag/docuchat.app) | 38 | 2026-11-13 | RECOMMEND — doc chat + deadlines |
| [cool-japan/legalis](https://github.com/cool-japan/legalis) | 36 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [Samix2026/saudi-legal-ai-framework](https://github.com/Samix2026/saudi-legal-ai-framework) | 36 | 2026-11-07 | NOT for this office — non-US jurisdiction |
| [akashshrx/OpenSpecter](https://github.com/akashshrx/OpenSpecter) | 36 | 2026-11-13 | WATCH — AI legal workspace (cloud models) |
| [lsj4232/KR_PATENT_SKILL](https://github.com/lsj4232/KR_PATENT_SKILL) | 33 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [capazme/mcp-legal-it](https://github.com/capazme/mcp-legal-it) | 33 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [Youchu-lawhub/cn-litigation-toolkit](https://github.com/Youchu-lawhub/cn-litigation-toolkit) | 33 | 2026-11-10 | NOT for this office — reviewed, no fit for this practice |
| [Gooichand/blockchain-evidence](https://github.com/Gooichand/blockchain-evidence) | 33 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [miles2005-web/eu-ai-act-legal-rag-prototype](https://github.com/miles2005-web/eu-ai-act-legal-rag-prototype) | 33 | 2026-08-02 | NOT for this office — reviewed, no fit for this practice |
| [rishin-sharma/CorpusCustody](https://github.com/rishin-sharma/CorpusCustody) | 33 | 2026-11-13 | NOT for this office — reviewed, no fit for this practice |
| [derekgan08/CaseAce-law-firm-management-system-backend](https://github.com/derekgan08/CaseAce-law-firm-management-system-backend) | 32 | 2026-11-02 | NOT for this office — student project |
| [tanko-r/awesome-legal-tech](https://github.com/tanko-r/awesome-legal-tech) | 31 | 2026-11-10 | REFERENCE — awesome list |
| [dariofinardi/CoveStudio](https://github.com/dariofinardi/CoveStudio) | 31 | 2026-10-26 | WATCH — desktop port of MikeOSS |
| [hasnaintypes/lawbotics](https://github.com/hasnaintypes/lawbotics) | 29 | 2026-11-10 | NOT for this office — reviewed, no fit for this practice |
| [oktopeak/clio-mcp](https://github.com/oktopeak/clio-mcp) | 28 | 2026-11-13 | RECOMMEND — Clio MCP |
| [fayerman-source/deslop](https://github.com/fayerman-source/deslop) | 27 | 2026-11-13 | RECOMMEND — plain-English drafting skill |
| [gergototh1/magyar-jogszabaly-mcp](https://github.com/gergototh1/magyar-jogszabaly-mcp) | 27 | 2026-10-25 | NOT for this office — non-US jurisdiction |
| [legal-context-protocol/legal-context-protocol](https://github.com/legal-context-protocol/legal-context-protocol) | 27 | 2026-10-20 | NOT for this office — reviewed, no fit for this practice |
| [Lethe044/hermes-legal](https://github.com/Lethe044/hermes-legal) | 26 | 2026-10-19 | WATCH — AI contract analysis (offline option) |
| [lawdroidAI/legal-aid-plugin](https://github.com/lawdroidAI/legal-aid-plugin) | 26 | 2026-11-10 | NOT for this office — legal aid, not a private firm |
| [codearranger/claude-legal](https://github.com/codearranger/claude-legal) | 26 | 2026-11-12 | WATCH — US pleading plugins (pro-se oriented) |
| [georgejeffers/uk-case-law-mcp-server](https://github.com/georgejeffers/uk-case-law-mcp-server) | 26 | 2026-07-07 | NOT for this office — UK only |
| [wxlawyers/lawyer-knowledge-graph](https://github.com/wxlawyers/lawyer-knowledge-graph) | 25 | 2026-11-08 | NOT for this office — reviewed, no fit for this practice |
| [silvrblt/legal-case-research](https://github.com/silvrblt/legal-case-research) | 25 | 2026-11-10 | NOT for this office — reviewed, no fit for this practice |
| [stemma-sh/stemma](https://github.com/stemma-sh/stemma) | 25 | 2026-11-15 | RECOMMEND — DOCX tracked-changes editing |
| [aydincan/turk-hukuku-ictihat-mcp](https://github.com/aydincan/turk-hukuku-ictihat-mcp) | 25 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [scvcoder/korean-law-alio-mcp](https://github.com/scvcoder/korean-law-alio-mcp) | 24 | 2026-10-21 | NOT for this office — non-US jurisdiction |
| [lexifina/bulgaria-law](https://github.com/lexifina/bulgaria-law) | 24 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [yxk-lawyer/litigation-prep-skill-cn](https://github.com/yxk-lawyer/litigation-prep-skill-cn) | 24 | 2026-11-10 | NOT for this office — reviewed, no fit for this practice |
| [aydincan/turk-hukuku-ve-claude](https://github.com/aydincan/turk-hukuku-ve-claude) | 24 | 2026-11-16 | NOT for this office — reviewed, no fit for this practice |
| [athos2113/fillvisa-os](https://github.com/athos2113/fillvisa-os) | 23 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [sboghossian/nomos](https://github.com/sboghossian/nomos) | 23 | 2026-10-04 | NOT for this office — reviewed, no fit for this practice |
| [satashili/ailaw1](https://github.com/satashili/ailaw1) | 22 | 2026-11-10 | NOT for this office — reviewed, no fit for this practice |
| [kirinccchang/citereview](https://github.com/kirinccchang/citereview) | 22 | 2026-10-22 | RECOMMEND — citation verification |
| [mikhashev/law7](https://github.com/mikhashev/law7) | 21 | 2026-11-10 | NOT for this office — reviewed, no fit for this practice |
| [jamarpl21/prawo-pl-eli](https://github.com/jamarpl21/prawo-pl-eli) | 21 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [autodevx/legal-skills](https://github.com/autodevx/legal-skills) | 21 | 2026-11-13 | NOT for this office — reviewed, no fit for this practice |
| [apiotrowski-afk/kancelaria-dms](https://github.com/apiotrowski-afk/kancelaria-dms) | 20 | 2026-10-29 | NOT for this office — Polish DMS, Gemini cloud |
| [KuohuaFan/pisuai-open-data](https://github.com/KuohuaFan/pisuai-open-data) | 20 | 2026-10-23 | NOT for this office — reviewed, no fit for this practice |
| [CaseForgeHq/family-court-strategist](https://github.com/CaseForgeHq/family-court-strategist) | 19 | 2026-11-02 | NOT for this office — pro-se parent tool, not a firm tool |
| [uk-agents/uk-legal-plugins](https://github.com/uk-agents/uk-legal-plugins) | 19 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [lexifina/albania-law](https://github.com/lexifina/albania-law) | 19 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [gergototh1/kkv-jogi-plugin](https://github.com/gergototh1/kkv-jogi-plugin) | 19 | 2026-11-03 | NOT for this office — reviewed, no fit for this practice |
| [WenzhuoXu/lawgent](https://github.com/WenzhuoXu/lawgent) | 18 | 2026-11-11 | RECOMMEND — citation-verified research agent |
| [StefanCHEN2026/foreign-law-research-skill-](https://github.com/StefanCHEN2026/foreign-law-research-skill-) | 18 | 2026-11-16 | NOT for this office — reviewed, no fit for this practice |
| [kimlawtech/korean-patent-diagram](https://github.com/kimlawtech/korean-patent-diagram) | 18 | 2026-10-26 | NOT for this office — non-US jurisdiction |
| [lexifina/georgia-law](https://github.com/lexifina/georgia-law) | 18 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [esaterbiltavus/yapay-zeka-turkce-dilekce-skilleri](https://github.com/esaterbiltavus/yapay-zeka-turkce-dilekce-skilleri) | 18 | 2026-11-02 | NOT for this office — reviewed, no fit for this practice |
| [clay-good/vaulytica](https://github.com/clay-good/vaulytica) | 17 | 2026-11-08 | RECOMMEND — contract linter (browser-local) |
| [kwf18423059038-pixel/sigma-legal-bid-workflow](https://github.com/kwf18423059038-pixel/sigma-legal-bid-workflow) | 17 | 2026-11-15 | NOT for this office — reviewed, no fit for this practice |
| [gaog88666-boop/dsh-legal-workbench](https://github.com/gaog88666-boop/dsh-legal-workbench) | 16 | 2026-11-17 | NOT for this office — reviewed, no fit for this practice |
| [xxia-king/LaborPilot](https://github.com/xxia-king/LaborPilot) | 16 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [arywk40-hue/welliptic](https://github.com/arywk40-hue/welliptic) | 16 | 2026-11-16 | NOT for this office — reviewed, no fit for this practice |
| [matematicsolutions/patron](https://github.com/matematicsolutions/patron) | 16 | 2026-11-09 | NOT for this office — Polish legal stack (Mike fork) |
| [OneC0de/legal-ai-architect-toolkit](https://github.com/OneC0de/legal-ai-architect-toolkit) | 15 | 2026-11-13 | NOT for this office — reviewed, no fit for this practice |
| [chrisryugj/lexdiff](https://github.com/chrisryugj/lexdiff) | 15 | 2026-11-09 | NOT for this office — non-US jurisdiction |
| [TBI-AI-Incubator/codify](https://github.com/TBI-AI-Incubator/codify) | 15 | 2026-11-16 | NOT for this office — reviewed, no fit for this practice |
| [ryanmcdonough/lexplore](https://github.com/ryanmcdonough/lexplore) | 15 | 2026-10-22 | WATCH — doc data extraction |
| [0xpeww/id-legal-rag](https://github.com/0xpeww/id-legal-rag) | 15 | 2026-07-19 | NOT for this office — non-US jurisdiction |
| [Synterraapt/Https-Site-Screaper-Social-Commerce-Court-Web](https://github.com/Synterraapt/Https-Site-Screaper-Social-Commerce-Court-Web) | 15 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [derekgan08/CaseAce-law-firm-management-system-frontend](https://github.com/derekgan08/CaseAce-law-firm-management-system-frontend) | 14 | 2026-11-02 | NOT for this office — student project |
| [hannahjan06/LegalEase-AI](https://github.com/hannahjan06/LegalEase-AI) | 14 | 2026-10-22 | NOT for this office — reviewed, no fit for this practice |
| [pizaniadv/auditor-estrategico-juridico](https://github.com/pizaniadv/auditor-estrategico-juridico) | 14 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [falltwo/Contract-compliance-agent](https://github.com/falltwo/Contract-compliance-agent) | 13 | 2026-10-11 | NOT for this office — reviewed, no fit for this practice |
| [legalize-kr/cli-tools](https://github.com/legalize-kr/cli-tools) | 13 | 2026-10-16 | NOT for this office — reviewed, no fit for this practice |
| [Dahliyaal/justicelibre](https://github.com/Dahliyaal/justicelibre) | 13 | 2026-11-08 | NOT for this office — reviewed, no fit for this practice |
| [jeliael/fakao-ai-exam-engine](https://github.com/jeliael/fakao-ai-exam-engine) | 12 | 2026-10-31 | NOT for this office — non-US jurisdiction |
| [NitinReddy-A/IncomeTAXGPT](https://github.com/NitinReddy-A/IncomeTAXGPT) | 12 | 2026-11-08 | NOT for this office — non-US jurisdiction |
| [mohamed-benoughidene/clause-tracer](https://github.com/mohamed-benoughidene/clause-tracer) | 12 | 2026-11-07 | NOT for this office — reviewed, no fit for this practice |
| [clarvia-org/clarvia-graph](https://github.com/clarvia-org/clarvia-graph) | 12 | 2026-11-12 | NOT for this office — reviewed, no fit for this practice |
| [mrstev3n/balise-skills](https://github.com/mrstev3n/balise-skills) | 12 | 2026-09-16 | NOT for this office — reviewed, no fit for this practice |
| [metaneutrons/german-legal-mcp](https://github.com/metaneutrons/german-legal-mcp) | 12 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [FuzulsFriend/compliance-auditor](https://github.com/FuzulsFriend/compliance-auditor) | 11 | 2026-11-03 | NOT for this office — non-US jurisdiction |
| [marcelogcardozo/processa-ai](https://github.com/marcelogcardozo/processa-ai) | 11 | 2026-11-12 | NOT for this office — archived |
| [apiotrowski-afk/awesome-legaltech-pl](https://github.com/apiotrowski-afk/awesome-legaltech-pl) | 11 | 2026-11-09 | NOT for this office — non-US jurisdiction |
| [kcass16/kevin](https://github.com/kcass16/kevin) | 11 | 2026-07-14 | NOT for this office — reviewed, no fit for this practice |
| [spinbased/Winston](https://github.com/spinbased/Winston) | 11 | 2026-09-22 | NOT for this office — reviewed, no fit for this practice |
| [DocketDrafter/docketdrafter-plugins](https://github.com/DocketDrafter/docketdrafter-plugins) | 11 | 2026-09-14 | WATCH — research plugins |
| [SimonBerg255/gov-it-legal-mcp](https://github.com/SimonBerg255/gov-it-legal-mcp) | 11 | 2026-09-04 | NOT for this office — non-US jurisdiction |
| [tdimino/dabarat](https://github.com/tdimino/dabarat) | 11 | 2026-10-18 | NOT for this office — reviewed, no fit for this practice |
| [PLANIT-TECH/primamcp](https://github.com/PLANIT-TECH/primamcp) | 11 | 2026-09-24 | NOT for this office — non-US jurisdiction |
| [prosaugat/nepal-cause-list-api](https://github.com/prosaugat/nepal-cause-list-api) | 10 | 2026-10-17 | NOT for this office — non-US jurisdiction |
| [UpstageAI/korean-tax-mcp](https://github.com/UpstageAI/korean-tax-mcp) | 10 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [Themis-Legal-Framework/themis-skills](https://github.com/Themis-Legal-Framework/themis-skills) | 10 | 2026-11-13 | RECOMMEND — civil pleading skills |
| [zarubinvibe/themiz](https://github.com/zarubinvibe/themiz) | 10 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [Synthos-Logic/giurisprudenza-db](https://github.com/Synthos-Logic/giurisprudenza-db) | 10 | 2026-11-09 | NOT for this office — non-US jurisdiction |
| [AlexAlves87/ContextSafe](https://github.com/AlexAlves87/ContextSafe) | 10 | 2026-09-16 | RECOMMEND — local PII anonymization |
| [Youchu-lawhub/legal-kb-builder](https://github.com/Youchu-lawhub/legal-kb-builder) | 10 | 2026-11-11 | NOT for this office — reviewed, no fit for this practice |
| [brissonjo-sudo/droit-francais-skill](https://github.com/brissonjo-sudo/droit-francais-skill) | 10 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [tern/taiwan-claude-legal](https://github.com/tern/taiwan-claude-legal) | 10 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [wukun2005-gif/patentExaminator](https://github.com/wukun2005-gif/patentExaminator) | 10 | 2026-10-19 | NOT for this office — reviewed, no fit for this practice |
| [Steviewonders99/signcraft](https://github.com/Steviewonders99/signcraft) | 9 | 2026-10-16 | WATCH — e-sign + AI review (young) |
| [lexifina/turkey-law](https://github.com/lexifina/turkey-law) | 9 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [aydincan/turk-hukuku-mevzuat-mcp](https://github.com/aydincan/turk-hukuku-mevzuat-mcp) | 9 | 2026-11-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [Lirunyi-123/legal-document-desensitizer](https://github.com/Lirunyi-123/legal-document-desensitizer) | 9 | 2026-09-23 | NOT for this office — prototype/unproven (≤9 stars) |
| [fdidonato/moralstack](https://github.com/fdidonato/moralstack) | 9 | 2026-10-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [AnsonLai/docx-redline-mcp](https://github.com/AnsonLai/docx-redline-mcp) | 9 | 2026-08-04 | WATCH — DOCX redline MCP |
| [tekrajchhetri/GDPR_compliance_tool](https://github.com/tekrajchhetri/GDPR_compliance_tool) | 9 | 2026-02-21 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/france-law](https://github.com/lexifina/france-law) | 9 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [THUboran/china-law-mcp](https://github.com/THUboran/china-law-mcp) | 9 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [madfam-org/tezca](https://github.com/madfam-org/tezca) | 9 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [SFHAJJI/lex](https://github.com/SFHAJJI/lex) | 9 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/armenia-law](https://github.com/lexifina/armenia-law) | 8 | 2026-11-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [Riper21/ScanReader](https://github.com/Riper21/ScanReader) | 8 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [zj-ai-lab/anqi](https://github.com/zj-ai-lab/anqi) | 8 | 2026-11-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [zh-xx/Antu](https://github.com/zh-xx/Antu) | 8 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [eulogik/LexRAG](https://github.com/eulogik/LexRAG) | 8 | 2026-11-04 | NOT for this office — non-US jurisdiction |
| [Nike-one/BharatLAW](https://github.com/Nike-one/BharatLAW) | 8 | 2025-11-02 | NOT for this office — non-US jurisdiction |
| [iamvisheshsrivastava/AdvocateAI](https://github.com/iamvisheshsrivastava/AdvocateAI) | 8 | 2026-11-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [lawyered0/clio-mcp](https://github.com/lawyered0/clio-mcp) | 8 | 2026-11-05 | RECOMMEND — Clio MCP (alt) |
| [Awaisali36/ai-legal-receptionist-call-routing](https://github.com/Awaisali36/ai-legal-receptionist-call-routing) | 8 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [redwoodmeridian/nexus-for-meta](https://github.com/redwoodmeridian/nexus-for-meta) | 8 | 2026-09-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [jandira-tech/jubarte-redlines](https://github.com/jandira-tech/jubarte-redlines) | 8 | 2026-11-11 | WATCH — DOCX redline engine |
| [ByronLeeeee/dsh-legal-dashboard](https://github.com/ByronLeeeee/dsh-legal-dashboard) | 8 | 2026-11-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [wesky820/dsh-law](https://github.com/wesky820/dsh-law) | 7 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [mjtiv/patent-claim-mapper](https://github.com/mjtiv/patent-claim-mapper) | 7 | 2026-10-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [john-walkoe/uspto_enriched_citation_mcp](https://github.com/john-walkoe/uspto_enriched_citation_mcp) | 7 | 2026-10-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [DefendTheDisabled/courtlistener-mcp](https://github.com/DefendTheDisabled/courtlistener-mcp) | 7 | 2026-05-20 | WATCH — CourtListener MCP |
| [ingridstevens/lawyer](https://github.com/ingridstevens/lawyer) | 7 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [aniketwdubey/agentic-legal-intelligence-platform](https://github.com/aniketwdubey/agentic-legal-intelligence-platform) | 7 | 2026-09-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [tlgzs/china-law-search](https://github.com/tlgzs/china-law-search) | 7 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [lexifina/united-states-law](https://github.com/lexifina/united-states-law) | 7 | 2026-11-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/poland-law](https://github.com/lexifina/poland-law) | 7 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [lexifina/india-law](https://github.com/lexifina/india-law) | 7 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [malkreide/fedlex-mcp](https://github.com/malkreide/fedlex-mcp) | 7 | 2026-10-14 | NOT for this office — non-US jurisdiction |
| [sakialabs/lexi](https://github.com/sakialabs/lexi) | 7 | 2026-10-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [arnabdeypolimi/your-ai-lawyer](https://github.com/arnabdeypolimi/your-ai-lawyer) | 7 | 2026-11-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [apiotrowski-afk/legal-cite-pl](https://github.com/apiotrowski-afk/legal-cite-pl) | 7 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [haal-lab/Lawyer-Assistant](https://github.com/haal-lab/Lawyer-Assistant) | 7 | 2026-11-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [bartoszkobylinski/lovspor](https://github.com/bartoszkobylinski/lovspor) | 7 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [lexifina/china-law](https://github.com/lexifina/china-law) | 7 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [SharanyaAchanta/LexTransition-AI](https://github.com/SharanyaAchanta/LexTransition-AI) | 7 | 2026-07-23 | NOT for this office — non-US jurisdiction |
| [openbenchmarks-labs/document-processing](https://github.com/openbenchmarks-labs/document-processing) | 7 | 2026-10-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/austria-law](https://github.com/lexifina/austria-law) | 7 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [azalith-9/hermes-the-firm](https://github.com/azalith-9/hermes-the-firm) | 7 | 2026-10-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [arsenyajurist-sudo/devils-advocate-claude-skill](https://github.com/arsenyajurist-sudo/devils-advocate-claude-skill) | 7 | 2026-10-25 | NOT for this office — prototype/unproven (≤9 stars) |
| [Buildwise-Studios/claude-for-hk-law](https://github.com/Buildwise-Studios/claude-for-hk-law) | 7 | 2026-11-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [eliasreiche/legal-ops-germany](https://github.com/eliasreiche/legal-ops-germany) | 7 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [Zienideas/Guias-rrhh-registro-horario](https://github.com/Zienideas/Guias-rrhh-registro-horario) | 7 | 2026-10-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [XimilalaXiang/Law](https://github.com/XimilalaXiang/Law) | 7 | 2026-11-02 | NOT for this office — non-US jurisdiction |
| [jmerelnyc/corplaw-rag](https://github.com/jmerelnyc/corplaw-rag) | 7 | 2026-07-23 | NOT for this office — prototype/unproven (≤9 stars) |
| [MorkMindy74/claude-word-addin](https://github.com/MorkMindy74/claude-word-addin) | 7 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [whthomas/china-laws](https://github.com/whthomas/china-laws) | 6 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [medelman17/eyecite-ts](https://github.com/medelman17/eyecite-ts) | 6 | 2026-07-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [lawyered0/lawyeredos](https://github.com/lawyered0/lawyeredos) | 6 | 2026-11-07 | NOT for this office — prototype/unproven (≤9 stars) |
| [Eysn0130/DeepLaw](https://github.com/Eysn0130/DeepLaw) | 6 | 2026-11-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [ElliotOne/nl-rag-qdrant-legal](https://github.com/ElliotOne/nl-rag-qdrant-legal) | 6 | 2026-10-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/germany-law](https://github.com/lexifina/germany-law) | 6 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [davendra/uk-legal-skills](https://github.com/davendra/uk-legal-skills) | 6 | 2026-11-04 | NOT for this office — non-US jurisdiction |
| [lawchat-oss/taiwan-legal-deid](https://github.com/lawchat-oss/taiwan-legal-deid) | 6 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [Eklavya20/contract-analyst](https://github.com/Eklavya20/contract-analyst) | 6 | 2026-11-03 | NOT for this office — prototype/unproven (≤9 stars) |
| [capazme/VisuaLexAPI](https://github.com/capazme/VisuaLexAPI) | 6 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [Macrify-LLC/raiopdf](https://github.com/Macrify-LLC/raiopdf) | 6 | 2026-10-26 | WATCH — local PDF suite (alpha) |
| [gauravmanandhar/legal-graphify-skill](https://github.com/gauravmanandhar/legal-graphify-skill) | 6 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [spearb0lt/LitigatAI](https://github.com/spearb0lt/LitigatAI) | 6 | 2026-10-31 | NOT for this office — non-US jurisdiction |
| [team-markmesh/mark_mesh_skill](https://github.com/team-markmesh/mark_mesh_skill) | 6 | 2026-08-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [john-walkoe/uspto_ptab_mcp](https://github.com/john-walkoe/uspto_ptab_mcp) | 6 | 2026-10-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [adellorto/normattiva-mcp](https://github.com/adellorto/normattiva-mcp) | 6 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [congmnguyen/rag-traffic-vn](https://github.com/congmnguyen/rag-traffic-vn) | 6 | 2026-09-09 | NOT for this office — non-US jurisdiction |
| [kjgdgch65g/nl-rag-qdrant-legal](https://github.com/kjgdgch65g/nl-rag-qdrant-legal) | 6 | 2026-10-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [sergeionlyart/minius_codex_lab](https://github.com/sergeionlyart/minius_codex_lab) | 6 | 2026-08-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [oktopeak/mycase-mcp](https://github.com/oktopeak/mycase-mcp) | 6 | 2026-10-19 | NOT for this office — MyCase, not Clio |
| [alfred-ij-tsai/tw-pdpa-gcbpr-toolkit](https://github.com/alfred-ij-tsai/tw-pdpa-gcbpr-toolkit) | 6 | 2026-11-06 | NOT for this office — non-US jurisdiction |
| [skdas20/Legal](https://github.com/skdas20/Legal) | 5 | 2026-10-25 | NOT for this office — prototype/unproven (≤9 stars) |
| [code-lawyer/Legal-Agent-Skills](https://github.com/code-lawyer/Legal-Agent-Skills) | 5 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [skdas20/Digilexai](https://github.com/skdas20/Digilexai) | 5 | 2026-10-25 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/netherlands-law](https://github.com/lexifina/netherlands-law) | 5 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [YuvrajCodes1925/Legal-Document-Assistant](https://github.com/YuvrajCodes1925/Legal-Document-Assistant) | 5 | 2026-10-22 | NOT for this office — non-US jurisdiction |
| [Zuhair-01/ai-contract-intelligence](https://github.com/Zuhair-01/ai-contract-intelligence) | 5 | 2026-10-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [john-walkoe/courtlistener_citations_mcp](https://github.com/john-walkoe/courtlistener_citations_mcp) | 5 | 2026-04-22 | RECOMMEND — citation MCP |
| [KangenJ/Nebulaw-OntologyPilot](https://github.com/KangenJ/Nebulaw-OntologyPilot) | 5 | 2026-09-19 | NOT for this office — prototype/unproven (≤9 stars) |
| [mynka999/sudact-mcp-server](https://github.com/mynka999/sudact-mcp-server) | 5 | 2026-11-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [RayBagel/LegalMask](https://github.com/RayBagel/LegalMask) | 5 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [Nakoem/fayan-contract-review](https://github.com/Nakoem/fayan-contract-review) | 5 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [ayushikashyap1207/NYAYA-MITRA](https://github.com/ayushikashyap1207/NYAYA-MITRA) | 5 | 2026-08-03 | NOT for this office — non-US jurisdiction |
| [Kalyuzhner1966/uk-legal-workflows](https://github.com/Kalyuzhner1966/uk-legal-workflows) | 5 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [mwasifanwar/LegalMind](https://github.com/mwasifanwar/LegalMind) | 5 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [vattelum/registry](https://github.com/vattelum/registry) | 5 | 2026-11-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [fbmoulin/lex-intel-visual-design](https://github.com/fbmoulin/lex-intel-visual-design) | 5 | 2026-11-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [john-walkoe/uspto_pfw_mcp](https://github.com/john-walkoe/uspto_pfw_mcp) | 5 | 2026-10-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [Sven-Mirana/enforcement-case-practice-guide-zh](https://github.com/Sven-Mirana/enforcement-case-practice-guide-zh) | 5 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [nwwfewx/contract-review](https://github.com/nwwfewx/contract-review) | 5 | 2026-10-20 | NOT for this office — prototype/unproven (≤9 stars) |
| [rikitrader/glaw](https://github.com/rikitrader/glaw) | 5 | 2026-10-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [Divyansh1552005/Law_Bridge_Application](https://github.com/Divyansh1552005/Law_Bridge_Application) | 5 | 2026-10-18 | NOT for this office — prototype/unproven (≤9 stars) |
| [sboghossian/mena-legal-atlas](https://github.com/sboghossian/mena-legal-atlas) | 5 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [john-walkoe/uspto_fpd_mcp](https://github.com/john-walkoe/uspto_fpd_mcp) | 5 | 2026-10-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [Sven-Mirana/litigation-visualization-zh](https://github.com/Sven-Mirana/litigation-visualization-zh) | 5 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/israel-law](https://github.com/lexifina/israel-law) | 5 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Anders0nlima/Tech-Law-RAG](https://github.com/Anders0nlima/Tech-Law-RAG) | 5 | 2026-10-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [yingying-chu/class-action-finder](https://github.com/yingying-chu/class-action-finder) | 5 | 2026-10-20 | NOT for this office — prototype/unproven (≤9 stars) |
| [aydincan/turk-hukuku-ve-gemini](https://github.com/aydincan/turk-hukuku-ve-gemini) | 5 | 2026-11-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/brazil-law](https://github.com/lexifina/brazil-law) | 5 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [Mosimann-adv/tarrafa_scraper](https://github.com/Mosimann-adv/tarrafa_scraper) | 5 | 2026-08-31 | NOT for this office — prototype/unproven (≤9 stars) |
| [vattelum/daa](https://github.com/vattelum/daa) | 5 | 2026-11-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [RosenAdvertising/filevine-mcp](https://github.com/RosenAdvertising/filevine-mcp) | 5 | 2026-11-08 | NOT for this office — Filevine, not Clio |
| [Hridxyz/JusticeBuddy](https://github.com/Hridxyz/JusticeBuddy) | 5 | 2026-04-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/united-kingdom-law](https://github.com/lexifina/united-kingdom-law) | 5 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [vattelum/document-registry](https://github.com/vattelum/document-registry) | 4 | 2026-11-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [yuweian195/law-agent](https://github.com/yuweian195/law-agent) | 4 | 2026-11-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/greece-law](https://github.com/lexifina/greece-law) | 4 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [squillo/r14n](https://github.com/squillo/r14n) | 4 | 2026-11-08 | NOT for this office — prototype/unproven (≤9 stars) |
| [redwoodmeridian/ep-legal-mcps](https://github.com/redwoodmeridian/ep-legal-mcps) | 4 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [Wolfgangrush/ai-brain-australia](https://github.com/Wolfgangrush/ai-brain-australia) | 4 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [datastiltskin/jem](https://github.com/datastiltskin/jem) | 4 | 2026-09-27 | NOT for this office — non-US jurisdiction |
| [M1325-source/Smart-Legal-Document-Manager](https://github.com/M1325-source/Smart-Legal-Document-Manager) | 4 | 2026-08-28 | NOT for this office — prototype/unproven (≤9 stars) |
| [afsozer/dayanak](https://github.com/afsozer/dayanak) | 4 | 2026-11-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [hasff/legal-doc-rag-summarizer-v2-hybrid](https://github.com/hasff/legal-doc-rag-summarizer-v2-hybrid) | 4 | 2026-09-21 | NOT for this office — prototype/unproven (≤9 stars) |
| [hasff/legal-doc-rag-summarizer](https://github.com/hasff/legal-doc-rag-summarizer) | 4 | 2026-10-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/bangladesh-law](https://github.com/lexifina/bangladesh-law) | 4 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [v-lawyer/kanuni-cli](https://github.com/v-lawyer/kanuni-cli) | 4 | 2026-09-25 | NOT for this office — prototype/unproven (≤9 stars) |
| [Tam1379/uspto_fpd_mcp](https://github.com/Tam1379/uspto_fpd_mcp) | 4 | 2026-10-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [spearb0lt/Legal-RAG](https://github.com/spearb0lt/Legal-RAG) | 4 | 2026-10-19 | NOT for this office — non-US jurisdiction |
| [Quiet-Signals-Lab/Contractex-Legal-Tech-Library](https://github.com/Quiet-Signals-Lab/Contractex-Legal-Tech-Library) | 4 | 2026-11-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/denmark-law](https://github.com/lexifina/denmark-law) | 4 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Buggy1111/anonymize-mcp](https://github.com/Buggy1111/anonymize-mcp) | 4 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [lexifina/chile-law](https://github.com/lexifina/chile-law) | 4 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [houfu/lq-plugin-cowork](https://github.com/houfu/lq-plugin-cowork) | 4 | 2026-10-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [zatstanley/veredicta](https://github.com/zatstanley/veredicta) | 4 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [Vaquill-AI/open-legal-answer-benchmark](https://github.com/Vaquill-AI/open-legal-answer-benchmark) | 4 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [jeannesulzer/international-criminal-tribunals-skills](https://github.com/jeannesulzer/international-criminal-tribunals-skills) | 4 | 2026-11-01 | NOT for this office — prototype/unproven (≤9 stars) |
| [johnzfitch/pacer-cli](https://github.com/johnzfitch/pacer-cli) | 4 | 2026-09-05 | REFERENCE — PACER CLI (federal, niche) |
| [medelman17/edgar-ts](https://github.com/medelman17/edgar-ts) | 4 | 2026-10-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [Taimoor2500/Dutygate](https://github.com/Taimoor2500/Dutygate) | 4 | 2026-10-08 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexbeam-software/eu-ai-act-mcp](https://github.com/lexbeam-software/eu-ai-act-mcp) | 4 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [Darhous/arabic-legal-research-skill](https://github.com/Darhous/arabic-legal-research-skill) | 4 | 2026-07-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [vickywu97/legal-hallucination-bench](https://github.com/vickywu97/legal-hallucination-bench) | 4 | 2026-10-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/switzerland-law](https://github.com/lexifina/switzerland-law) | 4 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [teakesdev/corpus-open](https://github.com/teakesdev/corpus-open) | 4 | 2026-11-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [Traviseric/pro-se-ai-toolkit](https://github.com/Traviseric/pro-se-ai-toolkit) | 4 | 2026-10-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [LimEulYoung/lawful-mcp](https://github.com/LimEulYoung/lawful-mcp) | 4 | 2026-11-09 | NOT for this office — non-US jurisdiction |
| [jongoh369/aurax-ucil](https://github.com/jongoh369/aurax-ucil) | 4 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [Negative-Star-Innovators/AgentRedactor](https://github.com/Negative-Star-Innovators/AgentRedactor) | 4 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [michalspheroidal902/legal-document-chat](https://github.com/michalspheroidal902/legal-document-chat) | 4 | 2026-10-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [han0302-cyber/judicial-outline-extension](https://github.com/han0302-cyber/judicial-outline-extension) | 4 | 2026-10-30 | NOT for this office — non-US jurisdiction |
| [windstudio/arbibuddy](https://github.com/windstudio/arbibuddy) | 4 | 2026-10-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [navitambar1/AI-Attorney-for-Business](https://github.com/navitambar1/AI-Attorney-for-Business) | 3 | 2026-08-03 | NOT for this office — prototype/unproven (≤9 stars) |
| [se-lex/sfs-processor](https://github.com/se-lex/sfs-processor) | 3 | 2026-08-06 | NOT for this office — non-US jurisdiction |
| [kingselyjoe/legal-research-dsh](https://github.com/kingselyjoe/legal-research-dsh) | 3 | 2026-10-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [hanbills52/jishi](https://github.com/hanbills52/jishi) | 3 | 2026-10-21 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/colombia-law](https://github.com/lexifina/colombia-law) | 3 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [cesaremcasa/Winter-Garden-Legal-RAG](https://github.com/cesaremcasa/Winter-Garden-Legal-RAG) | 3 | 2026-08-19 | NOT for this office — prototype/unproven (≤9 stars) |
| [Sven-Mirana/gaotao-lawyer-casework-zh](https://github.com/Sven-Mirana/gaotao-lawyer-casework-zh) | 3 | 2026-10-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [UmirzakovD/qonunai-hybrid-rag](https://github.com/UmirzakovD/qonunai-hybrid-rag) | 3 | 2026-09-20 | NOT for this office — prototype/unproven (≤9 stars) |
| [MichelChacon/ComplianceDatosCL](https://github.com/MichelChacon/ComplianceDatosCL) | 3 | 2026-08-02 | NOT for this office — non-US jurisdiction |
| [Tigierre/contractguardian](https://github.com/Tigierre/contractguardian) | 3 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexbeam-software/eu-ai-governance-plugin](https://github.com/lexbeam-software/eu-ai-governance-plugin) | 3 | 2026-11-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [hxhx-win/zhuanli-flow](https://github.com/hxhx-win/zhuanli-flow) | 3 | 2026-10-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [williamhorschak-dev/wisconsin-legal-ai-skills](https://github.com/williamhorschak-dev/wisconsin-legal-ai-skills) | 3 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [mtcto/haolvshi-legal-skill](https://github.com/mtcto/haolvshi-legal-skill) | 3 | 2026-09-20 | NOT for this office — prototype/unproven (≤9 stars) |
| [Param-10/knight-hacks](https://github.com/Param-10/knight-hacks) | 3 | 2026-11-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [appankratova/legal_prompts_hub](https://github.com/appankratova/legal_prompts_hub) | 3 | 2026-08-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [ki-sum/compliancelint](https://github.com/ki-sum/compliancelint) | 3 | 2026-11-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [Danielmc09/jurisdiction-latam](https://github.com/Danielmc09/jurisdiction-latam) | 3 | 2026-08-18 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/moldova-law](https://github.com/lexifina/moldova-law) | 3 | 2026-11-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [parvez-ahammed/casiac](https://github.com/parvez-ahammed/casiac) | 3 | 2026-06-20 | NOT for this office — prototype/unproven (≤9 stars) |
| [kess-1995/harvey-specter-uae](https://github.com/kess-1995/harvey-specter-uae) | 3 | 2026-06-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [VenkataAnilKumar/ALIV](https://github.com/VenkataAnilKumar/ALIV) | 3 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/ukraine-law](https://github.com/lexifina/ukraine-law) | 3 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Chere3/Synapse](https://github.com/Chere3/Synapse) | 3 | 2026-03-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [apiotrowski-afk/anon-legal-pl](https://github.com/apiotrowski-afk/anon-legal-pl) | 3 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [Exculpata/exculpata](https://github.com/Exculpata/exculpata) | 3 | 2026-11-12 | WATCH — criminal-defense discovery (very early) |
| [aarushi211/ClauseLens](https://github.com/aarushi211/ClauseLens) | 3 | 2026-11-08 | NOT for this office — prototype/unproven (≤9 stars) |
| [broccoli-97/lextyp-tauri](https://github.com/broccoli-97/lextyp-tauri) | 3 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [docxology/crescent-city](https://github.com/docxology/crescent-city) | 3 | 2026-11-17 | NOT for this office — archived |
| [lexifina/spain-law](https://github.com/lexifina/spain-law) | 3 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [medelman17/donna](https://github.com/medelman17/donna) | 3 | 2026-05-31 | NOT for this office — prototype/unproven (≤9 stars) |
| [Ktulu-Analog/juridix](https://github.com/Ktulu-Analog/juridix) | 3 | 2026-11-01 | NOT for this office — non-US jurisdiction |
| [devtulio/licitarium-free](https://github.com/devtulio/licitarium-free) | 3 | 2026-10-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [danfmaia/hybrid-legal-doc-classifier](https://github.com/danfmaia/hybrid-legal-doc-classifier) | 3 | 2026-03-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [ARAS-Workspace/eu-ai-act-rag](https://github.com/ARAS-Workspace/eu-ai-act-rag) | 3 | 2026-05-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [tyche66/AI-Legal-Advisor](https://github.com/tyche66/AI-Legal-Advisor) | 3 | 2026-10-31 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/russia-law](https://github.com/lexifina/russia-law) | 3 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [CordilleraSarl/clearotron](https://github.com/CordilleraSarl/clearotron) | 3 | 2026-11-08 | NOT for this office — prototype/unproven (≤9 stars) |
| [arwazkhan023/LexShield](https://github.com/arwazkhan023/LexShield) | 3 | 2026-08-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/tunisia-law](https://github.com/lexifina/tunisia-law) | 3 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [lexifina/vietnam-law](https://github.com/lexifina/vietnam-law) | 3 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [sungjunlee/beopsuny-skill](https://github.com/sungjunlee/beopsuny-skill) | 3 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [dougdevitre/justice-os](https://github.com/dougdevitre/justice-os) | 3 | 2026-09-29 | NOT for this office — archived |
| [Aritra003/pariksha-benchmark](https://github.com/Aritra003/pariksha-benchmark) | 3 | 2026-06-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [SanchitSlayer/policypilot](https://github.com/SanchitSlayer/policypilot) | 3 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [Melnus/The-Zero-Trust-Advocacy-Prompt-A-Framework-for-Civic-Engagement](https://github.com/Melnus/The-Zero-Trust-Advocacy-Prompt-A-Framework-for-Civic-Engagement) | 3 | 2026-03-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [xyl0729/weiquan-agent](https://github.com/xyl0729/weiquan-agent) | 3 | 2026-09-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/japan-law](https://github.com/lexifina/japan-law) | 3 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [Kymylyy/eurlex-unit-parser](https://github.com/Kymylyy/eurlex-unit-parser) | 3 | 2026-09-18 | NOT for this office — prototype/unproven (≤9 stars) |
| [23f1002033/ClearFrame](https://github.com/23f1002033/ClearFrame) | 3 | 2026-09-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [P-mohith230/LexHelix](https://github.com/P-mohith230/LexHelix) | 3 | 2026-09-04 | NOT for this office — non-US jurisdiction |
| [xujian519/sati](https://github.com/xujian519/sati) | 3 | 2026-11-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/belgium-law](https://github.com/lexifina/belgium-law) | 3 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [bharatkse/juris-ai](https://github.com/bharatkse/juris-ai) | 3 | 2026-11-07 | NOT for this office — non-US jurisdiction |
| [NurSayed42/legalAi](https://github.com/NurSayed42/legalAi) | 3 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [delschlangen/bluebook-cite](https://github.com/delschlangen/bluebook-cite) | 3 | 2026-09-18 | REFERENCE — Bluebook formatter (dev) |
| [lexifina/nepal-law](https://github.com/lexifina/nepal-law) | 3 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [sublatesublate-design/opc-legal-cn](https://github.com/sublatesublate-design/opc-legal-cn) | 3 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [cbsshekhawat18-lab/agm_automation](https://github.com/cbsshekhawat18-lab/agm_automation) | 3 | 2026-11-08 | NOT for this office — non-US jurisdiction |
| [alea-institute/alea-intake](https://github.com/alea-institute/alea-intake) | 3 | 2026-11-08 | WATCH — privacy-first intake |
| [bircex/korkut](https://github.com/bircex/korkut) | 3 | 2026-11-08 | NOT for this office — non-US jurisdiction |
| [smq9sn5jck-coder/causallayer-mcp](https://github.com/smq9sn5jck-coder/causallayer-mcp) | 3 | 2026-10-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [Muks04/legal-ai-agentcore](https://github.com/Muks04/legal-ai-agentcore) | 3 | 2026-09-01 | NOT for this office — non-US jurisdiction |
| [nangao-techlaw/china-ai-compliance](https://github.com/nangao-techlaw/china-ai-compliance) | 3 | 2026-09-03 | NOT for this office — non-US jurisdiction |
| [ykjaat6104/AI-Legal-Policy-and-Document-Analyzer](https://github.com/ykjaat6104/AI-Legal-Policy-and-Document-Analyzer) | 3 | 2026-10-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [eliBenven/case-nexus](https://github.com/eliBenven/case-nexus) | 3 | 2026-09-22 | NOT for this office — prototype/unproven (≤9 stars) |
| [tggo/lex](https://github.com/tggo/lex) | 3 | 2026-09-22 | NOT for this office — non-US jurisdiction |
| [DrobyshevDev/praxis](https://github.com/DrobyshevDev/praxis) | 3 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [yenklabs/Dali](https://github.com/yenklabs/Dali) | 3 | 2026-11-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/australia-law](https://github.com/lexifina/australia-law) | 3 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [ModelMirrorAI/fedcourtsai](https://github.com/ModelMirrorAI/fedcourtsai) | 3 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [siruihan2024/LexMind](https://github.com/siruihan2024/LexMind) | 3 | 2026-07-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [peter111999/cn-labor-law-skills](https://github.com/peter111999/cn-labor-law-skills) | 3 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [prathikcannotcode/Vigil](https://github.com/prathikcannotcode/Vigil) | 3 | 2026-11-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [soloveliness-a11y/legal-risk-workflow](https://github.com/soloveliness-a11y/legal-risk-workflow) | 3 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [aydincan/turk-hukuku-ve-codex](https://github.com/aydincan/turk-hukuku-ve-codex) | 3 | 2026-10-20 | NOT for this office — prototype/unproven (≤9 stars) |
| [duhu2000/qcc-mcp-legal-oauth](https://github.com/duhu2000/qcc-mcp-legal-oauth) | 3 | 2026-10-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [kareena0229/chargesheet-ai-assistant](https://github.com/kareena0229/chargesheet-ai-assistant) | 3 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [lucifer-holly/law-ai-agent](https://github.com/lucifer-holly/law-ai-agent) | 3 | 2026-10-21 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/argentina-law](https://github.com/lexifina/argentina-law) | 3 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [vineetnagv/legalease-ai-hackathon](https://github.com/vineetnagv/legalease-ai-hackathon) | 3 | 2026-03-23 | NOT for this office — prototype/unproven (≤9 stars) |
| [coreline-ai/graphify-legal-wiki](https://github.com/coreline-ai/graphify-legal-wiki) | 3 | 2026-09-11 | NOT for this office — non-US jurisdiction |
| [jeromelin0933/ContractGenix](https://github.com/jeromelin0933/ContractGenix) | 3 | 2026-03-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [ulysses5976/Xitilex](https://github.com/ulysses5976/Xitilex) | 3 | 2026-10-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [muhammedsayeedurrahman/chakravyuha](https://github.com/muhammedsayeedurrahman/chakravyuha) | 3 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [nberk/local_law_explorer](https://github.com/nberk/local_law_explorer) | 3 | 2026-07-25 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/taiwan-law](https://github.com/lexifina/taiwan-law) | 2 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Ojas1584/Contract_Analysis](https://github.com/Ojas1584/Contract_Analysis) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/spain-madrid-law](https://github.com/lexifina/spain-madrid-law) | 2 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [l0cka/policai](https://github.com/l0cka/policai) | 2 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [clawnify/OpenCounsel](https://github.com/clawnify/OpenCounsel) | 2 | 2026-10-31 | WATCH — matter-scoped doc review (very early) |
| [thehamzaq/habeas-protocol](https://github.com/thehamzaq/habeas-protocol) | 2 | 2026-10-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [pipaacebedo/juris-sedetc-mcp](https://github.com/pipaacebedo/juris-sedetc-mcp) | 2 | 2026-10-18 | NOT for this office — non-US jurisdiction |
| [lexifina/puerto-rico-law](https://github.com/lexifina/puerto-rico-law) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/portugal-law](https://github.com/lexifina/portugal-law) | 2 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [ip-docketing/ip-docketing](https://github.com/ip-docketing/ip-docketing) | 2 | 2026-08-18 | NOT for this office — prototype/unproven (≤9 stars) |
| [Wolfgangrush/dpdp-law-to-code](https://github.com/Wolfgangrush/dpdp-law-to-code) | 2 | 2026-08-25 | NOT for this office — non-US jurisdiction |
| [Kymylyy/cellar-wrapper](https://github.com/Kymylyy/cellar-wrapper) | 2 | 2026-09-18 | NOT for this office — prototype/unproven (≤9 stars) |
| [Evaldoes/legislacao-br](https://github.com/Evaldoes/legislacao-br) | 2 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [DaandinhoPy94/rag-contract-analyzer](https://github.com/DaandinhoPy94/rag-contract-analyzer) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [pragadish5207/Legal-Lens-Pro](https://github.com/pragadish5207/Legal-Lens-Pro) | 2 | 2026-09-10 | NOT for this office — non-US jurisdiction |
| [Jobikinobi/DIGITAL-Forensics-Toolkit](https://github.com/Jobikinobi/DIGITAL-Forensics-Toolkit) | 2 | 2026-10-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [wch887292/construction-ai-saas](https://github.com/wch887292/construction-ai-saas) | 2 | 2026-11-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [NinjaTraderCodes/dz-legal-assistant](https://github.com/NinjaTraderCodes/dz-legal-assistant) | 2 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [AmanDadsena/NyaySetu](https://github.com/AmanDadsena/NyaySetu) | 2 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [karolpolikarp/ISAP-scraper](https://github.com/karolpolikarp/ISAP-scraper) | 2 | 2026-09-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [johanolofsson72/juradrop](https://github.com/johanolofsson72/juradrop) | 2 | 2026-09-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [chammond510/open-immigration-crm](https://github.com/chammond510/open-immigration-crm) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [JohnDeer-ai/veqtor-mcp](https://github.com/JohnDeer-ai/veqtor-mcp) | 2 | 2026-10-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [juanjimenoizquierdo-ui/ai-act-classifier](https://github.com/juanjimenoizquierdo-ui/ai-act-classifier) | 2 | 2026-05-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [AbdulRehmanMehar/AI-Legal-Document-Analyzer-POC](https://github.com/AbdulRehmanMehar/AI-Legal-Document-Analyzer-POC) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [AyushCoder9/ContraLegal-AI](https://github.com/AyushCoder9/ContraLegal-AI) | 2 | 2026-05-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/italy-law](https://github.com/lexifina/italy-law) | 2 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [AbdullohRR/QonunAI](https://github.com/AbdullohRR/QonunAI) | 2 | 2026-09-03 | NOT for this office — prototype/unproven (≤9 stars) |
| [RLASAF12/Freelance_Legal](https://github.com/RLASAF12/Freelance_Legal) | 2 | 2026-10-04 | NOT for this office — archived |
| [Nekilesh001/Legal-Analyser](https://github.com/Nekilesh001/Legal-Analyser) | 2 | 2026-09-10 | NOT for this office — non-US jurisdiction |
| [MattiasNyqvist/contract-analyzer](https://github.com/MattiasNyqvist/contract-analyzer) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [kevanwee/crimewatch](https://github.com/kevanwee/crimewatch) | 2 | 2026-10-07 | NOT for this office — non-US jurisdiction |
| [hamzamalikyildiz/PactumRAG](https://github.com/hamzamalikyildiz/PactumRAG) | 2 | 2026-09-25 | NOT for this office — prototype/unproven (≤9 stars) |
| [SafeLegalAI/legal-ai-tools](https://github.com/SafeLegalAI/legal-ai-tools) | 2 | 2026-10-22 | NOT for this office — prototype/unproven (≤9 stars) |
| [alea-institute/folio-insights](https://github.com/alea-institute/folio-insights) | 2 | 2026-10-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [AriESQ/hls_caselaw_downloader](https://github.com/AriESQ/hls_caselaw_downloader) | 2 | 2026-11-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [sebastianfoerste/contract-review-eval-harness](https://github.com/sebastianfoerste/contract-review-eval-harness) | 2 | 2026-11-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [hnamyud/LexMind](https://github.com/hnamyud/LexMind) | 2 | 2026-07-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [vanshrana21/Ieee](https://github.com/vanshrana21/Ieee) | 2 | 2026-08-07 | NOT for this office — prototype/unproven (≤9 stars) |
| [LawEngine/cite-bench](https://github.com/LawEngine/cite-bench) | 2 | 2026-08-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [1438388098-glitch/zhuma-fakao-review](https://github.com/1438388098-glitch/zhuma-fakao-review) | 2 | 2026-10-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [SalimMabed/regassist-dz](https://github.com/SalimMabed/regassist-dz) | 2 | 2026-10-31 | NOT for this office — prototype/unproven (≤9 stars) |
| [kennywu411-dev/contract-review-agent](https://github.com/kennywu411-dev/contract-review-agent) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [abstractSJ/lexagent](https://github.com/abstractSJ/lexagent) | 2 | 2026-07-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [infinitule/Legal-Aid-Eligibility-Agent](https://github.com/infinitule/Legal-Aid-Eligibility-Agent) | 2 | 2026-07-26 | NOT for this office — prototype/unproven (≤9 stars) |
| [Sven-Mirana/sales-contract-litigation-zh](https://github.com/Sven-Mirana/sales-contract-litigation-zh) | 2 | 2026-10-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [Anurag-M1/AI-Legal-Team-Agents](https://github.com/Anurag-M1/AI-Legal-Team-Agents) | 2 | 2026-08-22 | NOT for this office — prototype/unproven (≤9 stars) |
| [Halsted312/legal-judge-repeatability](https://github.com/Halsted312/legal-judge-repeatability) | 2 | 2026-09-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [Kanak234/legal-ai](https://github.com/Kanak234/legal-ai) | 2 | 2026-10-31 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/united-states-alaska-law](https://github.com/lexifina/united-states-alaska-law) | 2 | 2026-11-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/pakistan-law](https://github.com/lexifina/pakistan-law) | 2 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [CodeSoul-co/AGENT-Lexpilot](https://github.com/CodeSoul-co/AGENT-Lexpilot) | 2 | 2026-08-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [Wolfgangrush/indian-contracts-drafting-litigation](https://github.com/Wolfgangrush/indian-contracts-drafting-litigation) | 2 | 2026-11-01 | NOT for this office — non-US jurisdiction |
| [Giancyril/Precedent](https://github.com/Giancyril/Precedent) | 2 | 2026-11-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/saudi-arabia-law](https://github.com/lexifina/saudi-arabia-law) | 2 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [lexifina/sweden-law](https://github.com/lexifina/sweden-law) | 2 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [skovnats/SVE-Systemic-Verification-Engineering](https://github.com/skovnats/SVE-Systemic-Verification-Engineering) | 2 | 2026-11-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [zomer-g/Supreme-Court](https://github.com/zomer-g/Supreme-Court) | 2 | 2026-05-06 | NOT for this office — non-US jurisdiction |
| [Its-PrashantTechie/JURIESMIND](https://github.com/Its-PrashantTechie/JURIESMIND) | 2 | 2026-10-20 | NOT for this office — non-US jurisdiction |
| [lexifina/united-states-florida-law](https://github.com/lexifina/united-states-florida-law) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [muhammetatmaca/kira-sozlesme-tarayici-rag-system-mobil-app](https://github.com/muhammetatmaca/kira-sozlesme-tarayici-rag-system-mobil-app) | 2 | 2026-11-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [Ifazawezk/qanun](https://github.com/Ifazawezk/qanun) | 2 | 2026-11-05 | NOT for this office — prototype/unproven (≤9 stars) |
| [tywangq/leasehound](https://github.com/tywangq/leasehound) | 2 | 2026-10-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [paragraflabs/at-ris-mcp](https://github.com/paragraflabs/at-ris-mcp) | 2 | 2026-10-12 | NOT for this office — non-US jurisdiction |
| [ai-agent-orchestrator/langchain-rag-research-agent](https://github.com/ai-agent-orchestrator/langchain-rag-research-agent) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/kosovo-law](https://github.com/lexifina/kosovo-law) | 2 | 2026-11-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [avocatt/cmk-checklist](https://github.com/avocatt/cmk-checklist) | 2 | 2026-06-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [ziffan/lexharmoni](https://github.com/ziffan/lexharmoni) | 2 | 2026-07-25 | NOT for this office — archived |
| [liafacom/AutosXtract](https://github.com/liafacom/AutosXtract) | 2 | 2026-09-04 | NOT for this office — prototype/unproven (≤9 stars) |
| [matematicsolutions/mcp-saos](https://github.com/matematicsolutions/mcp-saos) | 2 | 2026-10-13 | NOT for this office — non-US jurisdiction |
| [wharfe/lex-diff](https://github.com/wharfe/lex-diff) | 2 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [luccas-amorim/atlaspen](https://github.com/luccas-amorim/atlaspen) | 2 | 2026-11-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [Futuruna/futuruna](https://github.com/Futuruna/futuruna) | 2 | 2026-11-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [faruheaisha/cnipa-patent-kit](https://github.com/faruheaisha/cnipa-patent-kit) | 2 | 2026-09-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [neornotl/rightly](https://github.com/neornotl/rightly) | 2 | 2026-09-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [pavan19-06/reguguard-ai](https://github.com/pavan19-06/reguguard-ai) | 2 | 2026-06-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [HunterKK1424/uspto-patent-family-oss](https://github.com/HunterKK1424/uspto-patent-family-oss) | 2 | 2026-07-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [mjyanna/legal-ai-data](https://github.com/mjyanna/legal-ai-data) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [starman69/contract-intelligence](https://github.com/starman69/contract-intelligence) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [FAYANHUIYING/claude-for-legal-HoriZon](https://github.com/FAYANHUIYING/claude-for-legal-HoriZon) | 2 | 2026-07-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [Sayrikey1/Code-and-Clause](https://github.com/Sayrikey1/Code-and-Clause) | 2 | 2026-09-23 | NOT for this office — non-US jurisdiction |
| [PrakharBhushan/kanoonai](https://github.com/PrakharBhushan/kanoonai) | 2 | 2026-10-05 | NOT for this office — non-US jurisdiction |
| [wesky820/Chinese-Claude-Legal-Artifacts](https://github.com/wesky820/Chinese-Claude-Legal-Artifacts) | 2 | 2026-10-30 | NOT for this office — non-US jurisdiction |
| [Alisa007/business-obligations](https://github.com/Alisa007/business-obligations) | 2 | 2026-11-01 | NOT for this office — prototype/unproven (≤9 stars) |
| [angelapaia/web-legal-audit](https://github.com/angelapaia/web-legal-audit) | 2 | 2026-07-07 | NOT for this office — prototype/unproven (≤9 stars) |
| [tukihibiki/openclaw-legal-query](https://github.com/tukihibiki/openclaw-legal-query) | 2 | 2026-09-14 | NOT for this office — prototype/unproven (≤9 stars) |
| [skyedolyn-sys/kimi-fabao](https://github.com/skyedolyn-sys/kimi-fabao) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [RLASAF12/contract-guard-ai](https://github.com/RLASAF12/contract-guard-ai) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/iceland-law](https://github.com/lexifina/iceland-law) | 2 | 2026-11-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [bsgusa/company-lexora-legal](https://github.com/bsgusa/company-lexora-legal) | 2 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [Marshal-Kalynchuk/surewill](https://github.com/Marshal-Kalynchuk/surewill) | 2 | 2025-12-17 | NOT for this office — prototype/unproven (≤9 stars) |
| [rob-otix-ai/lexius](https://github.com/rob-otix-ai/lexius) | 2 | 2026-05-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [bryanstevensacosta/ai-legal-contract-advisor](https://github.com/bryanstevensacosta/ai-legal-contract-advisor) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [TechnoOptics/legal-data](https://github.com/TechnoOptics/legal-data) | 2 | 2026-09-30 | REFERENCE — US statute-of-limitations data |
| [mnbresearch/mnb-claude-skills](https://github.com/mnbresearch/mnb-claude-skills) | 2 | 2026-09-18 | NOT for this office — non-US jurisdiction |
| [john-walkoe/pinecone_assistant_mcp](https://github.com/john-walkoe/pinecone_assistant_mcp) | 2 | 2026-09-18 | NOT for this office — prototype/unproven (≤9 stars) |
| [alexccastilho/gclaude-indexer](https://github.com/alexccastilho/gclaude-indexer) | 2 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [JJWren/FairShare](https://github.com/JJWren/FairShare) | 2 | 2026-08-31 | NOT for this office — prototype/unproven (≤9 stars) |
| [NC-Mark/obscura](https://github.com/NC-Mark/obscura) | 2 | 2026-04-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [AlbertaLawReview/ALR-Verifier](https://github.com/AlbertaLawReview/ALR-Verifier) | 2 | 2026-09-11 | NOT for this office — non-US jurisdiction |
| [1kookieh/sistema-de-peticoes](https://github.com/1kookieh/sistema-de-peticoes) | 2 | 2026-09-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [klein-business/legal-text-mcp-de](https://github.com/klein-business/legal-text-mcp-de) | 2 | 2026-10-09 | NOT for this office — non-US jurisdiction |
| [Korellaindustrial633/rizzo-pii](https://github.com/Korellaindustrial633/rizzo-pii) | 2 | 2026-10-13 | NOT for this office — non-US jurisdiction |
| [Gui-Porto/Lexo](https://github.com/Gui-Porto/Lexo) | 2 | 2026-10-21 | NOT for this office — prototype/unproven (≤9 stars) |
| [ishaan-bhalla/Insaaf-Insight-Labour-Laws-Handbook](https://github.com/ishaan-bhalla/Insaaf-Insight-Labour-Laws-Handbook) | 2 | 2026-10-23 | NOT for this office — non-US jurisdiction |
| [marshall1727/clio-mcp](https://github.com/marshall1727/clio-mcp) | 2 | 2026-10-10 | WATCH — Clio MCP (3rd option) |
| [afsozer/tensip](https://github.com/afsozer/tensip) | 2 | 2026-11-15 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/hong-kong-law](https://github.com/lexifina/hong-kong-law) | 2 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [ilkerokutman/bursa-barosu-knowledge-graph](https://github.com/ilkerokutman/bursa-barosu-knowledge-graph) | 2 | 2026-03-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [antryu/kolaw](https://github.com/antryu/kolaw) | 2 | 2026-05-17 | NOT for this office — non-US jurisdiction |
| [ItsMeTinku/secure-contract-book](https://github.com/ItsMeTinku/secure-contract-book) | 2 | 2026-09-01 | NOT for this office — prototype/unproven (≤9 stars) |
| [sheeryn123/legal-contract-analyzer](https://github.com/sheeryn123/legal-contract-analyzer) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [rj9884/clauseGuard](https://github.com/rj9884/clauseGuard) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [TDahiya/eu-irish-legal-rag](https://github.com/TDahiya/eu-irish-legal-rag) | 2 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [Danielkgr/legal-rag-evaluation](https://github.com/Danielkgr/legal-rag-evaluation) | 2 | 2026-11-03 | NOT for this office — non-US jurisdiction |
| [lexifina/indonesia-law](https://github.com/lexifina/indonesia-law) | 2 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [GusAI40/openclaw](https://github.com/GusAI40/openclaw) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [koutilyaY/docusense](https://github.com/koutilyaY/docusense) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [MoMarcode1/austrian-legal-claude](https://github.com/MoMarcode1/austrian-legal-claude) | 2 | 2026-10-29 | NOT for this office — non-US jurisdiction |
| [NOMOREKKK/contract-review-skill](https://github.com/NOMOREKKK/contract-review-skill) | 2 | 2026-10-30 | NOT for this office — non-US jurisdiction |
| [NyayAssist/nyayassist-mcp](https://github.com/NyayAssist/nyayassist-mcp) | 2 | 2026-10-31 | NOT for this office — non-US jurisdiction |
| [vul-os/molao](https://github.com/vul-os/molao) | 2 | 2026-09-28 | NOT for this office — prototype/unproven (≤9 stars) |
| [arthrod/clause-extract](https://github.com/arthrod/clause-extract) | 2 | 2026-09-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [joelaharris98/legal-ai-engineering-lab](https://github.com/joelaharris98/legal-ai-engineering-lab) | 2 | 2026-09-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [ishandutta2007/Awesome-Legal-Intake-Platform](https://github.com/ishandutta2007/Awesome-Legal-Intake-Platform) | 2 | 2026-09-16 | NOT for this office — prototype/unproven (≤9 stars) |
| [dougdevitre/pro-se-toolkit](https://github.com/dougdevitre/pro-se-toolkit) | 2 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [devwithmohit/Real-Time-Document-Intelligence-Compliance-Engine](https://github.com/devwithmohit/Real-Time-Document-Intelligence-Compliance-Engine) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [taylee9809/budongsan-tax](https://github.com/taylee9809/budongsan-tax) | 2 | 2026-11-16 | NOT for this office — non-US jurisdiction |
| [mt019/law-item-labeler](https://github.com/mt019/law-item-labeler) | 2 | 2026-11-02 | NOT for this office — non-US jurisdiction |
| [delaren47/claude-skills-mx](https://github.com/delaren47/claude-skills-mx) | 2 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [lexifina/united-states-texas-law](https://github.com/lexifina/united-states-texas-law) | 2 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [astetic-dev/dutch-worker-classification-researcher](https://github.com/astetic-dev/dutch-worker-classification-researcher) | 2 | 2026-06-09 | NOT for this office — non-US jurisdiction |
| [maneeshkumar52/legal-document-analyser](https://github.com/maneeshkumar52/legal-document-analyser) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [ehrodan/lexmcp](https://github.com/ehrodan/lexmcp) | 2 | 2026-09-13 | NOT for this office — prototype/unproven (≤9 stars) |
| [paulfxyz/clippy](https://github.com/paulfxyz/clippy) | 2 | 2026-10-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/ireland-law](https://github.com/lexifina/ireland-law) | 2 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [mattmre/EDCOCR-PUBLIC](https://github.com/mattmre/EDCOCR-PUBLIC) | 2 | 2026-06-19 | NOT for this office — prototype/unproven (≤9 stars) |
| [chouenchieh/labor-law-guide](https://github.com/chouenchieh/labor-law-guide) | 2 | 2026-05-27 | NOT for this office — prototype/unproven (≤9 stars) |
| [karthiksuresh007/legal-research-assistant](https://github.com/karthiksuresh007/legal-research-assistant) | 2 | 2026-08-23 | NOT for this office — prototype/unproven (≤9 stars) |
| [jinfengliao9/surveying-law-rag](https://github.com/jinfengliao9/surveying-law-rag) | 2 | 2026-09-28 | NOT for this office — prototype/unproven (≤9 stars) |
| [DoGood-Studio/legal-deadline-calculator](https://github.com/DoGood-Studio/legal-deadline-calculator) | 2 | 2026-10-30 | NOT for this office — prototype/unproven (≤9 stars) |
| [manojmulammagari/CounterNotice](https://github.com/manojmulammagari/CounterNotice) | 2 | 2026-11-02 | NOT for this office — prototype/unproven (≤9 stars) |
| [sshah03/use-citations](https://github.com/sshah03/use-citations) | 2 | 2026-11-07 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/united-states-california-law](https://github.com/lexifina/united-states-california-law) | 2 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/belgium-flanders-law](https://github.com/lexifina/belgium-flanders-law) | 2 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [lucianoschadler44-dot/baflp](https://github.com/lucianoschadler44-dot/baflp) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [thomasbln/Lex-Orchestra](https://github.com/thomasbln/Lex-Orchestra) | 2 | 2026-07-29 | NOT for this office — prototype/unproven (≤9 stars) |
| [mofuteq/contract-question-agent](https://github.com/mofuteq/contract-question-agent) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [chao-niverse/offshore-energy-law-dataset](https://github.com/chao-niverse/offshore-energy-law-dataset) | 2 | 2026-09-06 | NOT for this office — non-US jurisdiction |
| [anirudh12032008/nyaya](https://github.com/anirudh12032008/nyaya) | 2 | 2026-11-03 | NOT for this office — prototype/unproven (≤9 stars) |
| [nikolareljin/denial-shield](https://github.com/nikolareljin/denial-shield) | 2 | 2026-10-19 | NOT for this office — prototype/unproven (≤9 stars) |
| [Bulubulu1230/lexiguard](https://github.com/Bulubulu1230/lexiguard) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [Sven-Mirana/recovery-right-litigation-zh](https://github.com/Sven-Mirana/recovery-right-litigation-zh) | 2 | 2026-10-12 | NOT for this office — prototype/unproven (≤9 stars) |
| [carlditzler/AI-Skills](https://github.com/carlditzler/AI-Skills) | 2 | 2026-11-01 | NOT for this office — prototype/unproven (≤9 stars) |
| [susuxuefa/law-data](https://github.com/susuxuefa/law-data) | 2 | 2026-11-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [Ibrahim-Omar-Almishal/contractlens](https://github.com/Ibrahim-Omar-Almishal/contractlens) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [wengzige/rights-response](https://github.com/wengzige/rights-response) | 2 | 2026-09-06 | NOT for this office — prototype/unproven (≤9 stars) |
| [herakles-dev/tos-analyzer](https://github.com/herakles-dev/tos-analyzer) | 2 | 2026-11-09 | NOT for this office — prototype/unproven (≤9 stars) |
| [lexifina/egypt-law](https://github.com/lexifina/egypt-law) | 2 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Sunburst07/ai-law-monitor](https://github.com/Sunburst07/ai-law-monitor) | 2 | 2026-09-10 | NOT for this office — prototype/unproven (≤9 stars) |
| [Bitcoindefi/agente-smith](https://github.com/Bitcoindefi/agente-smith) | 2 | 2026-09-20 | NOT for this office — non-US jurisdiction |
| [noamrazbuilds/governance-doc-generator](https://github.com/noamrazbuilds/governance-doc-generator) | 2 | 2026-10-24 | NOT for this office — prototype/unproven (≤9 stars) |
| [dvelton/legal-move-tokenization](https://github.com/dvelton/legal-move-tokenization) | 2 | 2026-11-03 | NOT for this office — prototype/unproven (≤9 stars) |
| [Synthos-Logic/penalista-italia](https://github.com/Synthos-Logic/penalista-italia) | 2 | 2026-11-07 | NOT for this office — non-US jurisdiction |
| [mikelninh/gitlaw](https://github.com/mikelninh/gitlaw) | 2 | 2026-11-02 | NOT for this office — non-US jurisdiction |
| [RosenAdvertising/mycase-mcp](https://github.com/RosenAdvertising/mycase-mcp) | 2 | 2026-11-08 | NOT for this office — MyCase, not Clio |
| [lexifina/new-zealand-law](https://github.com/lexifina/new-zealand-law) | 2 | 2026-11-11 | NOT for this office — prototype/unproven (≤9 stars) |
| [yenklabs/j4all-core-platform](https://github.com/yenklabs/j4all-core-platform) | 1 | 2026-05-28 | NOT for this office — no adoption signal (0–1 star) |
| [aykhan-ai/contract-analyzer](https://github.com/aykhan-ai/contract-analyzer) | 1 | 2026-07-08 | NOT for this office — no adoption signal (0–1 star) |
| [Volodymyr4K/clauselens](https://github.com/Volodymyr4K/clauselens) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [Pranjall-Gupta/LexSimplify](https://github.com/Pranjall-Gupta/LexSimplify) | 1 | 2026-09-10 | NOT for this office — non-US jurisdiction |
| [NallellaNihal/AI-Contract-Contradiction-Detector](https://github.com/NallellaNihal/AI-Contract-Contradiction-Detector) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [bryant90s/Verdict](https://github.com/bryant90s/Verdict) | 1 | 2026-03-02 | NOT for this office — no adoption signal (0–1 star) |
| [chris-c-thomas/LexBuild](https://github.com/chris-c-thomas/LexBuild) | 1 | 2026-04-25 | NOT for this office — no adoption signal (0–1 star) |
| [fernandohmachado8/legalfit](https://github.com/fernandohmachado8/legalfit) | 1 | 2026-10-06 | NOT for this office — non-US jurisdiction |
| [chen-friedman/legal-skills](https://github.com/chen-friedman/legal-skills) | 1 | 2026-10-28 | NOT for this office — no adoption signal (0–1 star) |
| [Slash-495/GST-RAG](https://github.com/Slash-495/GST-RAG) | 1 | 2026-10-29 | NOT for this office — non-US jurisdiction |
| [Wolfgangrush/pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) | 1 | 2026-07-19 | NOT for this office — no adoption signal (0–1 star) |
| [mccainchanal-ai/Law-Prof-Toolkit](https://github.com/mccainchanal-ai/Law-Prof-Toolkit) | 1 | 2026-06-03 | NOT for this office — no adoption signal (0–1 star) |
| [liudejun0306-cyber/lawyer-workbench](https://github.com/liudejun0306-cyber/lawyer-workbench) | 1 | 2026-08-11 | NOT for this office — no adoption signal (0–1 star) |
| [Wolfgangrush/ai-brain-india](https://github.com/Wolfgangrush/ai-brain-india) | 1 | 2026-11-01 | NOT for this office — non-US jurisdiction |
| [yabooung/jp-law-citation-graph](https://github.com/yabooung/jp-law-citation-graph) | 1 | 2026-11-04 | NOT for this office — non-US jurisdiction |
| [alesncar/Igapo](https://github.com/alesncar/Igapo) | 1 | 2026-11-08 | NOT for this office — no adoption signal (0–1 star) |
| [maxxexee/anchr](https://github.com/maxxexee/anchr) | 1 | 2026-11-08 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/cognitive-load-ui](https://github.com/dougdevitre/cognitive-load-ui) | 1 | 2026-09-29 | NOT for this office — archived |
| [furkan-berkay/anayasa-ai](https://github.com/furkan-berkay/anayasa-ai) | 1 | 2026-10-14 | NOT for this office — no adoption signal (0–1 star) |
| [emendrix/emendrix](https://github.com/emendrix/emendrix) | 1 | 2026-10-19 | NOT for this office — no adoption signal (0–1 star) |
| [Devraj8068/LegisAI-Court-Hearing-AI-Powered-Preparation-Tool](https://github.com/Devraj8068/LegisAI-Court-Hearing-AI-Powered-Preparation-Tool) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [case-forge/bundletool](https://github.com/case-forge/bundletool) | 1 | 2026-11-07 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/trinidad-and-tobago-law](https://github.com/lexifina/trinidad-and-tobago-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/guatemala-law](https://github.com/lexifina/guatemala-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [Dr-SoloDev/kadirail-ai](https://github.com/Dr-SoloDev/kadirail-ai) | 1 | 2026-05-16 | NOT for this office — non-US jurisdiction |
| [dougdevitre/justice-dev-starter-kit](https://github.com/dougdevitre/justice-dev-starter-kit) | 1 | 2026-04-24 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/justice-components](https://github.com/dougdevitre/justice-components) | 1 | 2026-06-26 | NOT for this office — archived |
| [santanu2402/Legalmind](https://github.com/santanu2402/Legalmind) | 1 | 2026-03-30 | NOT for this office — no adoption signal (0–1 star) |
| [Mark1017520/claude-code-desktop-legal-practice-manual](https://github.com/Mark1017520/claude-code-desktop-legal-practice-manual) | 1 | 2026-08-19 | NOT for this office — no adoption signal (0–1 star) |
| [appleweiping/legal-case-automation](https://github.com/appleweiping/legal-case-automation) | 1 | 2026-10-23 | NOT for this office — non-US jurisdiction |
| [JustinGuese/AgentBureau-402-embodiment-as-a-service](https://github.com/JustinGuese/AgentBureau-402-embodiment-as-a-service) | 1 | 2026-10-27 | NOT for this office — non-US jurisdiction |
| [Ilyan321/haqdar](https://github.com/Ilyan321/haqdar) | 1 | 2026-10-19 | NOT for this office — no adoption signal (0–1 star) |
| [xiaobuqiao710-cmd/legal-agent](https://github.com/xiaobuqiao710-cmd/legal-agent) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [azterizm/legal-rag-verifier](https://github.com/azterizm/legal-rag-verifier) | 1 | 2026-11-03 | NOT for this office — non-US jurisdiction |
| [mhklogs/Legal-AI-Assistant](https://github.com/mhklogs/Legal-AI-Assistant) | 1 | 2026-09-29 | NOT for this office — no adoption signal (0–1 star) |
| [yhc0712/twlaw](https://github.com/yhc0712/twlaw) | 1 | 2026-10-08 | NOT for this office — non-US jurisdiction |
| [JosephFa/redaction-legale-numerique](https://github.com/JosephFa/redaction-legale-numerique) | 1 | 2026-09-16 | NOT for this office — non-US jurisdiction |
| [zitierfest/zitierfest](https://github.com/zitierfest/zitierfest) | 1 | 2026-10-13 | NOT for this office — no adoption signal (0–1 star) |
| [JustineSalinas/clauseguard](https://github.com/JustineSalinas/clauseguard) | 1 | 2026-11-12 | NOT for this office — no adoption signal (0–1 star) |
| [mohammedjaferalshouha/jordanian-labour-rights-calculator](https://github.com/mohammedjaferalshouha/jordanian-labour-rights-calculator) | 1 | 2026-07-30 | NOT for this office — no adoption signal (0–1 star) |
| [mathieuballotma-sketch/lucie](https://github.com/mathieuballotma-sketch/lucie) | 1 | 2026-06-04 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/multilingual-justice](https://github.com/dougdevitre/multilingual-justice) | 1 | 2026-06-26 | NOT for this office — archived |
| [dougdevitre/court-notification-engine](https://github.com/dougdevitre/court-notification-engine) | 1 | 2026-06-26 | NOT for this office — archived |
| [KASHH-4/Legal-Advisor](https://github.com/KASHH-4/Legal-Advisor) | 1 | 2026-04-08 | NOT for this office — no adoption signal (0–1 star) |
| [satyavardhan2k4/legal-analytics](https://github.com/satyavardhan2k4/legal-analytics) | 1 | 2025-08-01 | NOT for this office — no adoption signal (0–1 star) |
| [GSkuza/eu-pl-law-tracker](https://github.com/GSkuza/eu-pl-law-tracker) | 1 | 2026-07-12 | NOT for this office — no adoption signal (0–1 star) |
| [Goku663-pogger/ClauseGuard](https://github.com/Goku663-pogger/ClauseGuard) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [fidpa/datenschutz-rechtsprechung-api](https://github.com/fidpa/datenschutz-rechtsprechung-api) | 1 | 2026-08-29 | NOT for this office — no adoption signal (0–1 star) |
| [open-law-data-thailand/thai-legal-watch](https://github.com/open-law-data-thailand/thai-legal-watch) | 1 | 2026-09-23 | NOT for this office — non-US jurisdiction |
| [Nati874/AI_Court_System](https://github.com/Nati874/AI_Court_System) | 1 | 2026-09-19 | NOT for this office — no adoption signal (0–1 star) |
| [ablakateam/courtlistenerdash](https://github.com/ablakateam/courtlistenerdash) | 1 | 2026-10-06 | NOT for this office — no adoption signal (0–1 star) |
| [hetpatel1b/LEXIGUIDE-AI](https://github.com/hetpatel1b/LEXIGUIDE-AI) | 1 | 2026-10-09 | NOT for this office — no adoption signal (0–1 star) |
| [Vatsal728/courtRoom.ai](https://github.com/Vatsal728/courtRoom.ai) | 1 | 2026-10-27 | NOT for this office — non-US jurisdiction |
| [yubow47-bot/cite-counsel](https://github.com/yubow47-bot/cite-counsel) | 1 | 2026-10-19 | NOT for this office — no adoption signal (0–1 star) |
| [ShibilAhamed701212/LeaseGuardAI-Agent](https://github.com/ShibilAhamed701212/LeaseGuardAI-Agent) | 1 | 2026-10-24 | NOT for this office — no adoption signal (0–1 star) |
| [armaghanrafique/NLP_IR-System-for-Court-Judgements](https://github.com/armaghanrafique/NLP_IR-System-for-Court-Judgements) | 1 | 2026-10-23 | NOT for this office — non-US jurisdiction |
| [lexifina/spain-asturias-law](https://github.com/lexifina/spain-asturias-law) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [RosenAdvertising/actionstep-mcp](https://github.com/RosenAdvertising/actionstep-mcp) | 1 | 2026-11-08 | NOT for this office — Actionstep, not Clio |
| [tronprizma-tech/ishonch](https://github.com/tronprizma-tech/ishonch) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/mauritius-law](https://github.com/lexifina/mauritius-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [ishandutta2007/Awesome-Litigation-Management](https://github.com/ishandutta2007/Awesome-Litigation-Management) | 1 | 2026-09-16 | NOT for this office — no adoption signal (0–1 star) |
| [Hashem-Al-Qurashi/arabic-legal-ai](https://github.com/Hashem-Al-Qurashi/arabic-legal-ai) | 1 | 2026-03-03 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/justice-workflow-engine](https://github.com/dougdevitre/justice-workflow-engine) | 1 | 2026-06-26 | NOT for this office — archived |
| [skyedolyn-sys/cc-nda-onepass](https://github.com/skyedolyn-sys/cc-nda-onepass) | 1 | 2026-07-13 | NOT for this office — no adoption signal (0–1 star) |
| [CharlesMfouapon/olc](https://github.com/CharlesMfouapon/olc) | 1 | 2026-08-16 | NOT for this office — no adoption signal (0–1 star) |
| [pulkitKher/LexAI](https://github.com/pulkitKher/LexAI) | 1 | 2026-08-17 | NOT for this office — non-US jurisdiction |
| [NDDimension/contractiq-ai](https://github.com/NDDimension/contractiq-ai) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [pariksith/CASEFLOW](https://github.com/pariksith/CASEFLOW) | 1 | 2026-09-29 | NOT for this office — non-US jurisdiction |
| [vickywu97/verified-chinese-law-kb](https://github.com/vickywu97/verified-chinese-law-kb) | 1 | 2026-09-28 | NOT for this office — non-US jurisdiction |
| [mansurxongemini/yurist-murojaat-bot](https://github.com/mansurxongemini/yurist-murojaat-bot) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [dankofly/de-at-recht](https://github.com/dankofly/de-at-recht) | 1 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [tanko-r/Ambrose](https://github.com/tanko-r/Ambrose) | 1 | 2026-10-30 | NOT for this office — no adoption signal (0–1 star) |
| [ai-agent-orchestrator/legal-intake-fastapi-lab](https://github.com/ai-agent-orchestrator/legal-intake-fastapi-lab) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [Mharbulous/probanda-dev](https://github.com/Mharbulous/probanda-dev) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [emtcmca/claude-for-legal-billing](https://github.com/emtcmca/claude-for-legal-billing) | 1 | 2026-08-04 | WATCH — billing plugin (prototype) |
| [adhipatya3552/LegalEase](https://github.com/adhipatya3552/LegalEase) | 1 | 2026-07-04 | NOT for this office — non-US jurisdiction |
| [noamrazbuilds/regulatory-change-monitor](https://github.com/noamrazbuilds/regulatory-change-monitor) | 1 | 2026-07-10 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/justice-analytics](https://github.com/dougdevitre/justice-analytics) | 1 | 2026-09-29 | NOT for this office — archived |
| [deedbox-maintainers/deedbox-app](https://github.com/deedbox-maintainers/deedbox-app) | 1 | 2026-09-24 | NOT for this office — 1-star prototype |
| [emmcygn/legal-rag-eval](https://github.com/emmcygn/legal-rag-eval) | 1 | 2026-09-06 | NOT for this office — no adoption signal (0–1 star) |
| [CHARUMATHID380/concordia-contract-review](https://github.com/CHARUMATHID380/concordia-contract-review) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [gbrussich52/awesome-legal-mcp-servers](https://github.com/gbrussich52/awesome-legal-mcp-servers) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [sanskar-94/legal-research-assistant](https://github.com/sanskar-94/legal-research-assistant) | 1 | 2026-11-02 | NOT for this office — non-US jurisdiction |
| [wyj3322187/yuejuan-assistant](https://github.com/wyj3322187/yuejuan-assistant) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [matematicsolutions/mcp-eu-sparql](https://github.com/matematicsolutions/mcp-eu-sparql) | 1 | 2026-10-13 | NOT for this office — no adoption signal (0–1 star) |
| [b33kman/special-education-due-process-complaint](https://github.com/b33kman/special-education-due-process-complaint) | 1 | 2026-10-10 | NOT for this office — no adoption signal (0–1 star) |
| [kleogeos/contract-checklist-cli](https://github.com/kleogeos/contract-checklist-cli) | 1 | 2026-10-18 | NOT for this office — no adoption signal (0–1 star) |
| [GraphicMiles/Legallyunbullied](https://github.com/GraphicMiles/Legallyunbullied) | 1 | 2026-11-08 | NOT for this office — non-US jurisdiction |
| [PhilipsDang/matterloom](https://github.com/PhilipsDang/matterloom) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [GunnarMUC/notar-gnotkg-assistent](https://github.com/GunnarMUC/notar-gnotkg-assistent) | 1 | 2026-08-04 | NOT for this office — no adoption signal (0–1 star) |
| [ashleysally00/legal-ai-governance-tool](https://github.com/ashleysally00/legal-ai-governance-tool) | 1 | 2026-02-05 | NOT for this office — no adoption signal (0–1 star) |
| [akashchandradas7/legal-ai-rag-system](https://github.com/akashchandradas7/legal-ai-rag-system) | 1 | 2026-08-23 | NOT for this office — no adoption signal (0–1 star) |
| [DvyanshuM9521/LexoraAI](https://github.com/DvyanshuM9521/LexoraAI) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [elyse-deq/Case-Matter-Brief](https://github.com/elyse-deq/Case-Matter-Brief) | 1 | 2026-09-23 | NOT for this office — no adoption signal (0–1 star) |
| [mityda/ClauseKeeper](https://github.com/mityda/ClauseKeeper) | 1 | 2026-10-24 | NOT for this office — no adoption signal (0–1 star) |
| [Sabersmaster9/ForenAgent](https://github.com/Sabersmaster9/ForenAgent) | 1 | 2026-10-26 | NOT for this office — no adoption signal (0–1 star) |
| [Beakpoint-Insights/Quill](https://github.com/Beakpoint-Insights/Quill) | 1 | 2026-11-01 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/justice-navigator](https://github.com/dougdevitre/justice-navigator) | 1 | 2026-09-29 | NOT for this office — archived |
| [akhil15123/case-pilot-legal-ai-prototype](https://github.com/akhil15123/case-pilot-legal-ai-prototype) | 1 | 2026-10-07 | NOT for this office — no adoption signal (0–1 star) |
| [RLASAF12/legal-draft-ai](https://github.com/RLASAF12/legal-draft-ai) | 1 | 2026-10-04 | NOT for this office — archived |
| [lcssurf/escritorio-digital](https://github.com/lcssurf/escritorio-digital) | 1 | 2026-10-12 | NOT for this office — no adoption signal (0–1 star) |
| [mineco-de/Paragrafy](https://github.com/mineco-de/Paragrafy) | 1 | 2026-10-12 | NOT for this office — no adoption signal (0–1 star) |
| [huodebing-alt/Agentic-Law-Firm](https://github.com/huodebing-alt/Agentic-Law-Firm) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [GvHildebrand/negotiator](https://github.com/GvHildebrand/negotiator) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [shubhamvijaykawde/CiteShield](https://github.com/shubhamvijaykawde/CiteShield) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [tpt-solutions/tpt-court](https://github.com/tpt-solutions/tpt-court) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [Shashwat1729/contract-trap-harness](https://github.com/Shashwat1729/contract-trap-harness) | 1 | 2026-11-13 | NOT for this office — no adoption signal (0–1 star) |
| [metadatastician/authority-watch](https://github.com/metadatastician/authority-watch) | 1 | 2026-11-07 | NOT for this office — non-US jurisdiction |
| [scottdhughes/llm-counsel](https://github.com/scottdhughes/llm-counsel) | 1 | 2026-11-17 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/lithuania-law](https://github.com/lexifina/lithuania-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [RamonRiosJr/terms-and-conditions-generator](https://github.com/RamonRiosJr/terms-and-conditions-generator) | 1 | 2026-05-01 | NOT for this office — no adoption signal (0–1 star) |
| [toxirerkinov70-commits/huquq-ai](https://github.com/toxirerkinov70-commits/huquq-ai) | 1 | 2026-08-02 | NOT for this office — no adoption signal (0–1 star) |
| [noamrazbuilds/vendor-risk-assessor](https://github.com/noamrazbuilds/vendor-risk-assessor) | 1 | 2026-06-25 | NOT for this office — no adoption signal (0–1 star) |
| [cbmak75/lawyery-website](https://github.com/cbmak75/lawyery-website) | 1 | 2026-04-17 | NOT for this office — non-US jurisdiction |
| [manishklach/whatsapp-tma-bot](https://github.com/manishklach/whatsapp-tma-bot) | 1 | 2026-08-31 | NOT for this office — non-US jurisdiction |
| [PavanUDD/clauselens](https://github.com/PavanUDD/clauselens) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [cbmak75/legalaid](https://github.com/cbmak75/legalaid) | 1 | 2026-09-13 | NOT for this office — no adoption signal (0–1 star) |
| [walbarellos/LexNode](https://github.com/walbarellos/LexNode) | 1 | 2026-10-21 | NOT for this office — non-US jurisdiction |
| [dougdevitre/digital-literacy-sim](https://github.com/dougdevitre/digital-literacy-sim) | 1 | 2026-09-29 | NOT for this office — archived |
| [raghavpli515/Legal-contract-LLM-fine-tuning-with-evaluation](https://github.com/raghavpli515/Legal-contract-LLM-fine-tuning-with-evaluation) | 1 | 2026-10-11 | NOT for this office — no adoption signal (0–1 star) |
| [Bidda-Ai/bidda-mcp](https://github.com/Bidda-Ai/bidda-mcp) | 1 | 2026-10-14 | NOT for this office — no adoption signal (0–1 star) |
| [pakistancaselaw/pakistan-case-law-mcp](https://github.com/pakistancaselaw/pakistan-case-law-mcp) | 1 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [vabhishekprakash/Bail_Reckoner](https://github.com/vabhishekprakash/Bail_Reckoner) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/australia-new-south-wales-law](https://github.com/lexifina/australia-new-south-wales-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [lexifina/germany-saxony-law](https://github.com/lexifina/germany-saxony-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [lexifina/united-states-tennessee-law](https://github.com/lexifina/united-states-tennessee-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [TheOneAbovELL/legal-lens-backend](https://github.com/TheOneAbovELL/legal-lens-backend) | 1 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [RosenAdvertising/smokeball-mcp](https://github.com/RosenAdvertising/smokeball-mcp) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [Iustamedica/lectura-documentos](https://github.com/Iustamedica/lectura-documentos) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/slovenia-law](https://github.com/lexifina/slovenia-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [Wolfgangrush/Citation-Parser](https://github.com/Wolfgangrush/Citation-Parser) | 1 | 2026-07-28 | NOT for this office — no adoption signal (0–1 star) |
| [openbankruptcyproject/bankruptcy-discharge-screener](https://github.com/openbankruptcyproject/bankruptcy-discharge-screener) | 1 | 2026-08-16 | NOT for this office — no adoption signal (0–1 star) |
| [Harshith0906/JUSMATE](https://github.com/Harshith0906/JUSMATE) | 1 | 2026-05-22 | NOT for this office — no adoption signal (0–1 star) |
| [AlanC12138/Law_RAG](https://github.com/AlanC12138/Law_RAG) | 1 | 2026-05-27 | NOT for this office — no adoption signal (0–1 star) |
| [Wooinxlkz/fine-print-guardian](https://github.com/Wooinxlkz/fine-print-guardian) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [cgcv1961-design/ai-contract-risk-analyzer](https://github.com/cgcv1961-design/ai-contract-risk-analyzer) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [dapl-sggov/akn-pt](https://github.com/dapl-sggov/akn-pt) | 1 | 2026-09-18 | NOT for this office — non-US jurisdiction |
| [baberwaldhruv/VakilAI](https://github.com/baberwaldhruv/VakilAI) | 1 | 2026-09-19 | NOT for this office — no adoption signal (0–1 star) |
| [Ingetista/JustIA-Legal-NLP-Architecture](https://github.com/Ingetista/JustIA-Legal-NLP-Architecture) | 1 | 2026-09-23 | NOT for this office — non-US jurisdiction |
| [Eyokurt/dont-get-sued-skill](https://github.com/Eyokurt/dont-get-sued-skill) | 1 | 2026-10-31 | NOT for this office — no adoption signal (0–1 star) |
| [api-evangelist/supio](https://github.com/api-evangelist/supio) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [SriniV-1/legal-risk-mapper](https://github.com/SriniV-1/legal-risk-mapper) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [John-Athanassious-seagen2/SpotHopper](https://github.com/John-Athanassious-seagen2/SpotHopper) | 1 | 2026-10-30 | NOT for this office — no adoption signal (0–1 star) |
| [byjoellobo/saboot](https://github.com/byjoellobo/saboot) | 1 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [Rrosario88/PlayBookRedline](https://github.com/Rrosario88/PlayBookRedline) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [rakib-nyc/verascite](https://github.com/rakib-nyc/verascite) | 1 | 2026-11-15 | NOT for this office — no adoption signal (0–1 star) |
| [nkostelnik/legal-engineer-bootcamp](https://github.com/nkostelnik/legal-engineer-bootcamp) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [DiegoRomanP/lexitrace-legal-evidence-rag](https://github.com/DiegoRomanP/lexitrace-legal-evidence-rag) | 1 | 2026-09-01 | NOT for this office — no adoption signal (0–1 star) |
| [vishwa-aloka-16/ross-webapp](https://github.com/vishwa-aloka-16/ross-webapp) | 1 | 2026-08-21 | NOT for this office — no adoption signal (0–1 star) |
| [IshwariPatil1904/legal_case_management](https://github.com/IshwariPatil1904/legal_case_management) | 1 | 2026-06-08 | NOT for this office — no adoption signal (0–1 star) |
| [devxbynikhil/LegalMitra](https://github.com/devxbynikhil/LegalMitra) | 1 | 2026-03-23 | NOT for this office — non-US jurisdiction |
| [andersonmoegel/Consultor-Tributario-AI](https://github.com/andersonmoegel/Consultor-Tributario-AI) | 1 | 2026-08-08 | NOT for this office — non-US jurisdiction |
| [randylahey-dev/ProbateCase.ai](https://github.com/randylahey-dev/ProbateCase.ai) | 1 | 2026-06-26 | NOT for this office — no adoption signal (0–1 star) |
| [Hossain-Arafat/LegalEase-BD](https://github.com/Hossain-Arafat/LegalEase-BD) | 1 | 2026-06-24 | NOT for this office — non-US jurisdiction |
| [alain-chavez/lft_rag](https://github.com/alain-chavez/lft_rag) | 1 | 2026-05-28 | NOT for this office — non-US jurisdiction |
| [RLASAF12/LegalMate-AI](https://github.com/RLASAF12/LegalMate-AI) | 1 | 2026-10-04 | NOT for this office — archived |
| [Anand1522/Day-20-AI-Contract-Red-Flag-Detector](https://github.com/Anand1522/Day-20-AI-Contract-Red-Flag-Detector) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [CrazyDubya/courthouse](https://github.com/CrazyDubya/courthouse) | 1 | 2026-09-14 | NOT for this office — archived |
| [cs2112-hack/NvidiaxDell](https://github.com/cs2112-hack/NvidiaxDell) | 1 | 2026-09-16 | NOT for this office — no adoption signal (0–1 star) |
| [matematicsolutions/mcp-krs](https://github.com/matematicsolutions/mcp-krs) | 1 | 2026-10-13 | NOT for this office — non-US jurisdiction |
| [matematicsolutions/mcp-isap](https://github.com/matematicsolutions/mcp-isap) | 1 | 2026-10-13 | NOT for this office — non-US jurisdiction |
| [Govindrm7/deal-intelligence-ai](https://github.com/Govindrm7/deal-intelligence-ai) | 1 | 2026-10-23 | NOT for this office — no adoption signal (0–1 star) |
| [asimokat/imzala-eklenti](https://github.com/asimokat/imzala-eklenti) | 1 | 2026-10-23 | NOT for this office — no adoption signal (0–1 star) |
| [kholkink/tax-corpus](https://github.com/kholkink/tax-corpus) | 1 | 2026-10-27 | NOT for this office — non-US jurisdiction |
| [skraptt/eu-fair-design](https://github.com/skraptt/eu-fair-design) | 1 | 2026-10-17 | NOT for this office — no adoption signal (0–1 star) |
| [miras05/adal-kenesshi](https://github.com/miras05/adal-kenesshi) | 1 | 2026-11-02 | NOT for this office — no adoption signal (0–1 star) |
| [jmilheiro73/legal-rag-eval](https://github.com/jmilheiro73/legal-rag-eval) | 1 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [Danielkgr/contract-clause-classifier](https://github.com/Danielkgr/contract-clause-classifier) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [bprakashputta/contract-review-ai](https://github.com/bprakashputta/contract-review-ai) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/united-states-wyoming-law](https://github.com/lexifina/united-states-wyoming-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [SaurabhPagrut/myadvokit-app](https://github.com/SaurabhPagrut/myadvokit-app) | 1 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [Duke0503/themis-mcp](https://github.com/Duke0503/themis-mcp) | 1 | 2026-11-17 | NOT for this office — archived |
| [sfc-gh-jkang/legal-doc-ai-demo](https://github.com/sfc-gh-jkang/legal-doc-ai-demo) | 1 | 2026-06-29 | NOT for this office — no adoption signal (0–1 star) |
| [advocatebhatnagar/filing-redactor](https://github.com/advocatebhatnagar/filing-redactor) | 1 | 2026-08-15 | NOT for this office — non-US jurisdiction |
| [gterranova/normaplus](https://github.com/gterranova/normaplus) | 1 | 2026-09-11 | NOT for this office — non-US jurisdiction |
| [vickywu97/compliance-triangle](https://github.com/vickywu97/compliance-triangle) | 1 | 2026-09-16 | NOT for this office — no adoption signal (0–1 star) |
| [mihirkavi/uspto-patent-research-plugin](https://github.com/mihirkavi/uspto-patent-research-plugin) | 1 | 2026-10-26 | NOT for this office — no adoption signal (0–1 star) |
| [johnsmithCA-sta/law-fetch](https://github.com/johnsmithCA-sta/law-fetch) | 1 | 2026-09-30 | NOT for this office — no adoption signal (0–1 star) |
| [harsh-1-code/Nyaya-AI](https://github.com/harsh-1-code/Nyaya-AI) | 1 | 2026-09-24 | NOT for this office — no adoption signal (0–1 star) |
| [mansurxongemini/Huquqplus.uz](https://github.com/mansurxongemini/Huquqplus.uz) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [clearfield-labs/ranql-skills](https://github.com/clearfield-labs/ranql-skills) | 1 | 2026-10-31 | NOT for this office — no adoption signal (0–1 star) |
| [paritoshtripathi935/MiniHarvery](https://github.com/paritoshtripathi935/MiniHarvery) | 1 | 2026-10-31 | NOT for this office — non-US jurisdiction |
| [franciszver/lexforge](https://github.com/franciszver/lexforge) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [SuperMarioYL/clauseanchor](https://github.com/SuperMarioYL/clauseanchor) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [vroomfondel/arley](https://github.com/vroomfondel/arley) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [baja-labs/us-federal-law](https://github.com/baja-labs/us-federal-law) | 1 | 2026-11-15 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/cote-divoire-law](https://github.com/lexifina/cote-divoire-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [BaptistaZ/rag-imobiliario-pt](https://github.com/BaptistaZ/rag-imobiliario-pt) | 1 | 2026-07-24 | NOT for this office — non-US jurisdiction |
| [arishtanemi3007/contract-bot](https://github.com/arishtanemi3007/contract-bot) | 1 | 2026-04-09 | NOT for this office — no adoption signal (0–1 star) |
| [fbmoulin/planloop](https://github.com/fbmoulin/planloop) | 1 | 2026-07-11 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/court-simulation-sandbox](https://github.com/dougdevitre/court-simulation-sandbox) | 1 | 2026-06-26 | NOT for this office — archived |
| [PranavGupta1406/Voice-FIR](https://github.com/PranavGupta1406/Voice-FIR) | 1 | 2026-09-20 | NOT for this office — non-US jurisdiction |
| [warpirate/clauseiq](https://github.com/warpirate/clauseiq) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [waqasshah88/legalcopilot](https://github.com/waqasshah88/legalcopilot) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [245678000000/lawdesk](https://github.com/245678000000/lawdesk) | 1 | 2026-10-28 | NOT for this office — no adoption signal (0–1 star) |
| [deekshi07/court_data_fetch](https://github.com/deekshi07/court_data_fetch) | 1 | 2026-10-22 | NOT for this office — no adoption signal (0–1 star) |
| [mscnegocio-del/Folio](https://github.com/mscnegocio-del/Folio) | 1 | 2026-10-21 | NOT for this office — no adoption signal (0–1 star) |
| [subki72/Legal-Chatbot](https://github.com/subki72/Legal-Chatbot) | 1 | 2026-10-24 | NOT for this office — non-US jurisdiction |
| [prabhas0705/AuditRAG](https://github.com/prabhas0705/AuditRAG) | 1 | 2026-09-28 | NOT for this office — no adoption signal (0–1 star) |
| [aliabdm/plainaid](https://github.com/aliabdm/plainaid) | 1 | 2026-11-01 | NOT for this office — no adoption signal (0–1 star) |
| [alesncar/NomiBot](https://github.com/alesncar/NomiBot) | 1 | 2026-11-08 | NOT for this office — no adoption signal (0–1 star) |
| [liujunchao-nju/gutachten-cn](https://github.com/liujunchao-nju/gutachten-cn) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [lexifina/ghana-law](https://github.com/lexifina/ghana-law) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [faheemkhaskheli9/pakistani-lawyer-ai](https://github.com/faheemkhaskheli9/pakistani-lawyer-ai) | 1 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [KDtech-dev/JusExplica](https://github.com/KDtech-dev/JusExplica) | 1 | 2026-11-01 | NOT for this office — no adoption signal (0–1 star) |
| [heyuxuan0209/Lawyer-AI](https://github.com/heyuxuan0209/Lawyer-AI) | 1 | 2026-08-06 | NOT for this office — no adoption signal (0–1 star) |
| [gartmeier/almalex](https://github.com/gartmeier/almalex) | 1 | 2026-08-11 | NOT for this office — non-US jurisdiction |
| [Anas-Rehman/Automated-Daily-Digest](https://github.com/Anas-Rehman/Automated-Daily-Digest) | 1 | 2026-07-25 | NOT for this office — no adoption signal (0–1 star) |
| [GeoJordan/ai-legal-evidence-processing-platform](https://github.com/GeoJordan/ai-legal-evidence-processing-platform) | 1 | 2026-08-21 | NOT for this office — no adoption signal (0–1 star) |
| [kecir-mohamed/qanuni](https://github.com/kecir-mohamed/qanuni) | 1 | 2026-07-12 | NOT for this office — non-US jurisdiction |
| [Leonardorf/aleph-rag-legal](https://github.com/Leonardorf/aleph-rag-legal) | 1 | 2026-09-04 | NOT for this office — no adoption signal (0–1 star) |
| [roshworldwide/sankalp-x](https://github.com/roshworldwide/sankalp-x) | 1 | 2026-09-18 | NOT for this office — no adoption signal (0–1 star) |
| [kvdhanush06/TermsGuard](https://github.com/kvdhanush06/TermsGuard) | 1 | 2026-09-20 | NOT for this office — no adoption signal (0–1 star) |
| [rubberneckrepair179/compliance-gpt](https://github.com/rubberneckrepair179/compliance-gpt) | 1 | 2026-10-12 | NOT for this office — no adoption signal (0–1 star) |
| [Zubairilyas1/Jurista](https://github.com/Zubairilyas1/Jurista) | 1 | 2026-10-15 | NOT for this office — non-US jurisdiction |
| [LexaurinTheDog/esbirka-skill](https://github.com/LexaurinTheDog/esbirka-skill) | 1 | 2026-10-22 | NOT for this office — no adoption signal (0–1 star) |
| [Abood-02/jlegal-chatbot](https://github.com/Abood-02/jlegal-chatbot) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [CassieMarie0728/void-repo-docs](https://github.com/CassieMarie0728/void-repo-docs) | 1 | 2026-10-31 | NOT for this office — no adoption signal (0–1 star) |
| [mansurxongemini/inclusive-legal-rag](https://github.com/mansurxongemini/inclusive-legal-rag) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [api-evangelist/co-legal-be](https://github.com/api-evangelist/co-legal-be) | 1 | 2026-10-29 | NOT for this office — non-US jurisdiction |
| [Sam15b/TaxLens](https://github.com/Sam15b/TaxLens) | 1 | 2026-11-09 | NOT for this office — non-US jurisdiction |
| [lexifina/india-maharashtra-law](https://github.com/lexifina/india-maharashtra-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [TrashChu0516/law-vault](https://github.com/TrashChu0516/law-vault) | 1 | 2026-10-25 | NOT for this office — no adoption signal (0–1 star) |
| [migaceta/skills-claude-derecho-mx](https://github.com/migaceta/skills-claude-derecho-mx) | 1 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [susuxuefa/susujuris-intro](https://github.com/susuxuefa/susujuris-intro) | 1 | 2026-11-13 | NOT for this office — no adoption signal (0–1 star) |
| [vnmoorthy/nda-review-nemotron](https://github.com/vnmoorthy/nda-review-nemotron) | 1 | 2026-11-13 | NOT for this office — no adoption signal (0–1 star) |
| [baja-labs/leyes-federales-mx](https://github.com/baja-labs/leyes-federales-mx) | 1 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [alliecatowo/legalease-ai](https://github.com/alliecatowo/legalease-ai) | 1 | 2026-11-12 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/finland-law](https://github.com/lexifina/finland-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Hrithik875/JustiBot](https://github.com/Hrithik875/JustiBot) | 1 | 2026-07-18 | NOT for this office — non-US jurisdiction |
| [kwabenayeboah1/Legal-AI-Agent](https://github.com/kwabenayeboah1/Legal-AI-Agent) | 1 | 2026-07-11 | NOT for this office — non-US jurisdiction |
| [harshakl03/NyayPath](https://github.com/harshakl03/NyayPath) | 1 | 2025-09-15 | NOT for this office — non-US jurisdiction |
| [balaji049/nyay_ai_legal_advisor](https://github.com/balaji049/nyay_ai_legal_advisor) | 1 | 2026-04-10 | NOT for this office — no adoption signal (0–1 star) |
| [Waris-Ali786/Verdict-Ai](https://github.com/Waris-Ali786/Verdict-Ai) | 1 | 2026-06-05 | NOT for this office — non-US jurisdiction |
| [rhain-r/legal-due-diligence-orchestrator](https://github.com/rhain-r/legal-due-diligence-orchestrator) | 1 | 2026-08-22 | NOT for this office — no adoption signal (0–1 star) |
| [1977-code/due-diligence-ru](https://github.com/1977-code/due-diligence-ru) | 1 | 2026-08-29 | NOT for this office — no adoption signal (0–1 star) |
| [gsavla6-hue/ai-contract-analyzer](https://github.com/gsavla6-hue/ai-contract-analyzer) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [noamrazbuilds/redline-summarizer](https://github.com/noamrazbuilds/redline-summarizer) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [tamdwin23-ux/ai-contract-intelligence-platform](https://github.com/tamdwin23-ux/ai-contract-intelligence-platform) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [nisamaasoglu/Titulus](https://github.com/nisamaasoglu/Titulus) | 1 | 2026-09-09 | NOT for this office — no adoption signal (0–1 star) |
| [callmezaa/contract-chill](https://github.com/callmezaa/contract-chill) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [mralaminahamed/bd-legal-rag](https://github.com/mralaminahamed/bd-legal-rag) | 1 | 2026-09-02 | NOT for this office — non-US jurisdiction |
| [shoaibkhan-sde/LegalLens](https://github.com/shoaibkhan-sde/LegalLens) | 1 | 2026-09-21 | NOT for this office — no adoption signal (0–1 star) |
| [eqramul01/Desktop-Organization-ChowdhurySelfRep](https://github.com/eqramul01/Desktop-Organization-ChowdhurySelfRep) | 1 | 2026-09-24 | NOT for this office — no adoption signal (0–1 star) |
| [techAsmita/Pactra-AI-Project](https://github.com/techAsmita/Pactra-AI-Project) | 1 | 2026-10-31 | NOT for this office — no adoption signal (0–1 star) |
| [feudson97-a11y/lexia-legal-assistant](https://github.com/feudson97-a11y/lexia-legal-assistant) | 1 | 2026-10-10 | NOT for this office — no adoption signal (0–1 star) |
| [johan8124/civictrail](https://github.com/johan8124/civictrail) | 1 | 2026-09-28 | NOT for this office — no adoption signal (0–1 star) |
| [Wolfgangrush/Wolfgangrush.github.io](https://github.com/Wolfgangrush/Wolfgangrush.github.io) | 1 | 2026-10-14 | NOT for this office — no adoption signal (0–1 star) |
| [LexFlowApp/LexFlow](https://github.com/LexFlowApp/LexFlow) | 1 | 2026-10-18 | NOT for this office — no adoption signal (0–1 star) |
| [varunk130/ai-legal-agents-skills-os](https://github.com/varunk130/ai-legal-agents-skills-os) | 1 | 2026-11-08 | NOT for this office — no adoption signal (0–1 star) |
| [janainadomingos-jda/organiza-reclamacao-consumidor](https://github.com/janainadomingos-jda/organiza-reclamacao-consumidor) | 1 | 2026-11-07 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/uruguay-law](https://github.com/lexifina/uruguay-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [meenaezzou-tech/spcuf](https://github.com/meenaezzou-tech/spcuf) | 1 | 2026-04-13 | NOT for this office — no adoption signal (0–1 star) |
| [myfilms79/california-civil-litigation-legal-ai-corrections](https://github.com/myfilms79/california-civil-litigation-legal-ai-corrections) | 1 | 2026-07-25 | NOT for this office — no adoption signal (0–1 star) |
| [anticipate218/invention-patent-skill](https://github.com/anticipate218/invention-patent-skill) | 1 | 2026-09-20 | NOT for this office — no adoption signal (0–1 star) |
| [deevredd/legal-negotiation-agent](https://github.com/deevredd/legal-negotiation-agent) | 1 | 2026-09-11 | NOT for this office — no adoption signal (0–1 star) |
| [SahilBandhate7/ai-contract-analysis-system](https://github.com/SahilBandhate7/ai-contract-analysis-system) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/case-continuity-engine](https://github.com/dougdevitre/case-continuity-engine) | 1 | 2026-09-29 | NOT for this office — archived |
| [brianphu2310/Law_Firm_Operations_Intelliigence](https://github.com/brianphu2310/Law_Firm_Operations_Intelliigence) | 1 | 2026-10-06 | NOT for this office — no adoption signal (0–1 star) |
| [rynclick/Pahami](https://github.com/rynclick/Pahami) | 1 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [F-Boivin/RAG_CSJN_AI_ENG](https://github.com/F-Boivin/RAG_CSJN_AI_ENG) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/united-states-arizona-law](https://github.com/lexifina/united-states-arizona-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/slovakia-law](https://github.com/lexifina/slovakia-law) | 1 | 2026-11-13 | NOT for this office — no adoption signal (0–1 star) |
| [KaanGoker/EU-AI-Act-RAG-Screener](https://github.com/KaanGoker/EU-AI-Act-RAG-Screener) | 1 | 2026-11-13 | NOT for this office — no adoption signal (0–1 star) |
| [Lexanon-legaltech/Layer](https://github.com/Lexanon-legaltech/Layer) | 1 | 2026-07-29 | NOT for this office — non-US jurisdiction |
| [anitaxokojie/AURA-Legal-Framework](https://github.com/anitaxokojie/AURA-Legal-Framework) | 1 | 2026-01-19 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/justice-experiment-lab](https://github.com/dougdevitre/justice-experiment-lab) | 1 | 2026-06-26 | NOT for this office — archived |
| [kl3inIT/traffic-law-chatbot](https://github.com/kl3inIT/traffic-law-chatbot) | 1 | 2026-04-18 | NOT for this office — non-US jurisdiction |
| [sarcascoder/Flaiw](https://github.com/sarcascoder/Flaiw) | 1 | 2026-08-09 | NOT for this office — non-US jurisdiction |
| [GunnarMUC/notar-gnotkg-assist-euaiact](https://github.com/GunnarMUC/notar-gnotkg-assist-euaiact) | 1 | 2026-08-17 | NOT for this office — no adoption signal (0–1 star) |
| [Kevin-2099/Analizador-de-contratos](https://github.com/Kevin-2099/Analizador-de-contratos) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [sai-3107/LegalAstra](https://github.com/sai-3107/LegalAstra) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [balwierz/sejm2git](https://github.com/balwierz/sejm2git) | 1 | 2026-09-27 | NOT for this office — non-US jurisdiction |
| [dougdevitre/mobile-court-access](https://github.com/dougdevitre/mobile-court-access) | 1 | 2026-09-29 | NOT for this office — archived |
| [Lagatorase/clausescout](https://github.com/Lagatorase/clausescout) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [ThePhysic/legal-ai](https://github.com/ThePhysic/legal-ai) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [Aryan-lomte05/LawBench](https://github.com/Aryan-lomte05/LawBench) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [ElisaRumSolberg/clearrights](https://github.com/ElisaRumSolberg/clearrights) | 1 | 2026-10-21 | NOT for this office — non-US jurisdiction |
| [Muna0/markman](https://github.com/Muna0/markman) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/croatia-law](https://github.com/lexifina/croatia-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [rafaeelprado/crivo](https://github.com/rafaeelprado/crivo) | 1 | 2026-11-12 | NOT for this office — no adoption signal (0–1 star) |
| [Jusratio/jusratio-mcp-server](https://github.com/Jusratio/jusratio-mcp-server) | 1 | 2026-11-15 | NOT for this office — no adoption signal (0–1 star) |
| [IvanJS17/litt](https://github.com/IvanJS17/litt) | 1 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [arthrod/secagrextractor](https://github.com/arthrod/secagrextractor) | 1 | 2026-05-18 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/legal-ai-guardrails](https://github.com/dougdevitre/legal-ai-guardrails) | 1 | 2026-06-26 | NOT for this office — archived |
| [sandip-pathe/arin](https://github.com/sandip-pathe/arin) | 1 | 2026-07-02 | NOT for this office — no adoption signal (0–1 star) |
| [tarunag10/legal-ops-agents](https://github.com/tarunag10/legal-ops-agents) | 1 | 2026-05-31 | NOT for this office — no adoption signal (0–1 star) |
| [codershiyar/nederlandse-wetgeving-ai-assistent](https://github.com/codershiyar/nederlandse-wetgeving-ai-assistent) | 1 | 2026-07-17 | NOT for this office — non-US jurisdiction |
| [Wolfgangrush/ai-brain-uk](https://github.com/Wolfgangrush/ai-brain-uk) | 1 | 2026-08-27 | NOT for this office — non-US jurisdiction |
| [shahin13700/police-oversight-crag](https://github.com/shahin13700/police-oversight-crag) | 1 | 2026-09-19 | NOT for this office — no adoption signal (0–1 star) |
| [cbmak75/ukinnovator](https://github.com/cbmak75/ukinnovator) | 1 | 2026-09-20 | NOT for this office — non-US jurisdiction |
| [zachhew/legal-word-llm-addin](https://github.com/zachhew/legal-word-llm-addin) | 1 | 2026-09-21 | NOT for this office — no adoption signal (0–1 star) |
| [philipplukas/evidara](https://github.com/philipplukas/evidara) | 1 | 2026-09-21 | NOT for this office — no adoption signal (0–1 star) |
| [samusafe/swiss-legal-rag](https://github.com/samusafe/swiss-legal-rag) | 1 | 2026-08-18 | NOT for this office — non-US jurisdiction |
| [hartmut-ux/ai-legal-team-en](https://github.com/hartmut-ux/ai-legal-team-en) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [Sifatkhan91/ContractIQ](https://github.com/Sifatkhan91/ContractIQ) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [cassandragargoyle/skill-source-trust-assessment](https://github.com/cassandragargoyle/skill-source-trust-assessment) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [tiberiugabriel/LexUK](https://github.com/tiberiugabriel/LexUK) | 1 | 2026-10-18 | NOT for this office — non-US jurisdiction |
| [lszoszk/UnitedNations_recommendations](https://github.com/lszoszk/UnitedNations_recommendations) | 1 | 2026-10-28 | NOT for this office — no adoption signal (0–1 star) |
| [tusharv/GBASIC](https://github.com/tusharv/GBASIC) | 1 | 2026-10-31 | NOT for this office — no adoption signal (0–1 star) |
| [bcalford/bench_forecast](https://github.com/bcalford/bench_forecast) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/jamaica-law](https://github.com/lexifina/jamaica-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/philippines-law](https://github.com/lexifina/philippines-law) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [kene-obiekwe/nigeria-tax-copilot](https://github.com/kene-obiekwe/nigeria-tax-copilot) | 1 | 2026-11-17 | NOT for this office — non-US jurisdiction |
| [sawftware-apps/docimprint-sdk](https://github.com/sawftware-apps/docimprint-sdk) | 1 | 2026-07-30 | NOT for this office — no adoption signal (0–1 star) |
| [Ardyyyyyyyy/The-Zero-Trust-Advocacy-Prompt-A-Framework-for-Civic-Engagement](https://github.com/Ardyyyyyyyy/The-Zero-Trust-Advocacy-Prompt-A-Framework-for-Civic-Engagement) | 1 | 2026-10-12 | NOT for this office — no adoption signal (0–1 star) |
| [qoxmfaktmxj/jarvis](https://github.com/qoxmfaktmxj/jarvis) | 1 | 2026-09-16 | NOT for this office — no adoption signal (0–1 star) |
| [pcsadz4/clauselens](https://github.com/pcsadz4/clauselens) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [Aaaaaaaayush/legal-document-vulnerability-analyser](https://github.com/Aaaaaaaayush/legal-document-vulnerability-analyser) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [chima-ukachukwu-sec/adverse-insight](https://github.com/chima-ukachukwu-sec/adverse-insight) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [rdnk2004/NyayaSetu-Multi-Agent](https://github.com/rdnk2004/NyayaSetu-Multi-Agent) | 1 | 2026-09-23 | NOT for this office — non-US jurisdiction |
| [openbankruptcyproject/1328f-org](https://github.com/openbankruptcyproject/1328f-org) | 1 | 2026-09-25 | NOT for this office — no adoption signal (0–1 star) |
| [mhklogs/Agentic-Legal-Assistant-Multi-Tool-AI-Agent-with-Gemini-2.5-Flash](https://github.com/mhklogs/Agentic-Legal-Assistant-Multi-Tool-AI-Agent-with-Gemini-2.5-Flash) | 1 | 2026-09-29 | NOT for this office — no adoption signal (0–1 star) |
| [capazme/LibreLex-IT](https://github.com/capazme/LibreLex-IT) | 1 | 2026-09-30 | NOT for this office — non-US jurisdiction |
| [DataStrategyLab/privilab](https://github.com/DataStrategyLab/privilab) | 1 | 2026-10-26 | NOT for this office — no adoption signal (0–1 star) |
| [Kroniquedubaboo/eu-ai-act-obligation-evidence-dataset](https://github.com/Kroniquedubaboo/eu-ai-act-obligation-evidence-dataset) | 1 | 2026-10-27 | NOT for this office — no adoption signal (0–1 star) |
| [nipun172006/lexguard](https://github.com/nipun172006/lexguard) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/germany-bavaria-law](https://github.com/lexifina/germany-bavaria-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [legalize-dev/legalize-sdks](https://github.com/legalize-dev/legalize-sdks) | 1 | 2026-10-27 | NOT for this office — no adoption signal (0–1 star) |
| [aryapatel23/HackCrux-----NyayaSankalan---CMS](https://github.com/aryapatel23/HackCrux-----NyayaSankalan---CMS) | 1 | 2026-03-21 | NOT for this office — no adoption signal (0–1 star) |
| [EmanueleCell4/lex-ai](https://github.com/EmanueleCell4/lex-ai) | 1 | 2026-07-30 | NOT for this office — no adoption signal (0–1 star) |
| [Var1035/legai-bond-extractor](https://github.com/Var1035/legai-bond-extractor) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [vickywu97/law-citation-bench](https://github.com/vickywu97/law-citation-bench) | 1 | 2026-09-16 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/emotional-intelligence-ai](https://github.com/dougdevitre/emotional-intelligence-ai) | 1 | 2026-09-29 | NOT for this office — archived |
| [dougdevitre/justice-app-generator](https://github.com/dougdevitre/justice-app-generator) | 1 | 2026-09-29 | NOT for this office — archived |
| [spearb0lt/Consumer-Commission-Complaint-Agent](https://github.com/spearb0lt/Consumer-Commission-Complaint-Agent) | 1 | 2026-10-03 | NOT for this office — no adoption signal (0–1 star) |
| [Gopota58/Kodeksbot-RAG](https://github.com/Gopota58/Kodeksbot-RAG) | 1 | 2026-10-09 | NOT for this office — no adoption signal (0–1 star) |
| [matematicsolutions/praxis](https://github.com/matematicsolutions/praxis) | 1 | 2026-10-26 | NOT for this office — no adoption signal (0–1 star) |
| [saidcveltran/normawatch-boe](https://github.com/saidcveltran/normawatch-boe) | 1 | 2026-11-05 | NOT for this office — no adoption signal (0–1 star) |
| [prodelt/yurko](https://github.com/prodelt/yurko) | 1 | 2026-10-31 | NOT for this office — non-US jurisdiction |
| [alesncar/Apuama](https://github.com/alesncar/Apuama) | 1 | 2026-11-08 | NOT for this office — no adoption signal (0–1 star) |
| [Obviously-Not/patent-practitioner-public](https://github.com/Obviously-Not/patent-practitioner-public) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [alierenkonak/BekenAI](https://github.com/alierenkonak/BekenAI) | 1 | 2026-11-06 | NOT for this office — non-US jurisdiction |
| [kozhevnikovai/tender-pomoshnik](https://github.com/kozhevnikovai/tender-pomoshnik) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/norway-law](https://github.com/lexifina/norway-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [lexifina/sri-lanka-law](https://github.com/lexifina/sri-lanka-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [JohnJackHouzi/droit-francais-skill](https://github.com/JohnJackHouzi/droit-francais-skill) | 1 | 2026-10-25 | NOT for this office — non-US jurisdiction |
| [nbdy/pyxjustiz](https://github.com/nbdy/pyxjustiz) | 1 | 2026-01-21 | NOT for this office — no adoption signal (0–1 star) |
| [ljbudgie/iris-gate-person](https://github.com/ljbudgie/iris-gate-person) | 1 | 2026-05-03 | NOT for this office — no adoption signal (0–1 star) |
| [bryant90s/Subscription-Agreement](https://github.com/bryant90s/Subscription-Agreement) | 1 | 2026-03-03 | NOT for this office — no adoption signal (0–1 star) |
| [noamrazbuilds/ai-governance-register](https://github.com/noamrazbuilds/ai-governance-register) | 1 | 2026-05-29 | NOT for this office — no adoption signal (0–1 star) |
| [amnotwallas/caselens](https://github.com/amnotwallas/caselens) | 1 | 2026-06-28 | NOT for this office — no adoption signal (0–1 star) |
| [lapiogga/caseLaw](https://github.com/lapiogga/caseLaw) | 1 | 2026-07-14 | NOT for this office — no adoption signal (0–1 star) |
| [mubasharulislam/legal-rights-nlp-chatbot](https://github.com/mubasharulislam/legal-rights-nlp-chatbot) | 1 | 2026-05-19 | NOT for this office — non-US jurisdiction |
| [Mustadz0/contract-scanner](https://github.com/Mustadz0/contract-scanner) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [devtulio/sgcd](https://github.com/devtulio/sgcd) | 1 | 2026-09-02 | NOT for this office — no adoption signal (0–1 star) |
| [tahirmehmood23423/LexAI-Platform](https://github.com/tahirmehmood23423/LexAI-Platform) | 1 | 2026-09-24 | NOT for this office — non-US jurisdiction |
| [mcdougald/judge.me.at](https://github.com/mcdougald/judge.me.at) | 1 | 2026-10-20 | NOT for this office — no adoption signal (0–1 star) |
| [yubow47-bot/case-citation-pipeline](https://github.com/yubow47-bot/case-citation-pipeline) | 1 | 2026-10-23 | NOT for this office — no adoption signal (0–1 star) |
| [docfide/condicio](https://github.com/docfide/condicio) | 1 | 2026-10-09 | NOT for this office — no adoption signal (0–1 star) |
| [ptquanwork-cmyk/anduin-legal-reviewer](https://github.com/ptquanwork-cmyk/anduin-legal-reviewer) | 1 | 2026-10-18 | NOT for this office — no adoption signal (0–1 star) |
| [ncat218/vietnamese-legal-retrieval](https://github.com/ncat218/vietnamese-legal-retrieval) | 1 | 2026-11-04 | NOT for this office — non-US jurisdiction |
| [anselmoindex/legal-binder-tools](https://github.com/anselmoindex/legal-binder-tools) | 1 | 2026-11-05 | NOT for this office — no adoption signal (0–1 star) |
| [TomasPosada0626/Amparo](https://github.com/TomasPosada0626/Amparo) | 1 | 2026-11-05 | NOT for this office — non-US jurisdiction |
| [erclx/annex](https://github.com/erclx/annex) | 1 | 2026-11-06 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/united-states-pennsylvania-law](https://github.com/lexifina/united-states-pennsylvania-law) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [ziyuanlingo/ziyuanlingo](https://github.com/ziyuanlingo/ziyuanlingo) | 1 | 2026-11-14 | NOT for this office — no adoption signal (0–1 star) |
| [wheelcog778/legal-defense-multi-agent](https://github.com/wheelcog778/legal-defense-multi-agent) | 1 | 2026-11-13 | NOT for this office — non-US jurisdiction |
| [KrizzzP1/Know-The-Law](https://github.com/KrizzzP1/Know-The-Law) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [FernandoTakagi-code/JurisSim-pfc](https://github.com/FernandoTakagi-code/JurisSim-pfc) | 1 | 2026-11-12 | NOT for this office — no adoption signal (0–1 star) |
| [Dariuosh73/dastyarvakil](https://github.com/Dariuosh73/dastyarvakil) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [alfinohatta/saksi-ai](https://github.com/alfinohatta/saksi-ai) | 1 | 2026-11-01 | NOT for this office — non-US jurisdiction |
| [lowlydba/escape-hatch](https://github.com/lowlydba/escape-hatch) | 1 | 2025-10-02 | NOT for this office — no adoption signal (0–1 star) |
| [KohenAvocats/mcp-server-google-vision](https://github.com/KohenAvocats/mcp-server-google-vision) | 1 | 2025-12-29 | NOT for this office — no adoption signal (0–1 star) |
| [usernamevasile/byop-spec](https://github.com/usernamevasile/byop-spec) | 1 | 2026-04-07 | NOT for this office — no adoption signal (0–1 star) |
| [oleole712/iurskill.md](https://github.com/oleole712/iurskill.md) | 1 | 2026-05-21 | NOT for this office — no adoption signal (0–1 star) |
| [ruthwikr17/legal-ally-chatbot](https://github.com/ruthwikr17/legal-ally-chatbot) | 1 | 2026-09-19 | NOT for this office — non-US jurisdiction |
| [can4hou6joeng4/Trawl](https://github.com/can4hou6joeng4/Trawl) | 1 | 2026-10-22 | NOT for this office — no adoption signal (0–1 star) |
| [fineprintcorp/fineprint-skill](https://github.com/fineprintcorp/fineprint-skill) | 1 | 2026-10-29 | NOT for this office — no adoption signal (0–1 star) |
| [vaskoyudha/omnibus-rag](https://github.com/vaskoyudha/omnibus-rag) | 1 | 2026-10-02 | NOT for this office — non-US jurisdiction |
| [DeepanjayNandal/casetally](https://github.com/DeepanjayNandal/casetally) | 1 | 2026-10-07 | NOT for this office — no adoption signal (0–1 star) |
| [marcelrgberger/askapro-cli](https://github.com/marcelrgberger/askapro-cli) | 1 | 2026-10-15 | NOT for this office — no adoption signal (0–1 star) |
| [JConradoN/forte.jus-showcase](https://github.com/JConradoN/forte.jus-showcase) | 1 | 2026-11-08 | NOT for this office — non-US jurisdiction |
| [medamine1920/ragagentbot](https://github.com/medamine1920/ragagentbot) | 1 | 2026-11-14 | NOT for this office — no adoption signal (0–1 star) |
| [DatalabITAM/justicia-transparente](https://github.com/DatalabITAM/justicia-transparente) | 1 | 2026-05-22 | NOT for this office — non-US jurisdiction |
| [blacpg/qld-re-compliance](https://github.com/blacpg/qld-re-compliance) | 1 | 2026-07-15 | NOT for this office — no adoption signal (0–1 star) |
| [Souptik-Roy/lawgic-ai-legal-consultant](https://github.com/Souptik-Roy/lawgic-ai-legal-consultant) | 1 | 2026-04-18 | NOT for this office — no adoption signal (0–1 star) |
| [emmcygn/lexichunk](https://github.com/emmcygn/lexichunk) | 1 | 2026-09-06 | NOT for this office — no adoption signal (0–1 star) |
| [nkostelnik/trademark-date-mate](https://github.com/nkostelnik/trademark-date-mate) | 1 | 2026-09-28 | NOT for this office — no adoption signal (0–1 star) |
| [yubow47-bot/cite-counsel-web](https://github.com/yubow47-bot/cite-counsel-web) | 1 | 2026-10-15 | NOT for this office — no adoption signal (0–1 star) |
| [liujunchao-nju/legal-writing-samples](https://github.com/liujunchao-nju/legal-writing-samples) | 1 | 2026-10-21 | NOT for this office — no adoption signal (0–1 star) |
| [bartluo/customer-service](https://github.com/bartluo/customer-service) | 1 | 2026-10-03 | NOT for this office — no adoption signal (0–1 star) |
| [brianphu2310/AML-CTF_Analyst](https://github.com/brianphu2310/AML-CTF_Analyst) | 1 | 2026-10-06 | NOT for this office — non-US jurisdiction |
| [Revo963/shopwacht](https://github.com/Revo963/shopwacht) | 1 | 2026-10-10 | NOT for this office — non-US jurisdiction |
| [ai-agent-orchestrator/legal-ai-intake-system](https://github.com/ai-agent-orchestrator/legal-ai-intake-system) | 1 | 2026-10-31 | NOT for this office — no adoption signal (0–1 star) |
| [api-evangelist/vlex](https://github.com/api-evangelist/vlex) | 1 | 2026-11-01 | NOT for this office — no adoption signal (0–1 star) |
| [gentmeci/gentmeci](https://github.com/gentmeci/gentmeci) | 1 | 2026-11-01 | NOT for this office — non-US jurisdiction |
| [lexifina/pakistan-sindh-law](https://github.com/lexifina/pakistan-sindh-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [mikhail-safro/contract-review-agent](https://github.com/mikhail-safro/contract-review-agent) | 1 | 2026-10-28 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/montenegro-law](https://github.com/lexifina/montenegro-law) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/malaysia-law](https://github.com/lexifina/malaysia-law) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [lexifina/costa-rica-law](https://github.com/lexifina/costa-rica-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [Nikil-R/Legal_Finance_RAG](https://github.com/Nikil-R/Legal_Finance_RAG) | 1 | 2026-06-14 | NOT for this office — non-US jurisdiction |
| [arthrod/secdoctodict](https://github.com/arthrod/secdoctodict) | 1 | 2026-05-18 | NOT for this office — no adoption signal (0–1 star) |
| [Abishekvsb/Ai-powered-CitizenLex](https://github.com/Abishekvsb/Ai-powered-CitizenLex) | 1 | 2026-08-09 | NOT for this office — no adoption signal (0–1 star) |
| [sophiasummers971-del/Stars-we-stand-for-your-rights](https://github.com/sophiasummers971-del/Stars-we-stand-for-your-rights) | 1 | 2026-08-19 | NOT for this office — no adoption signal (0–1 star) |
| [devtulio/sgca](https://github.com/devtulio/sgca) | 1 | 2026-09-02 | NOT for this office — no adoption signal (0–1 star) |
| [Thundthornthep-ai/Thundthornthep-ai](https://github.com/Thundthornthep-ai/Thundthornthep-ai) | 1 | 2026-04-11 | NOT for this office — no adoption signal (0–1 star) |
| [ramioooz/agreement-intelligence](https://github.com/ramioooz/agreement-intelligence) | 1 | 2026-10-13 | NOT for this office — no adoption signal (0–1 star) |
| [taswar/CohereCommandAPlusDemo](https://github.com/taswar/CohereCommandAPlusDemo) | 1 | 2026-10-30 | NOT for this office — non-US jurisdiction |
| [OsebeMoses/CITIZEN-AID-WAKILI-MKONONI](https://github.com/OsebeMoses/CITIZEN-AID-WAKILI-MKONONI) | 1 | 2026-09-30 | NOT for this office — non-US jurisdiction |
| [bass990/clauseguard](https://github.com/bass990/clauseguard) | 1 | 2026-10-01 | NOT for this office — no adoption signal (0–1 star) |
| [JonoGitty/legal-screen](https://github.com/JonoGitty/legal-screen) | 1 | 2026-10-04 | NOT for this office — no adoption signal (0–1 star) |
| [JO38ALAA/bursa-barosu-knowledge-graph](https://github.com/JO38ALAA/bursa-barosu-knowledge-graph) | 1 | 2026-10-12 | NOT for this office — no adoption signal (0–1 star) |
| [Manthan-cpp/AEGIS-SerpApi-Integrated](https://github.com/Manthan-cpp/AEGIS-SerpApi-Integrated) | 1 | 2026-11-07 | NOT for this office — non-US jurisdiction |
| [VasaraSujal/Full_Stack_Assignemnt](https://github.com/VasaraSujal/Full_Stack_Assignemnt) | 1 | 2026-11-02 | NOT for this office — no adoption signal (0–1 star) |
| [bijigunerachid/SECURITY-FIRST-LEGAL-OFFICE-MANAGEMENT-SYSTEM](https://github.com/bijigunerachid/SECURITY-FIRST-LEGAL-OFFICE-MANAGEMENT-SYSTEM) | 1 | 2026-11-04 | NOT for this office — non-US jurisdiction |
| [MohamedRadhi52/juriscope](https://github.com/MohamedRadhi52/juriscope) | 1 | 2026-11-04 | NOT for this office — no adoption signal (0–1 star) |
| [GuilhermeADS13/API-JURISFLOW-DEFESA-INTELIGENTE](https://github.com/GuilhermeADS13/API-JURISFLOW-DEFESA-INTELIGENTE) | 1 | 2026-11-11 | NOT for this office — no adoption signal (0–1 star) |
| [bommavj/unidocverse](https://github.com/bommavj/unidocverse) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [Tina-6688/multi-llm-legal-eval](https://github.com/Tina-6688/multi-llm-legal-eval) | 1 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [2434addy/-nyayadraft](https://github.com/2434addy/-nyayadraft) | 1 | 2026-06-29 | NOT for this office — non-US jurisdiction |
| [dougdevitre/justice-score-engine](https://github.com/dougdevitre/justice-score-engine) | 1 | 2026-06-26 | NOT for this office — archived |
| [salah-khaled-dev/Munjiz-](https://github.com/salah-khaled-dev/Munjiz-) | 1 | 2026-07-10 | NOT for this office — no adoption signal (0–1 star) |
| [STuxuu-Legal/legalops-ai-architecture](https://github.com/STuxuu-Legal/legalops-ai-architecture) | 1 | 2026-07-18 | NOT for this office — no adoption signal (0–1 star) |
| [AsifMarwat/Awaz-e-Nisa](https://github.com/AsifMarwat/Awaz-e-Nisa) | 1 | 2026-08-17 | NOT for this office — no adoption signal (0–1 star) |
| [aley-fiore3/civil-litigation-toolkit](https://github.com/aley-fiore3/civil-litigation-toolkit) | 1 | 2026-09-19 | NOT for this office — no adoption signal (0–1 star) |
| [vadimchernets/docprep](https://github.com/vadimchernets/docprep) | 1 | 2026-09-21 | NOT for this office — no adoption signal (0–1 star) |
| [kandulanikhilvarma/firstchair](https://github.com/kandulanikhilvarma/firstchair) | 1 | 2026-09-04 | NOT for this office — no adoption signal (0–1 star) |
| [arpitJ-dev/ClauseGuard-Agent](https://github.com/arpitJ-dev/ClauseGuard-Agent) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [Skopaq-AI/contract-lifecycle-crew](https://github.com/Skopaq-AI/contract-lifecycle-crew) | 1 | 2026-08-21 | NOT for this office — no adoption signal (0–1 star) |
| [arsenyajurist-sudo/legal-skills](https://github.com/arsenyajurist-sudo/legal-skills) | 1 | 2026-10-25 | NOT for this office — no adoption signal (0–1 star) |
| [SHAYOUWORLD/houan-mcp](https://github.com/SHAYOUWORLD/houan-mcp) | 1 | 2026-10-29 | NOT for this office — non-US jurisdiction |
| [api-evangelist/termscout](https://github.com/api-evangelist/termscout) | 1 | 2026-11-01 | NOT for this office — no adoption signal (0–1 star) |
| [erenisci/evidex](https://github.com/erenisci/evidex) | 1 | 2026-11-01 | NOT for this office — no adoption signal (0–1 star) |
| [nowarmerey/pdf-rag-agent](https://github.com/nowarmerey/pdf-rag-agent) | 1 | 2026-10-13 | NOT for this office — no adoption signal (0–1 star) |
| [Joelruiz39/ny-notice-engine](https://github.com/Joelruiz39/ny-notice-engine) | 1 | 2026-10-15 | NOT for this office — no adoption signal (0–1 star) |
| [nurzhvn52/Regulatory-Intelligence-Assistant](https://github.com/nurzhvn52/Regulatory-Intelligence-Assistant) | 1 | 2026-09-29 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/evidence-timeline](https://github.com/dougdevitre/evidence-timeline) | 1 | 2026-09-29 | NOT for this office — archived |
| [empios/humanizer-polish](https://github.com/empios/humanizer-polish) | 1 | 2026-11-15 | NOT for this office — non-US jurisdiction |
| [AegeanWorks/Aegean-Licensing](https://github.com/AegeanWorks/Aegean-Licensing) | 1 | 2026-11-05 | NOT for this office — no adoption signal (0–1 star) |
| [vettrivelarul/ipo-patent-kit](https://github.com/vettrivelarul/ipo-patent-kit) | 1 | 2026-11-06 | NOT for this office — non-US jurisdiction |
| [adelmerad/HOKOKI](https://github.com/adelmerad/HOKOKI) | 1 | 2026-11-08 | NOT for this office — non-US jurisdiction |
| [didou92i/juriste-territorial](https://github.com/didou92i/juriste-territorial) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/ecuador-law](https://github.com/lexifina/ecuador-law) | 1 | 2026-11-11 | NOT for this office — non-US jurisdiction |
| [docxology/EntoLaw](https://github.com/docxology/EntoLaw) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [rsulistiady/legal-command-center](https://github.com/rsulistiady/legal-command-center) | 1 | 2026-05-24 | NOT for this office — no adoption signal (0–1 star) |
| [DINAKAR-S/Docxtemplater](https://github.com/DINAKAR-S/Docxtemplater) | 1 | 2026-03-26 | NOT for this office — no adoption signal (0–1 star) |
| [dammnicolas-dotcom/vertragsklausel-analyzer](https://github.com/dammnicolas-dotcom/vertragsklausel-analyzer) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [nathaniel-gordon/clauseiq](https://github.com/nathaniel-gordon/clauseiq) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [egorvert/Sae](https://github.com/egorvert/Sae) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [zchstime/ai-contract-risk-review](https://github.com/zchstime/ai-contract-risk-review) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [malkreide/swiss-courts-mcp](https://github.com/malkreide/swiss-courts-mcp) | 1 | 2026-10-28 | NOT for this office — non-US jurisdiction |
| [pedrogdelucca/legal-crm-data-pipeline](https://github.com/pedrogdelucca/legal-crm-data-pipeline) | 1 | 2026-10-04 | NOT for this office — no adoption signal (0–1 star) |
| [JingHao-Leon/legal-assistant-agent](https://github.com/JingHao-Leon/legal-assistant-agent) | 1 | 2026-10-23 | NOT for this office — non-US jurisdiction |
| [habbine/reconstructable-ai-decisions](https://github.com/habbine/reconstructable-ai-decisions) | 1 | 2026-11-09 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/canada-ontario-law](https://github.com/lexifina/canada-ontario-law) | 1 | 2026-11-10 | NOT for this office — non-US jurisdiction |
| [Grounded-DI/GroundedDI-Desktop-Builds](https://github.com/Grounded-DI/GroundedDI-Desktop-Builds) | 1 | 2026-11-03 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/united-states-hawaii-law](https://github.com/lexifina/united-states-hawaii-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [lexifina/united-states-idaho-law](https://github.com/lexifina/united-states-idaho-law) | 1 | 2026-11-10 | NOT for this office — no adoption signal (0–1 star) |
| [Lawskills/IT-law-compliance](https://github.com/Lawskills/IT-law-compliance) | 1 | 2026-11-12 | NOT for this office — non-US jurisdiction |
| [muhammadazeemhaider/CASE-Conflict-Aware-Synthesis-of-Evidence](https://github.com/muhammadazeemhaider/CASE-Conflict-Aware-Synthesis-of-Evidence) | 1 | 2026-11-16 | NOT for this office — no adoption signal (0–1 star) |
| [pieterjanscheir/belgica](https://github.com/pieterjanscheir/belgica) | 1 | 2026-11-14 | NOT for this office — non-US jurisdiction |
| [henry-ai-labs/contract-risk-scanner](https://github.com/henry-ai-labs/contract-risk-scanner) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [ShaniOnGitHub/ContractClaw](https://github.com/ShaniOnGitHub/ContractClaw) | 1 | 2026-09-10 | NOT for this office — no adoption signal (0–1 star) |
| [dougdevitre/legal-identity-layer](https://github.com/dougdevitre/legal-identity-layer) | 1 | 2026-06-26 | NOT for this office — archived |
| [bogdan-veliscu/graph-rag-blueprint](https://github.com/bogdan-veliscu/graph-rag-blueprint) | 1 | 2026-06-20 | NOT for this office — no adoption signal (0–1 star) |
| [ferris007/legal-rag-assistant](https://github.com/ferris007/legal-rag-assistant) | 1 | 2026-08-22 | NOT for this office — no adoption signal (0–1 star) |
| [tanushi-tandon/rag-legal-documents](https://github.com/tanushi-tandon/rag-legal-documents) | 1 | 2026-08-27 | NOT for this office — no adoption signal (0–1 star) |
| [DrBaher/contract-lint-cli](https://github.com/DrBaher/contract-lint-cli) | 1 | 2026-07-18 | NOT for this office — no adoption signal (0–1 star) |
| [netzen-abm/sidereth](https://github.com/netzen-abm/sidereth) | 1 | 2026-10-28 | NOT for this office — no adoption signal (0–1 star) |
| [245678000000/china-legal-os](https://github.com/245678000000/china-legal-os) | 1 | 2026-10-02 | NOT for this office — non-US jurisdiction |
| [Ahmed-KHI/pakistan-court-case-predictor](https://github.com/Ahmed-KHI/pakistan-court-case-predictor) | 1 | 2026-09-15 | NOT for this office — non-US jurisdiction |
