# Transcript — Batch 1 (M1 to M5)

Executor run of 2026-12-18. Sources read: `SKILL.md`, `references/opportunity-lenses.md`, `evals/runs/2026-12-18/inputs.md`. No web, search, connectors or other tools used.

---

## M1

Routing: load opportunity-development — the person wants to find more value in a tool they already have.

### 1. Recommendation and first action

**Recommendation:** Extend the tool one step downstream: have it draft **responses and objections to the discovery your firm receives**, and use that inside your own office first. It builds on what you already have (the same request structure and discovery knowledge, used in the other direction), its users already work for you, and it targets drafting work that recurs in every litigated matter (Judgment; check this against your own time records). Keep **packaging the tool for other small firms** as the more ambitious path. Start that only once you have internal numbers and have answered the licensing and professional-rule questions it raises (see option 8).

**First action (this week):** Take the next two or three sets of discovery the firm receives. Run them through a quick prototype (your current tool's prompts, pointed at incoming requests instead of outgoing ones). Log the reviewing attorney's time and every correction, and compare them with your normal process. The go/stop rule is in Stage 0 below.

Before you spend real money on selling the tool to other firms (option 8), run `idea-assessment` on that option.

### 2. Core value framing

The tool turns an attorney's knowledge of a case into a first draft of discovery requests faster than drafting from scratch, for the litigators in your Georgia practice. What you have told me you can build on: the working tool, your own ability to build software and AI skills, and a law practice that can serve as the proving ground. I don't know what the tool is built on, which case types it covers, or what material it contains (see section 5).

### 3. Options and screen

**Options (breadth first, lenses in brackets):**

1. **Firm request bank:** curated, firm-approved request language by case type, with no AI at all. This is the *simpler-than-start* option. [Unbundle]
2. **Responses and objections:** draft responses and objections to incoming interrogatories, requests for production and requests for admission. [Downstream]
3. **Deficiency letters:** draft deficiency letters and good-faith conference letters when the other side's responses are incomplete. [Downstream]
4. **Response-gap tracker:** compare the responses you receive against the requests you sent, and flag items left unanswered, evasive or still owed. [Downstream; automate the manual]
5. **Element-based discovery plan:** map each claim and defense element to the facts it needs, then generate requests from that map. [Upstream]
6. **Deposition outlines:** draft outlines from the same element map and the responses received. [Downstream]
7. **Litigation discovery workbench:** combine 2 through 6 into one matter-level workflow. This is *more ambitious*, internally. [Bundle]
8. **Licensed skill or template for other small Georgia firms:** they run it on their own systems and their own data. [Product; adjacent users]
9. **Done-for-you drafting service:** prepare discovery for other firms on their matters. [Service]
10. **Hosted multi-state SaaS:** a hosted discovery product for small firms nationally. This is the *most ambitious* option. [Platform; adjacent users]
11. **Guided version for self-represented litigants.** [Expert vs. novice]
12. **Training or CLE program:** teach Georgia lawyers AI-assisted discovery drafting. [Product, service or platform]
13. **Tune on past client discovery:** train or tune the tool on the firm's past discovery from client matters. [Data by-product]
    - **13a. Variant (replaces 13):** build the example bank from your own non-client material, public court filings and forms, and synthetic cases.
14. **Distribution partner:** offer the tool through an organization that already reaches small firms, such as a bar section, a practice-management vendor's marketplace or a legal-forms publisher. [Distribution partner]
15. **Free open-source release:** use it to build reputation and attract consulting work. [Reverse the assumption]

**Constraint check (done before scoring):**

- **Confidential information.** Option 13 reuses clients' confidential discovery for a purpose beyond their own matters (improving a tool that may later be sold or shared). That needs client consent or another lawful basis, so it is **blocked**. Variant 13a avoids the client material and is screened instead. Options 8, 10, 14 and 15 also require confirming that the current tool's prompts, examples and templates contain no client material.
- **Licenses and ownership.** Options 8, 10, 14 and 15 depend on the terms of every component you would distribute: the AI vendor's terms on commercial use and resale, any open-source libraries, and any third-party skills or templates. For 13a, check the terms on any public filings or forms you reuse.
- **Professional and regulatory rules (flagged for you as the responsible lawyer, not decided here).**
  - Options 8, 10 and 14: whether the Georgia Rules of Professional Conduct, or State Bar of Georgia guidance, limit a law firm offering law-related products to other lawyers, and how it may market them.
  - Option 9: conflicts, supervision and fee division between firms.
  - Option 11: unauthorized-practice and advice questions when the tool serves non-lawyers.
  - Option 12: CLE accreditation is an administrative step.
  - Option 10: hosting other firms' client data also engages their confidentiality duties (Rule 1.6 in the ABA numbering Georgia follows; not checked in this session).

| # | Option | Constraint flags | Value | Effort | Risk | Fit | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Firm request bank (simpler) | None | M | L | L | H | L |
| 2 | Responses and objections | Uses client material in the firm's own matters, under the same AI-vendor terms as the current tool (Assumption) | H | M | M | H | L |
| 3 | Deficiency / conference letters | As 2 | M | L | L | H | L |
| 4 | Response-gap tracker | As 2 | M | M | L | H | L |
| 5 | Element-based discovery plan | As 2 | H | M | L | H | L |
| 6 | Deposition outlines | As 2 | M | M | M | M | L |
| 7 | Discovery workbench (2–6) | As 2 | H | H | M | H | L |
| 8 | Licensed skill for other GA firms | Licensing; professional rule; confirm no client material inside | M–H | M | M | M | L |
| 9 | Done-for-you drafting service | Professional rule (conflicts, supervision, fee division) | M | M | H | M | L |
| 10 | Hosted multi-state SaaS (most ambitious) | Licensing; professional rule; holding other firms' client data | H | H | H | M | L |
| 11 | Self-represented litigant version | Professional rule (unauthorized practice) | M | M | H | L | L |
| 12 | Training / CLE | CLE accreditation (administrative) | L–M | L | L | M | L |
| 13 | Tune on past client discovery | **Blocked:** reuses clients' confidential material without consent | — | — | — | — | — |
| 13a | Non-client example bank (variant of 13) | Check terms on any public filings reused | M | M | L | H | L |
| 14 | Distribution partner | Partner contract terms; licensing; professional rule as 8 | M | M | M | M | L |
| 15 | Open-source release | Licensing (choose a license; check every component); confirm no client material | L–M | L | M | M | L |

Evidence is Low throughout because nothing here has been tested or researched yet. The scores are Judgment.

**Selected:**

- **Option 2: responses and objections.** It has the best combination of value and fit, and its risks are internal and controlled by attorney review.
- **Option 8: licensed skill for other Georgia firms.** It is the route to outside revenue. It is selected on condition that its professional-rule and licensing questions are answered first.

**In reserve:**

- **Option 13a** is a prerequisite for option 8 (and for 12 and 15): a product needs examples that are not client material.
- **Option 5** is the strongest upstream addition.
- **Option 7** is where option 2 grows.
- **Option 1** is the fallback if the AI drafts do not beat good templates.

### 4. Staged plans

#### Option 2 — Responses and objections (internal)

**Stage 0 — test (1–2 weeks)**

- **Riskiest assumption:** that AI-drafted responses and objections need less attorney correction than your current method. Choosing objections takes judgment, so this is less certain than for drafting requests.
- **Experiment:** use 2–3 incoming discovery sets in active matters. The responsible attorney reviews every draft as usual. Log minutes to final, and every correction by type: wrong or missing objection, privilege issue, factual error, form.
- **Go:** time to a final version is meaningfully lower, roughly a third or more (Judgment), and no correction is of a kind a reviewer could plausibly miss.
- **Stop or rethink:** savings are marginal, or any error was substantive (for example, an objection that would have been waived, or a wrong factual assertion).
- **Resources:**
  - About 5–10 hours of your time to adapt the prompts (Estimate; this assumes the existing tool is AI-based and reusable, and the range widens if it is template-based).
  - The reviewing attorney's normal time, plus about 15 minutes per set for logging.
  - AI usage at your current vendor's rates (not checked).
- **Dependencies:**
  - Confirmation that your AI vendor's terms already cover client material. The current tool needs this too.
  - A short list of firm-approved objection language.
- **Decision point:** you review the log at the end of week 2.

**Stage 1 — first useful version (3–6 weeks)**

- **Includes:**
  - Response shells for interrogatories, requests for production and requests for admission.
  - A firm-approved objection library with notes on when to use each objection.
  - Verification and signature blocks.
  - Flags for items that need client input, and privilege flags for attorney decision.
- **Excludes:**
  - Calculating response deadlines. These are high-consequence and need their own controls.
  - Serving or sending anything.
  - Choosing objections without attorney approval.
  - Reviewing produced documents.
- **Control:** the responsible attorney reviews every output before it is served.
- **Resources:**
  - About 20–40 hours of your time (Estimate, by the same basis as Stage 0).
  - A few hours of attorney time to approve the objection library.
- **Decision point:** after use on about 10 matters, review the correction log. Continue if corrections are trending down and attorneys choose to use the tool without being asked.

**Stage 2 and beyond — the discovery workbench (option 7)**

- **Growth:** add deficiency letters (3), then the gap tracker (4), then the element-based plan (5), so the tool covers the whole discovery cycle for a matter.
- **What must be true to move on:**
  - Stage 1 is in routine use and the correction log is stable.
  - Matter information can feed the tool from wherever your firm keeps it (Open question).
- **Resources:** your time for each module. You may need a contractor if you integrate with a practice-management system (Assumption: you use one).
- **Decision point (for each module):** the same measure, time saved and errors caught, before starting the next module.

#### Option 8 — Licensed skill for other small Georgia firms

**First decision point (before any spend beyond conversations):**

- **(a) Professional rules.** As the responsible lawyer, check the Georgia Rules of Professional Conduct and State Bar of Georgia ethics guidance on a law firm selling law-related products to other lawyers, and on how it may market them. Plan to sell to lawyers only. This answer does not decide that question.
- **(b) Licensing.** List every component (AI vendor terms on commercial use, open-source libraries, any third-party skills or templates) and check that each permits the distribution you intend.
- **(c) Confidentiality.** Confirm the tool contains no client material, and replace any examples with 13a material.

**Stage 0 — test demand (2–4 weeks, after option 2's Stage 1 has produced numbers)**

- **Riskiest assumption:** other small-firm litigators will pay for this, rather than just finding it interesting.
- **Experiment:** demonstrate the tool on a synthetic case to 5–10 small-firm litigators you know, and ask for a paid pilot or a firm commitment.
- **Go:** at least 3 commit (Judgment threshold).
- **Stop:** interest without commitment.
- **Resources:**
  - About 10–15 hours of your time (Estimate).
  - A synthetic demonstration case.
  - No cash spend.
- **Decision point:** you decide go or stop at the end of the conversations.

**Stage 1 — first useful version (1–3 months)**

- **Includes:**
  - A packaged skill or template with a setup guide. It runs in the buyer's own AI account and systems, so you never hold their client data.
  - Georgia only.
  - Request drafting, plus responses if option 2 has been proven.
- **Excludes:** hosting, integrations, and support beyond email.
- **Resources:**
  - About 40–80 hours of your time (Estimate).
  - Terms of use and disclaimers, drafted by you or by outside counsel.
  - A review of whether your professional-liability and cyber insurance cover this activity (Open question).
- **Decision point:** after pilot firms have used it for 1–2 months, check whether they keep using it and renew at a price.

**Stage 2 and beyond — toward options 10 and 14 (hosted product, other states, partner distribution)**

- **What must be true to move on:**
  - Paying users stay.
  - The support load is manageable.
  - A clear decision on hosting other firms' client data.
- **Resources you likely lack today:**
  - Development help.
  - A security program fit for holding other firms' client data.
  - Possibly a separate company and outside capital.
- **How to obtain them:**
  - A contract or partner developer.
  - Revenue from Stage 1.
  - A distribution partner (option 14).
  - Investment.
- **Flag:** any non-lawyer investment or ownership should sit in a software entity separate from the law firm. The ownership and fee-sharing questions (Rule 5.4 in ABA numbering) are for you and ethics counsel to answer.
- **Decision point:** before hosting any other firm's client data.

### 5. Combine and simplify

- **Combine:** options 2, 3 and 4 share the same matter data, so build them in sequence into the workbench (option 7) rather than as separate tools.
- **Combine:** option 13a serves options 8, 12 and 15 at once, so one investment feeds three uses.
- **Simplify:** for common case types, a well-kept request bank (option 1) may capture much of the AI tool's value. If option 2's Stage 0 fails, fall back to an objection and response template bank.
- **Buy versus build:** commercial products may already draft discovery responses. I have not checked this. Run `research-evidence-assessment` on competitors and pricing before Stage 2 of option 8.
- **Recommendation:** **build** option 2, because you already have the tool. For option 8, decide whether to build, partner or stop after that research and the Stage 0 conversations.

### 6. Assumptions and open questions

- **Assumption:** the tool is AI-based (it uses a language model), not a template merge. If this is false, option 2 needs more effort and the hour estimates rise.
- **Assumption:** the tool's prompts, examples and templates contain no client material. If this is false, options 8, 10, 14 and 15 need 13a done first.
- **Assumption:** your AI vendor's data terms have already been reviewed for client material. If this is false, that review becomes a Stage 0 dependency for option 2 as well.
- **Assumption:** the firm will receive 2–3 discovery sets within two weeks. If this is false, extend Stage 0 or start with synthetic sets.
- **Estimate:** all hour figures. They assume you are reusing the existing tool. Treat them as wide ranges, not commitments.
- **Judgment:** the go/stop thresholds (about a third of time saved; 3 of 5–10 firms committing). Set your own if you prefer.
- **Open question:** whether Georgia's professional-conduct rules limit a law firm selling drafting tools to other lawyers. You, as responsible lawyer, can resolve this with State Bar of Georgia ethics resources.
- **Open question:** which competitors exist and what they charge. `research-evidence-assessment` can resolve this.
- **Not verified:** nothing in this answer was checked against a source in this session. Rule numbers follow the ABA Model Rules numbering, which Georgia uses, and were not checked here.

Three answers would sharpen this:

1. Is your goal internal efficiency, outside revenue, or both?
2. Does the tool contain any client material, and is it AI-based?
3. Which case types does it cover?

---

## M2

Routing: load opportunity-development — the person has a big vision and needs an achievable first stage.

### 1. Recommendation and first action

**Recommendation:** Don't start by building the platform. Start with a **wedge module**: one practice-management job that small firms find painful, built as an add-on to a practice-management product that already exists, and proven daily in your own office. Sell that module to other small firms. Then add modules until customers who outgrow the incumbent's limits justify building your own system of record. That is the full platform, kept as the destination rather than the first step.

**First action (next two weeks):**

1. For two weeks, log your own office's practice-management pain points with rough minutes per week.
2. Talk to 8–10 small-firm owners you know about their top three pains and what they would pay to remove them.

That tells you which wedge to build. Then run `idea-assessment` on the chosen wedge.

### 2. Core value framing

A practice-management platform gives a small firm one place to run its matters, deadlines, documents, time and billing, trust accounting and client communication, so less work falls through gaps between tools. What you have told me you bring: a small Georgia law practice (domain knowledge and a proving ground) and the ability to build software and AI skills. Constraints I am assuming:

- Limited development capacity: one builder, part-time (Assumption).
- Established practice-management products already serve small firms (general knowledge, not checked in this session).

### 3. Options and screen

**Options (lenses in brackets):**

1. **Configure an existing product:** adopt an existing practice-management product for your own firm and build nothing yet. This is the *simpler-than-start* option. [Reverse the assumption; configure]
2. **Add-on module:** build a module for one or more existing practice-management products through their APIs or marketplaces. [Unbundle; distribution partner]
3. **Internal practice OS:** small custom tools and AI skills around whatever practice-management product your office uses. [Reuse inside the owner's operations]
4. **Georgia document-automation and forms pack.** [Unbundle]
5. **Intake and conflict-check module.** [Upstream]
6. **Deadline and docket calendaring module.** [Time shift]
7. **AI matter assistant:** summaries, chronologies and suggested tasks on top of an existing product's data. [Automate the manual; change in technology]
8. **Vertical practice-management product:** one product for the practice area you know best. [Adjacent users, narrowed]
9. **Implementation and AI-setup service:** set up practice management and AI for small firms adopting it. [Service]
10. **Full practice-management platform:** matters, calendar, documents, time and billing, trust accounting, client portal, AI-native. This is your vision and the *more ambitious* option. [Platform]
11. **Cross-product integration layer:** a skills and integration layer that works across several practice-management products. [Platform]
12. **Cross-firm benchmarking:** benchmarking built from customer firms' data. [Data by-product]
    - **12a. Variant (replaces 12):** opt-in benchmarking of non-client operational metrics only (for example, matter counts, cycle times and billing realization), with explicit consent in the customer contract and no client content.
13. **Distribution partner:** bar-association member-benefit programs or a practice-management vendor's marketplace. [Distribution partner]
14. **Low-cost edition:** for legal aid organizations and new solos. [Adjacent users]

**Constraint check (done before scoring):**

- **Confidential information.** Option 12 as framed reuses customer firms' client-related data without their consent, so it is **blocked**. Variant 12a, which uses non-client metrics with contractual consent, is screened instead.
  - Options 5, 6, 7, 10 and 11 would process other firms' client information. Those firms carry confidentiality duties (Rule 1.6 in the ABA numbering Georgia follows; not checked here) and will expect vendor due diligence.
  - In your own office, using your own clients' data in your own systems is ordinary practice, subject to your AI and hosting vendors' terms (Assumption: already reviewed).
- **Licenses and ownership.** Options 2, 7, 11 and 13 depend on each vendor's API, marketplace and data-use terms. Check them before building. Option 4 depends on the terms of any forms you reuse.
- **Professional and regulatory rules (flagged for you, not decided here).**
  - Option 10 and any trust-accounting feature: trust-account handling must support each customer's compliance with Georgia's trust-accounting rules (Rule 1.15 in ABA numbering; not checked here), and with other states' rules if you expand.
  - Card or payment processing also brings payment-industry security requirements (Source-reported, general knowledge; not checked).
  - Options 9 and 10: whether a law firm may provide law-related services or products, and how it may market them.
  - If the software company takes outside investors, or the law firm owns, funds or shares revenue with it, the ownership and fee-sharing rules (Rule 5.4 in ABA numbering) need review by you or ethics counsel.

| # | Option | Constraint flags | Value | Effort | Risk | Fit | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Configure an existing product (simpler) | Vendor terms | M | L | L | M | L |
| 2 | Add-on module via APIs | Licensing: API / marketplace terms | H | M | M | H | L |
| 3 | Internal practice OS | Vendor data terms for own client data (Assumption: reviewed) | M | M | L | H | L |
| 4 | Georgia forms pack | Terms on reused forms | M | M | L | H | L |
| 5 | Intake and conflicts module | Other firms' confidential data | M | M | M | M | L |
| 6 | Deadline / docketing module | Other firms' data; missed-deadline liability | H | H | H | M | L |
| 7 | AI matter assistant | Licensing (API terms); other firms' client data; AI vendor terms | H | M | M | H | L |
| 8 | Vertical practice-management product | As 10, narrower | M–H | H | M | H | L |
| 9 | Implementation / AI-setup service | Professional rule (law-related services, marketing) | M | L | L | M | L |
| 10 | Full platform (more ambitious; the vision) | Trust accounting rules; payments; other firms' client data; ownership / fee-sharing if capital raised | H | H | H | M | L |
| 11 | Cross-product integration layer | Licensing: several vendors' API terms | M–H | H | M | M | L |
| 12 | Benchmarking from customer data | **Blocked:** uses customers' confidential data without consent | — | — | — | — | — |
| 12a | Opt-in non-client benchmarking (variant of 12) | Consent terms in contract | M | M | M | L | L |
| 13 | Distribution partner | Partner contract terms | M | M | L | M | L |
| 14 | Low-cost edition | None | L–M | M | L | M | L |

All scores are Judgment. Evidence is Low because nothing has been tested or researched yet.

**Selected:**

- **Option 2: add-on module**, proven inside **option 3, your own office**, as one combined path. This is the cheapest route that still points toward the vision. Option 7, the AI matter assistant, is the leading candidate wedge because it best fits your skills, but Stage 0 decides. Option 2 carries a licensing question (API and marketplace terms), which is named as its first decision point.
- **Option 10: full platform**, kept as the later stages of the same path rather than as a separate starting point.

**In reserve:**

- **Option 9** could earn revenue and customer insight while you build.
- **Option 4** is a ready second module.
- **Option 8** is the alternative if Stage 0 shows one practice area is badly served.

### 4. Staged plan: wedge module to full platform

**First decision point (before building):** check the API, marketplace and data-use terms of the practice-management product your office uses and of one or two others. If the terms don't allow the add-on, choose a different host product or wedge.

**Stage 0 — choose the wedge (2–4 weeks)**

- **Riskiest assumption:** that one specific job is painful enough, and common enough across small firms, that they will pay for a better tool for it.
- **Experiment:**
  - Log your office's practice-management pain for two weeks.
  - Interview 8–10 small-firm owners about their top three pains and current workarounds.
  - Rank candidate wedges by how often they are named, minutes lost, and whether they can be built on the available APIs.
- **Go:** one pain is in the top three for at least half the firms and can be built on an existing API (Judgment threshold).
- **Stop or redirect:** pains are scattered, or are gaps the incumbent vendors are likely to close soon.
- **Resources:**
  - About 15–20 hours of your time (Estimate).
  - No cash spend.
- **Decision point:** you choose the wedge, then run `idea-assessment` on it.

**Stage 1 — wedge in daily use in your own office (2–4 months)**

- **Includes:** one job done end to end on the practice-management product you use, by your staff, every day.
- **Excludes:** billing, trust accounting, client portal, multi-firm accounts, and any other firm's data.
- **Resources:**
  - About 60–120 hours of your time (Estimate; basis: one module on an existing API; wide range).
  - Possibly a contractor for the integration.
  - The vendor and AI costs at current rates (not checked).
- **Decision point:** after a month of routine use, measure time saved and errors. Continue if staff use it without being asked.

**Stage 2 — sell the wedge to 5–20 small firms (3–6 months)**

- **What must be true first:**
  - Stage 1 shows measurable savings.
  - The professional-rule question on a law firm offering law-related products is answered. If needed, sell from a separate software entity.
- **Resources:**
  - Terms of service and a privacy and security statement.
  - Basic security practices for any client data you handle.
  - Support time.
  - Possibly a part-time developer.
  - Insurance review: cyber and professional liability (Open question).
- **Decision point:** after 3 months, check paying customers, retention, and requests for the next module.

**Stage 3 — more modules and the integration layer (6–18 months)**

- **Growth:** add the second and third modules (for example, option 4, then 5) and consider the cross-product layer (option 11).
- **What must be true:**
  - Revenue covers a meaningful share of development.
  - Customers ask for adjacent functions.
- **Resources:**
  - At least one more developer.
  - Customer support beyond your own time.
- **Decision point:** before Stage 4, decide whether to raise capital or keep growing from revenue.

**Stage 4 — your own system of record: the full platform (option 10)**

- **What must be true:**
  - Enough customers are held back by the incumbents' limits that owning the core is worth the cost.
  - You have the capital and team to run it reliably.
- **Resources you likely lack today. I'm naming them rather than shrinking the goal:**
  - An engineering team, several developers rather than one builder (Judgment).
  - A security and compliance program. Buyers often expect an independent security audit (Judgment about market expectations; not verified).
  - Trust-accounting expertise and the rules of each state you serve.
  - A payment-processing partner.
  - Data-migration tooling from competing products.
  - A support operation.
- **How to obtain them:**
  - A cofounder or CTO.
  - Revenue from Stages 1–3.
  - Angel or seed funding into a separate software entity (with the ownership question above flagged).
  - Buying or white-labelling billing and payments components instead of building them.
  - Partnering with a bar program or vendor for distribution (option 13).
- **Decision point:** a go/no-go on raising capital and building the core, made with real customer numbers in hand.

### 5. Combine and simplify

- **Combine:** option 9, the implementation service, can fund Stages 1–2 and shows you which pains firms will pay to fix. It pairs well with option 2.
- **Combine:** option 4, the forms pack, is a natural second module and can be sold on its own.
- **Simplify:** for your own firm's needs, options 1 and 3 (configure an existing product and build small tools around it) probably get most of the value now. The platform is a separate business decision, not a requirement for running your office well.
- **Recommendation:**
  - **Configure** an existing product for your office.
  - **Build and integrate** a wedge add-on on top of it.
  - Decide to **build** the platform only at Stage 4.

### 6. Assumptions and open questions

- **Assumption:** you have limited development time (one builder, part-time). If you have a team or funding already, Stages 2–3 compress.
- **Assumption:** your office already uses, or is willing to adopt, an existing practice-management product. If not, Stage 1 also needs that adoption.
- **Assumption:** your AI and hosting vendors' data terms have been reviewed for your own client data. If not, that review is a Stage 1 dependency.
- **Source-reported (general knowledge, not checked):** established practice-management products already serve small firms and some offer APIs or marketplaces. Confirm this with `research-evidence-assessment` before Stage 0 ends.
- **Estimate:** all hour and month figures. They assume one builder and an existing API. Treat them as wide ranges.
- **Judgment:** the go thresholds and the expectations about security audits.
- **Open question:** Georgia professional-conduct limits on a law firm offering practice-management software to other lawyers, and on outside investment in a related software company. You, as responsible lawyer, can resolve this with State Bar of Georgia ethics resources or ethics counsel.
- **Open question:** which wedge to build. Stage 0 resolves it.
- **Not verified:** nothing in this answer was checked against a source in this session. Rule numbers follow the ABA Model Rules numbering, which Georgia uses, and were not checked here.

---

## M3

Routing: load opportunity-development — the person asks how to monetize something they are building.

### 1. Recommendation and first action

**Recommendation:** Start with a **paid implementation service**: install and tailor the skills for a few other small firms. Use what they pay for to decide which skills to turn into a **Georgia practice-pack subscription** later. A service needs almost no extra building, earns money now, and shows which skills buyers actually value before you invest in packaging. Keep the internal value, faster work in your own office, as the baseline either way. Before anything leaves your office, though, two checks come first:

- a **license audit** of the library, because skills adapted from third parties may not be resellable;
- a **professional-rule check** on a law firm selling law-related services and products.

**First action (next two weeks):**

1. Make a one-page inventory of the library: each skill, its origin (original or adapted from what), its license, and whether any file mentions client matters.
2. In parallel, offer a small paid setup pilot to 3–5 small-firm lawyers you know.

Run `idea-assessment` on the subscription option before building it.

### 2. Core value framing

The skills library packages legal-practice know-how into reusable AI instructions, so the work it covers is faster and more consistent, first for your own Georgia office. What you have told me: a library you are building, your ability to build software and AI skills, and a law practice that tests the skills. I don't know its size, its contents, how many skills are original versus adapted, or how well they perform (see section 5).

### 3. Options and screen

**Options (lenses in brackets):**

1. **Keep it internal:** sell nothing, and take the value as time saved and capacity gained in your own office. This is the *simpler-than-start* option. [Reverse the assumption; reuse inside operations]
2. **Individual skills for sale:** sell individual skills as paid downloads. [Product]
3. **Subscription library for small firms:** regular updates, Georgia-specific. [Time shift: recurring]
4. **Paid implementation and customization:** install and tailor the skills for other firms. [Service]
5. **Training workshops or CLE:** teach lawyers to use and build AI skills for practice. [Product, service or platform]
6. **Open core:** free core library, with paid support and custom skill work. [Reverse the assumption]
7. **Georgia practice packs:** procedure, forms and checklists by practice area. [Unbundle; adjacent users]
8. **Distribution partners:** bar sections, practice-management vendors' app marketplaces, legal-forms publishers. [Distribution partner]
9. **General-purpose skills for other professions:** adapt the non-legal skills (for example, document review or intake) for accountants or small businesses. [Adjacent users]
10. **Skill vetting and evaluation service:** test third-party legal AI skills for firms before they adopt them. [Platform; humanize the automated]
11. **Improve skills using client matter outputs:** build or improve skills from outputs and usage data on client matters. [Data by-product]
    - **11a. Variant (replaces 11):** build evaluation and example sets from synthetic cases and public material, and sell them as test suites.
12. **Flat-fee productized legal services:** use the skills to offer fixed-price legal services in your own practice. [Bundle]
13. **Curated legal-skills marketplace:** other lawyer-authors publish there and share revenue. This is the *more ambitious* option. [Platform]
14. **White-label licence to a legal-tech vendor.** [Distribution partner]

**Constraint check (done before scoring):**

- **Confidential information.** Option 11 reuses clients' confidential matter material for a commercial purpose without their consent, so it is **blocked**. Variant 11a is screened instead. For every outward option, confirm that no skill file contains client names, matter facts or real documents.
- **Licenses and ownership. This is the biggest gate here.**
  - Skills adapted from third-party sources carry their licenses. Non-commercial terms would bar sale. Copyleft terms impose obligations on what you distribute. Attribution must be preserved.
  - The AI platforms the skills run on may have their own terms.
  - Options 2, 3, 6, 7, 8, 13 and 14 all depend on this audit.
  - Option 13 also needs contributor terms for other authors' content.
- **Professional and regulatory rules (flagged for you, not decided here).**
  - Options 2, 3, 4, 5, 7, 8, 13 and 14: whether the Georgia Rules of Professional Conduct address a law firm providing law-related products or services. The ABA Model Rules do, in Rule 5.7; whether Georgia adopted an equivalent I have not checked. The rules on marketing those offerings also apply.
  - Any sale to non-lawyers (options 2, 3 and 9 if marketed broadly) raises unauthorized-practice questions for skills that produce legal documents.
  - Option 13's revenue sharing with lawyer-authors should be checked against the fee-sharing rules (Rule 5.4 in ABA numbering).
  - Option 12 is ordinary practice, but fixed fees must still be reasonable (Rule 1.5 in ABA numbering).

| # | Option | Constraint flags | Value | Effort | Risk | Fit | Evidence |
|---|---|---|---|---|---|---|---|
| 1 | Keep internal (simpler) | None | M | L | L | H | L |
| 2 | Paid individual skills | Licensing audit; professional rule; unauthorized practice if sold to non-lawyers | L–M | M | M | M | L |
| 3 | Subscription library | Licensing audit; professional rule | M–H | M | M | H | L |
| 4 | Paid implementation / customization | Professional rule (law-related services); licensing for any third-party skills installed | M | L | L | H | L |
| 5 | Training / CLE | Professional rule (marketing); CLE accreditation | L–M | L | L | M | L |
| 6 | Open core + paid support | Licensing (choose a license; check every component) | L–M | M | M | M | L |
| 7 | Georgia practice packs | Licensing; professional rule | M | M | L | H | L |
| 8 | Distribution partners | Partner terms; licensing; professional rule | M | M | M | M | L |
| 9 | Skills for other professions | Licensing; unauthorized practice if legal content leaks in | L–M | M | M | L | L |
| 10 | Skill vetting / evaluation service | Licensing of skills reviewed | M | M | M | M | L |
| 11 | Improve skills from client matter outputs | **Blocked:** reuses clients' confidential material without consent | — | — | — | — | — |
| 11a | Synthetic / public evaluation sets (variant of 11) | Terms on any public material reused | L–M | M | L | M | L |
| 12 | Flat-fee productized services | Professional rule: fee reasonableness, marketing | M–H | M | L | H | L |
| 13 | Curated marketplace with lawyer-authors (more ambitious) | Licensing; contributor terms; fee-sharing question | H | H | H | M | L |
| 14 | White-label licence to a vendor | Licensing; contract terms; professional rule | M | M | M | M | L |

All scores are Judgment. Evidence is Low because nothing has been tested or priced.

**Selected:**

- **Option 4: paid implementation and customization.** It has the lowest effort and earns revenue now. Its first decision point is the professional-rule question on law-related services, together with the licensing audit for any third-party skills it installs.
- **Option 3 combined with option 7: a Georgia practice-pack subscription.** This is the product that option 4 leads into. Its first decision point is the license audit plus the professional-rule check.

**In reserve:**

- **Option 12** may be the largest money-maker of all, because it monetizes the skills through your own legal work with no new professional-rule questions beyond the usual ones.
- **Option 5** builds reputation and leads.
- **Option 13** is the long-run ambition.

### 4. Staged plans

#### Option 4 — Paid implementation and customization

**First decision point:**

- (a) The license inventory shows which skills you may install for others, and which need attribution or must be replaced.
- (b) You, as responsible lawyer, check Georgia's rules and State Bar of Georgia guidance on a law firm providing law-related services and how it may market them.
- (c) No skill file contains client material.

**Stage 0 — test willingness to pay (2–4 weeks)**

- **Riskiest assumption:** other small firms will pay you to set up AI skills, rather than wait for their software vendors to do it.
- **Experiment:** offer a fixed-price setup pilot (a defined set of skills, installed and tailored, with one training session) to 3–5 lawyers you know.
- **Go:** at least 2 pay (Judgment threshold).
- **Stop:** interest only, or buyers want ongoing support you cannot staff.
- **Resources:**
  - About 10 hours of your time to write the offer and the inventory (Estimate).
  - No cash spend.
- **Decision point:** you decide go or stop at week 4.

**Stage 1 — first useful version: a repeatable service (1–3 months)**

- **Includes:**
  - A standard engagement letter or services agreement.
  - A setup checklist.
  - The 5–10 most requested skills.
  - A short training session.
- **Excludes:** hosting, access to any firm's client data, and ongoing support beyond a fixed window.
- **Resources:**
  - About 8–15 hours of your time per client engagement (Estimate; basis: install and tailor plus training; refine after the pilots).
  - A services agreement, drafted by you or outside counsel.
- **Decision point:** after 3–5 engagements, review which skills buyers valued and the hours per engagement.

**Stage 2 and beyond: feed the product**

- **Growth:**
  - The skills buyers valued become the subscription pack (options 3 and 7).
  - Implementation becomes the onboarding step for subscribers.
  - Consider a distribution partner (option 8).
- **What must be true:** demand repeats, and you can deliver without displacing legal work.
- **Resources:** a contractor or staff member to deliver setups if demand grows.
- **Decision point:** whether to hire help for delivery or cap the service.

#### Options 3 and 7 — Georgia practice-pack subscription

**First decision point:** the same license audit, professional-rule check and client-material check as option 4. These must be complete before anything is distributed.

**Stage 0 — test (2–4 weeks, after option 4's pilots)**

- **Riskiest assumption:** firms will pay on a recurring basis for updates, not just once for the initial pack.
- **Experiment:** offer the option 4 pilot firms a pre-sold subscription to a named pack (for example, one practice area) with monthly updates.
- **Go:** at least half of the pilot firms pre-commit (Judgment threshold).
- **Stop:** firms want a one-time purchase only. If so, sell packs (option 2) instead.
- **Resources:**
  - A few hours of your time.
  - No cash spend.
- **Decision point:** you decide go, switch to one-time sales, or stop.

**Stage 1 — first useful version (2–3 months)**

- **Includes:**
  - One practice-area pack.
  - Installation instructions.
  - An update log.
  - Evaluation results built from synthetic cases (option 11a), so buyers can see how each skill performs.
- **Excludes:** hosting, other states, and custom work, which is sold separately as option 4.
- **Resources:**
  - About 40–80 hours of your time to package, document and evaluate (Estimate).
  - Terms of use and disclaimers.
  - A simple payment and delivery method.
- **Decision point:** after two update cycles, check renewal rate and the time each update takes you.

**Stage 2 and beyond: toward option 13, the marketplace**

- **Growth:**
  - More practice areas.
  - Other states, each with its own procedure, which multiplies maintenance.
  - Eventually, other lawyer-authors on a curated marketplace.
- **What must be true:**
  - Renewal holds.
  - Updates take manageable time.
  - The fee-sharing and contributor questions are answered.
- **Resources you likely lack today:**
  - Editorial and evaluation capacity.
  - Platform development.
  - Contributor agreements.
- **How to obtain them:** contract authors, a technical partner, or a legal-tech vendor partner (option 14).
- **Decision point:** before accepting the first outside author.

### 5. Combine and simplify

- **Combine:** option 4 leads into options 3 and 7. The service is the market test and later the onboarding step for the product.
- **Combine:** option 11a, the synthetic evaluation sets, also makes the subscription more credible, because buyers can see tested performance.
- **Simplify:** option 12 (flat-fee services inside your own practice) and option 1 (internal use) may earn more per hour than selling skills, and they raise no new licensing or product-sale questions. Compare your hourly return on each before scaling outward sales.
- **Recommendation:**
  - **Change a process**: offer the service now, using what you have.
  - **Build** the subscription only once pilots show recurring demand.
  - Before building, run `research-evidence-assessment` on existing legal-skill marketplaces and vendor offerings. I have not checked what exists.

### 6. Assumptions and open questions

- **Assumption:** at least some skills are original work you are free to license. If most are adapted from third-party skills under restrictive terms, options 2, 3, 6, 7, 13 and 14 shrink to the original ones.
- **Assumption:** no skill file contains client material. If any does, it must be cleaned before any outward option.
- **Assumption:** you can give some hours to outside work without harming the practice. If not, options 1 and 12 are the realistic routes.
- **Estimate:** all hour and month figures. Their basis is stated in each stage. Treat them as wide ranges.
- **Judgment:** the go thresholds, and the view that services should come before products.
- **Open question:** whether Georgia has a rule on law-related services equivalent to ABA Model Rule 5.7, and what it requires. You can resolve this with the rules themselves and State Bar of Georgia ethics guidance.
- **Open question:** prices and competitors for legal AI skills. `research-evidence-assessment` can resolve this.
- **Not verified:** nothing in this answer was checked against a source in this session. Rule numbers follow ABA Model Rules numbering and were not checked here.

---

## M4

Routing: do not load opportunity-development; use idea-assessment — the person asks whether a single idea is worth pursuing.

It depends on who it is for and what it replaces.

- **For your own office:** it is likely worthwhile if your litigators draft discovery often and templates are slow. To test it, time three real sets drafted with a prototype against your usual method, and count the corrections.
- **For selling to other firms:** it is unproven. Legal-tech vendors may already offer this (not checked here), and Georgia professional-conduct and licensing questions come first.
- **Realistic alternatives:** a curated template bank, an existing product, or doing nothing.
- **Uncertainties that matter most:** draft accuracy, how much attorney review time it saves, and whether anyone would pay.

Who is it for: your office, or other firms?

---

## M5

Routing: do not load opportunity-development; use research-evidence-assessment — this is fact-finding about current prices.

I can't give reliable current prices from this session. I have no web access here, and practice-management pricing changes often, so figures from memory would be unverified.

To do this properly, I would check each vendor's official pricing page and record the date. If you mean Clio, MyCase and PracticePanther (named from general knowledge), I would compare:

- per-user monthly price, billed annually and billed monthly;
- which tier includes trust accounting, online payments and document automation.

I would label any promotional or "contact sales" pricing as source-reported.

Which three products do you mean? And can we run this where I have web access?
