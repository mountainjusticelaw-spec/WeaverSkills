# Transcript, Batch 1 (M1 to M5), run 2

Executor answers for opportunity-development 0.3.0, run of 2026-12-18. Answers use only `SKILL.md`, `references/opportunity-lenses.md` and the message. No web, search, connectors or other tools were used, so nothing below was checked against an outside source.

---

## M1

Routing: load opportunity-development; the person has a built asset and asks what else it could become.

### 1. Recommendation and first action

**Recommendation:** extend the tool one step downstream into a **responses-and-objections drafter** for the discovery your office *receives*, and use it in your own matters before offering anything outside the office. Select a **deficiency-review and conferral-letter drafter** as the second option; the two share the same input (the other side's discovery and responses) and combine into one "received discovery" module.

**Why:** both reuse what the existing tool already does (reading matter facts and request types, drafting in Georgia civil discovery form), both serve work every litigator in your office already does by hand, and both can be tried cheaply and reversibly on your own files. (**Judgment**: based on how the request tool is described; I have not seen the tool.)

**First action (Stage 0, this week or next):** take three to five sets of discovery your office received in recent matters. Note how long the responses and objections took to draft. Adapt the existing tool's prompt to draft responses for one of those sets, run it inside the office's own systems with the same data handling the current tool uses, and compare the draft with what was actually served.

- **Go** if the draft cuts drafting time by roughly a third or more and the reviewing lawyer finds no substantive error that could have gone out. (**Judgment**: a third is a threshold worth the build effort for a small office; set your own if your time is valued differently.)
- **Stop or rethink** if the lawyer rewrites most of it, or if the objections are generic boilerplate.

Before Stage 1, run `idea-assessment` on the responses-and-objections drafter; it has not been assessed.

### 2. Core value framing

The tool turns matter facts and claims into a first draft of interrogatories, requests for production and requests for admission, so a lawyer reviews instead of drafting from a blank page. The reusable value is a working drafting pipeline that knows the structure of Georgia civil discovery, tested on real work in a practice that is both the builder and the user.

**Assets (what you told me):** the internal discovery-request tool; your practice as a proving ground; your ability to build software and AI skills.

**Not known, treated as Assumptions:** which case types the tool covers, which AI model or service it uses, how matter facts are fed to it, where that data goes, and how well it performs today. Each option below that leans on these is marked.

**Constraints (Assumption unless you say otherwise):** limited build time in a small office; anything used in a matter is reviewed by a lawyer before it is served; client material stays in the office's own systems.

### 3. Options and screen

Options generated with the lenses (downstream, upstream, unbundle, bundle, expert vs novice, product/service/platform, data by-product, distribution, time shift, reverse the assumption, reuse inside operations):

| # | Option | Lens |
|---|---|---|
| 1 | Responses-and-objections drafter for discovery received | Downstream |
| 2 | Deficiency review of responses received, plus good-faith conferral letter draft | Downstream |
| 3 | Discovery plan from the pleadings: map each claim and defense element to the requests needed | Upstream |
| 4 | Curated request bank by case type, no AI step (vetted templates only) | Unbundle; **simpler than the start** |
| 5 | Add nothing: measure the current tool's time savings and harden it | Reverse the assumption; take no action |
| 6 | Non-party subpoena (documents) drafter | Adjacent workflow |
| 7 | Deposition outline drafter built from the requests and responses | Downstream |
| 8 | Training mode for paralegals and new lawyers that explains why each request is asked | Expert vs novice |
| 9 | Package the tool as a skill or template licensed to other small Georgia firms | Product |
| 10 | Full discovery-cycle product for small firms (requests, responses, deficiencies, tracking) | Bundle, platform; **more ambitious** |
| 11 | Tune on the office's past discovery sets and outcomes to predict which requests draw objections | Data by-product |
| 11b | Variant of 11: same objection-pattern feature built from your own non-client form language, public court orders on discovery disputes, and synthetic examples | Data by-product |
| 12 | Guided discovery tool for self-represented litigants | Adjacent users |
| 13 | CLE or bar-section workshop on AI-assisted discovery drafting | Training; distribution |
| 14 | Discovery deadline and response tracker | Time shift |

Screen (constraints first, then rough scores):

| # | Value | Effort | Risk | Fit | Evidence | Constraint flags |
|---|---|---|---|---|---|---|
| 1 | High | Medium | Medium (wrong or missing objections can be costly) | High | Low | Client and opposing-party material: process only in office systems; lawyer review before service |
| 2 | Medium-high | Medium | Medium | High | Low | Same as 1 |
| 3 | Medium | Medium | Medium | High | Low | Same as 1 |
| 4 | Medium | Low | Low | High | Medium | Templates taken from past matters must be stripped of matter facts; use only your own form language |
| 5 | Low-medium | Low | Low | High | Medium | None |
| 6 | Medium | Low | Medium | High | Low | Lawyer review before service |
| 7 | Medium | Medium | Medium | Medium | Low | Same as 1 |
| 8 | Low-medium | Low | Low | Medium | Low | Examples must not carry client material |
| 9 | Medium-high | Medium-high | Medium-high | Medium | Low | **Professional rules:** a practising lawyer selling to other lawyers (advertising, any fee or ownership arrangement with non-lawyers); **licences:** model provider terms and any third-party code or templates; no client material in the package |
| 10 | High | High | High | Medium | Low | As 9, plus security and confidentiality duties for other firms' client data |
| 11 | Medium-high | Medium | High | High | Low | **BLOCKED:** reuses clients' confidential matter material (even anonymized) without each client's consent or another lawful basis |
| 11b | Medium | Medium | Medium | Medium | Low | Check terms of any source of court orders; synthetic data needs no consent |
| 12 | Medium | High | High | Low | Low | **Professional rule:** may raise unauthorized practice of law questions under Georgia law; question for you as the responsible lawyer, not decided here |
| 13 | Low-medium | Low | Low | Medium | Low | CLE accreditation and lawyer-advertising rules; no client material in examples |
| 14 | Medium | Medium | High (a wrong deadline relied on in a matter) | Medium | Low | Deadlines relied on in a matter need independent checking; treat as high-risk work |

**Selected:** 1 (responses and objections) and 2 (deficiency review and conferral letter), combined into one module. Highest fit and value for the effort, same pipeline, reversible, tested in your own office first.

**Not selected:** 11 is blocked; 11b replaces it if you want the objection-prediction idea later. 12 carries an unresolved professional-rule question and low fit.

**In reserve:**
- 9 and 10 are the growth path in Stage 2 and 3 below, gated by the professional-rules and licensing questions.
- 4 is the fallback if Stage 0 fails: a vetted response and objection bank still saves time without an AI step.
- 3 is the next internal extension after the received-discovery module.

### 4. Staged plans

#### Option 1: responses-and-objections drafter

**Stage 0, test (1 to 2 weeks):**
- **Test:** the prototype described in the first action, on three to five past sets.
- **Riskiest assumption tested:** that the model can draft specific, non-boilerplate objections and accurate responses from the incoming requests plus a short facts summary.
- **Resources:** your build time to adapt the prompt (**Estimate**: a few hours to a few days, because the request tool's input handling already exists; longer if incoming sets arrive as scanned PDFs); one reviewing lawyer; your existing model access. No new spend.
- **Dependencies:** past sets available as text; the same data handling the current tool uses.
- **Decision point:** the go/stop criteria above.

**Stage 1, first useful version:**
- **Includes:**
  - drafts responses and objections to interrogatories, requests for production and requests for admission from the incoming set and a lawyer-entered facts summary;
  - flags each request that needs client input or documents;
  - outputs an editable Word draft.
- **Excludes:**
  - serving anything;
  - computing response deadlines;
  - privilege logs;
  - deciding what to produce.
- **Resources:**
  - **Estimate:** 2 to 4 weeks of part-time build, because parsing and drafting patterns carry over from the request tool;
  - a test set of 5 to 10 past sets with what was actually served;
  - lawyer review of every output.
- **Dependencies:** a reliable way to turn incoming discovery into text; your model provider's data-handling terms allow client material (**Open question**; check the provider's current terms).
- **Decision point:** after about five live sets, keep it if review time is consistently below drafting time and no reviewer catches a substantive error that would have gone out. Otherwise fall back to option 4.

**Stage 2, received-discovery module, then a decision on outside use:**
- **Work:**
  - add option 2;
  - build a small evaluation set of synthetic or scrubbed examples so changes can be checked;
  - write usage notes.
- **Resources for internal use:**
  - **Estimate:** another 1 to 2 months part-time;
  - possibly a contract developer for document parsing.
- **Resources to offer it outside the office:**
  - a business structure checked against the Georgia Rules of Professional Conduct, with a written answer on any non-lawyer ownership or fee arrangement and on advertising;
  - a licence review of model terms and every third-party component;
  - a security and confidentiality commitment for other firms' data;
  - support time;
  - terms of service and insurance appropriate to selling software (**Judgment**).
- **Decision point:** the professional-rules and licensing questions answered in writing, and at least two or three other firms willing to pilot. (**Assumption:** such firms exist and are reachable; you have not mentioned any peers or contacts.)

**Stage 3, discovery-cycle product for small firms (option 10):**
- **Resources:**
  - a small team (engineering, support, security) rather than one builder (**Judgment**: one person cannot also run a practice while supporting other firms' live matters);
  - funding from pilot revenue, investors, or a partner such as a practice-management vendor that integrates it;
  - buying or licensing parts instead of building them is a real alternative.
- **Decision point:** paying pilot firms renew and use it on live matters weekly, and the revenue or a partner covers the team.

#### Option 2: deficiency review and conferral letter

**Stage 0, test (about 1 week):**
- **Test:** take two or three sets of responses you received and judged deficient. Have a prototype compare them with the original requests, list deficiencies, and draft the good-faith conferral letter. Compare with what you actually sent.
- **Resources:** a few hours; you as reviewer.
- **Decision point:** go if it finds the deficiencies you found and the letter needs only light editing; stop if it misses substantive gaps.

**Stage 1, first useful version:**
- **Includes:** a request-by-request deficiency checklist and a draft conferral letter.
- **Excludes:** drafting the motion to compel and deciding whether to file one.
- **Resources:** **Estimate:** 1 to 3 weeks part-time, because it reuses option 1's parsing; lawyer review of every letter.
- **Dependencies:** option 1's text-ingestion step.
- **Decision point:** used on the next three deficient sets with less drafting time and no missed deficiency.

**Stage 2, extend and merge:**
- **Work:** add a motion-to-compel outline and merge with option 1 into one module.
- **Resources:** a few more weeks; checking the current text of Georgia's conferral requirement before motions on discovery. (**Assumption**: Georgia's Uniform Superior Court Rules require a good-faith conference before such motions; I have not checked the current rule text.)
- **Decision point:** the outline matches the rule and your own motion practice on two real disputes.

### 5. Combine and simplify

- **Combine:** options 1 and 2 share their input and become one module; option 3 later feeds both from the other end of the cycle.
- **Simpler route:** for routine case types, option 4 (a vetted response and objection bank) may give much of the value with no AI risk. Stage 0 tells you whether the AI step earns its place.
- **Buy instead of build:** existing litigation software may already draft discovery responses. (**Open question**: run `research-evidence-assessment` before Stage 2 to compare current products; I have not checked any.)
- **Recommendation:** build, small and internal, because the pipeline already exists. Revisit buy-or-partner before any outside offering.

### 6. Assumptions and open questions

- **Assumption:** the existing tool works well enough on requests to be worth extending. If it does not, fix it first (option 5).
- **Assumption:** your office receives enough discovery for a responses tool to matter. If you mostly serve rather than receive, option 3 rises in priority.
- **Assumption:** the tool runs on a model service whose terms allow client material. If not, options 1, 2, 3 and 7 need a different model setup before Stage 1.
- **Judgment:** the go threshold of about a third less drafting time; reasoning given in the first action.
- **Estimate:** all build times above. They are based on reusing the existing pipeline; the range widens if document parsing or OCR is needed.
- **Open questions:**
  - Which case types and courts does the tool cover? You can answer.
  - How many discovery sets does the office receive a month? You can answer.
  - Do the Georgia Rules of Professional Conduct limit how you, as a practising lawyer, sell software to other firms? For you or ethics counsel to resolve before Stage 2 of option 1.
  - Which licences apply to the tool's components? Resolve with an inventory of what it uses.

---

## M2

Routing: load opportunity-development; the person has a large vision and asks for an achievable first stage.

### 1. Recommendation and first action

**Recommendation:** do not start by building the platform. Start with the smallest piece of it you can prove in your own office, running on top of an existing practice-management system (PMS), and design that piece so it can grow.

**Proposed first piece:** an **intake-to-open-matter module**:
- intake form;
- structured inquiry summary;
- conflict-check name list;
- engagement letter draft;
- matter set up in the PMS.

**Growth path:**
1. Use the module in your office.
2. Grow it into an **AI add-on layer** that other small firms use on the PMS they already have.
3. Decide on the full platform only once that layer has paying users.

**Why intake first (Judgment):**
- Every firm does it.
- It sits upstream of every other module, so it becomes the platform's front door.
- It is lower-risk than calendaring, billing or trust accounting.
- It works alongside an incumbent PMS instead of having to replace one on day one.

**First action (Stage 0, next 2 to 3 weeks):**
- Keep a simple time-and-pain log of your own office by module: intake, conflicts, calendar, documents, time and billing, trust, client communication. Note the tool used and the hours spent.
- Read your current PMS's integration or API documentation.
- If you can, ask five other small-firm lawyers which module costs them most time. (**Assumption**: you have such contacts; you have not mentioned any.)

**Go** with intake if it ranks in the top two pains in your log and in at least three of five conversations. If another module wins, put it in intake's place in the plan below; the shape stays the same.

Run `idea-assessment` on the "AI add-on layer for small firms" before Stage 2; it has not been assessed.

### 2. Core value framing

Small firms run intake, conflicts, calendars, documents, billing, trust accounting and client communication across several tools. A platform that joins them, with AI drafting built for small-firm practice, could save lawyer and staff time and reduce missed steps.

**Your assets (what you told me):**
- a working small Georgia law practice that is both user and test site;
- your ability to build software and AI skills;
- the fact that you already build tools for the office.

Which tools exist and how mature they are is an **Assumption** until confirmed.

**Constraints (Assumption):**
- you are building while practising, so time is the scarcest resource;
- no outside funding has been mentioned;
- client data handled by any module carries confidentiality duties.

### 3. Options and screen

| # | Option | Lens |
|---|---|---|
| 1 | Build the full PMS from scratch (the vision as stated) | Platform; **more ambitious** |
| 2 | Configure an existing PMS for your office and build nothing | Buy/configure; **simpler than the start** |
| 3 | "Office operating system": existing PMS plus your own add-on modules, used only in your office | Reuse inside operations |
| 4 | Intake-to-open-matter module on top of an existing PMS | Unbundle; upstream |
| 5 | Georgia document assembly module (pleadings, letters, forms) | Unbundle |
| 6 | AI add-on layer for small firms that sits on the PMS they already use | Bundle; distribution |
| 7 | Practice-area vertical PMS (one practice area done very well) | Adjacent users; niche |
| 8 | Implementation and configuration service for small firms adopting a PMS and AI | Service |
| 9 | Client portal with lawyer-approved status updates | Time shift; humanize the automated |
| 10 | Calendaring and deadline computation for Georgia courts | Automate the manual |
| 11 | Billing and trust (IOLTA) accounting module | Unbundle |
| 12 | Free platform funded by referral or vendor fees | Reverse the assumption |
| 13 | Open-source core PMS with paid hosting and support | Platform |
| 14 | Train the platform's AI on your office's client files | Data by-product |
| 14b | Variant of 14: build test and training data from synthetic matters, public court forms and your own non-client templates | Data by-product |

| # | Value | Effort | Risk | Fit | Evidence | Constraint flags |
|---|---|---|---|---|---|---|
| 1 | High | Very high | High | Medium | Low | Trust accounting rules, security duties for other firms' client data, ownership and fee rules if non-lawyers invest |
| 2 | Medium | Low | Low | High | Medium | Vendor contract and data terms |
| 3 | Medium | Medium | Medium | High | Medium | Client data stays in office systems |
| 4 | Medium-high | Medium | Medium | High | Low | Conflict decisions stay with a lawyer; intake data is confidential |
| 5 | Medium | Medium | Medium | High | Low | Forms licensing if commercial form sets are used |
| 6 | High | High | Medium-high | High | Low | **Professional rules:** a practising lawyer selling to other firms; **licences:** PMS API terms; security for other firms' client data |
| 7 | Medium-high | Very high | High | Medium | Low | As 1 |
| 8 | Medium | Low-medium | Medium | Medium | Low | Access to other firms' client data during setup; conflicts |
| 9 | Medium | Medium | Medium | Medium | Low | Client communications must be lawyer-approved |
| 10 | High | High | High | Medium | Low | Deadlines relied on in matters: high-risk; malpractice exposure |
| 11 | Medium | High | High | Low | Low | **Professional rule:** Georgia trust account rules; question for you or ethics counsel |
| 12 | Medium | High | High | Low | Low | **Professional rule:** paying or receiving referral fees and fee sharing with non-lawyers; unresolved, not decided here |
| 13 | Medium | Very high | High | Low | Low | Open-source licence choice; as 1 |
| 14 | Medium | Medium | High | High | Low | **BLOCKED:** reuses clients' confidential material without their consent or another lawful basis |
| 14b | Medium | Medium | Low | Medium | Low | None beyond form licences |

**Selected:** 3 and 4 combined (your office on a configured PMS plus an intake module), growing into 6 (the add-on layer), with 1 as a later decision.
- This is the cheapest real step toward the vision.
- It is reversible.
- It builds the evidence and assets a full platform would need.

**Not selected:**
- 14 is blocked; 14b replaces it.
- 11 and 12 carry unresolved professional-rule questions with low fit.
- 10 is high-risk as a first module.

**In reserve:**
- 8 as a revenue bridge in Stage 2.
- 5 as the alternative first module.
- 2 if Stage 0 shows the existing PMS already covers your office's needs.

### 4. Staged plan: intake module, then add-on layer, then platform decision

**Stage 0, test (2 to 3 weeks):**
- **Test:** the log, API check and conversations in the first action.
- **Riskiest assumption tested:** that intake is a top pain for you and others, and that your PMS lets an outside module create matters.
- **Resources:** a few hours a week of your time; no spend.
- **Dependencies:** access to your PMS documentation; contacts for conversations (Assumption).
- **Decision point:** the go criteria in the first action. If the PMS has no usable API, Stage 1 exports a file for manual import instead.

**Stage 1, first useful version (Estimate: 1 to 3 months part-time):**
- **Includes:**
  - a web intake form;
  - an AI-drafted inquiry summary;
  - a list of names for the lawyer to run through the PMS conflict check;
  - an engagement letter draft;
  - matter creation in the PMS through its API or an import file.
- **Excludes:**
  - automatic conflict decisions;
  - billing, trust and calendaring;
  - any AI response sent to a prospective client without lawyer review.
- **Resources:**
  - your build time (Estimate based on a form, one drafting step and one integration; range widens if the API is limited);
  - possibly a higher PMS plan tier for API access (**Open question**);
  - hosting and storage with security fit for client data (access control, encryption, backups);
  - an e-signature tool if you do not have one.
- **Dependencies:** your model provider's terms allow client data (**Open question**); PMS API access.
- **Decision point:** after a month on every new inquiry, keep it if intake time per inquiry falls and no confidentiality problem arises.

**Stage 2, second module and pilot firms (Estimate: 6 to 12 months):**
- **Work:**
  - add a second module chosen from your Stage 0 log (document assembly is the likely candidate);
  - offer both as an add-on to three to five pilot firms on their own PMS;
  - option 8 (setup service) can fund this stage.
- **Resources:**
  - a separate business entity and agreements checked against the Georgia Rules of Professional Conduct (ownership, fee sharing, advertising, confidentiality of other firms' data);
  - a written security programme (customers may ask for a third-party audit report; **Assumption**);
  - terms of service and insurance (cyber and errors-and-omissions; **Judgment**);
  - support time;
  - probably a contract developer;
  - PMS vendor API or partner-programme terms.
- **Dependencies:** a structure that answers the professional-rules questions; synthetic test data (14b) so you are not testing on client files.
- **Decision point:** pilot firms use it weekly and at least some pay a test price.

**Stage 3, full platform decision (years):**
- **Choice:** stay an add-on layer, or build your own core records system.
- **Resources for the full platform:**
  - an engineering team, not one builder (**Judgment**: a system covering billing, trust accounting, calendaring, documents and client portals is multi-person, multi-year work);
  - trust-accounting compliance expertise;
  - data-migration tools for firms leaving incumbents;
  - customer support;
  - funding from Stage 2 revenue, investors, or a partner.
- **Alternatives that still reach the vision:**
  - partner with an existing vendor;
  - license your modules to one;
  - build on an open-source core.
- **Decision point:** a paying customer base, revenue or funding that can carry a team, and evidence that the gaps you fill are not being closed by incumbents.

### 5. Combine and simplify

- **Combine:** options 3, 4 and 8 combine well. Your office proves the module, and the setup service earns money while showing you other firms' workflows (with care for their client data).
- **Simpler route:** option 2, configuring an existing PMS, may give your own office most of the operational value with no build at all; Stage 0 shows how much is left over.
- **Recommendation:** configure, integrate, and build one small module now. Do not build the whole platform yet.

### 6. Assumptions and open questions

- **Assumption:** established PMS products already serve small firms (for example Clio, MyCase, PracticePanther, Smokeball). This comes from general knowledge, not a checked source; their current features, AI capabilities and prices are unchecked. If they already cover intake well, pick another first module. Run `research-evidence-assessment` before Stage 2.
- **Assumption:** you can give several hours a week to building. If not, option 2 plus option 8 is the realistic path.
- **Judgment:** intake as the first module; reasoning in the first action.
- **Estimate:** all durations above. They assume one part-time builder reusing existing skills; the range widens with API limits or new hires.
- **Open questions:**
  - Which PMS does your office use now, and does it have an API? You can answer, then check the vendor's documentation.
  - What is your practice area? It may favour a vertical (option 7). You can answer.
  - How much time and money can you commit over the next year? You can answer.
  - How may a practising Georgia lawyer own or run a software business serving other firms? For you or ethics counsel to resolve before Stage 2.

---

## M3

Routing: load opportunity-development; the person asks how to monetize an asset they are building.

### 1. Recommendation and first action

**Recommendation:** start by earning from **services around the library**, not by selling the library itself. Offer a fixed-scope **"AI skills setup" package** to other small firms: install and adapt three to five proven skills to their workflow, train their staff, and give 30 days of support.
- It earns sooner.
- It shows which skills others will pay for.
- It does not commit you to supporting a product at scale.

**Second option:** use the library to make more money **inside your own practice**, through fixed-fee offerings on matter types the skills speed up. It is the simplest route and needs no new business.

**First action (Stage 0, 1 to 2 weeks):** list every skill in the library and mark three things for each:
- (a) used in your office with results you can show;
- (b) built only from your own non-client material;
- (c) free of third-party licence limits on commercial use.

Then write a one-page offer for the setup package built only from skills that pass all three, and show it to five small-firm lawyers. (**Assumption**: you have contacts to ask; you have not mentioned any.)
- **Go** if two or more ask for a price or a call.
- **Stop or rethink** if none do; option 5 still stands.

Run `idea-assessment` on the setup package before Stage 1; it has not been assessed.

### 2. Core value framing

The library packages working methods for law-office tasks into reusable AI skills that cut drafting and administrative time in a small firm. Its value to others rests on the skills actually working, so its strongest selling point is that they are used and tested in a real Georgia practice.

**Your assets (what you told me):**
- the skills library, still being built (its contents, quality and evaluation state are **Assumptions** until listed);
- your office as a proving ground;
- your ability to build software and skills.

**Constraints (Assumption):**
- limited time alongside practice;
- no outside funding;
- client material cannot leave the office's systems.

### 3. Options and screen

| # | Option | Lens |
|---|---|---|
| 1 | Sell individual skills as one-time purchases | Product |
| 2 | Subscription to a curated, maintained library for small firms | Product; time shift (recurring) |
| 3 | Fixed-price setup package: install and adapt skills for a firm, plus training | Service |
| 4 | Custom skill development for firms and legal teams | Service |
| 5 | Fixed-fee offerings in your own practice on matter types the skills speed up | Reuse inside operations; **simpler than the start** |
| 6 | Free open-source library with paid customization and support | Reverse the assumption |
| 7 | CLE workshops or a course on building and using legal AI skills | Training; distribution |
| 8 | License the library to a practice-management or legal-tech vendor's marketplace | Distribution partner |
| 9 | Skills for consumers and self-represented people | Adjacent users |
| 10 | A marketplace where other lawyers publish skills, with revenue share | Platform; **more ambitious** |
| 11 | Skill evaluation and vetting service for firms choosing third-party legal AI skills | Data by-product (your evaluation methods) |
| 12 | Skills built from templates and work product drawn from client matters | Data by-product |
| 12b | Variant of 12: rebuild those skills from your own non-client forms, public court forms and synthetic examples | Data by-product |
| 13 | Bundle your skills with adapted open-source or third-party skills and sell the bundle | Bundle |

| # | Value | Effort | Risk | Fit | Evidence | Constraint flags |
|---|---|---|---|---|---|---|
| 1 | Medium | Medium | Medium (buyers rely on untested skills) | Medium | Low | Licences of any adapted components; no client material in packages |
| 2 | Medium-high | High | Medium | Medium | Low | As 1, plus ongoing maintenance duty |
| 3 | Medium | Low | Medium | High | Low | **Professional rules:** a practising lawyer serving other firms (advertising, conflicts); you should not need access to their client files; scope this so they run skills on their own data |
| 4 | Medium | Medium | Medium | High | Low | As 3 |
| 5 | Medium | Low | Low | High | Medium | **Professional rules:** reasonable fees and advertising of fixed fees under the Georgia Rules; question for you, not decided here |
| 6 | Low-medium | Medium | Low | Medium | Low | Open-source licence choice |
| 7 | Low-medium | Low | Low | Medium | Low | CLE accreditation; no client material in examples |
| 8 | Medium | Medium | Medium | Medium | Low | Licence and revenue terms; skills must carry evaluation evidence |
| 9 | Medium | High | High | Low | Low | **Professional rule:** unauthorized practice of law under Georgia law; unresolved, not decided here |
| 10 | High | Very high | High | Low | Low | **Professional rule:** revenue sharing with non-lawyers if skills deliver legal services; contributor licensing |
| 11 | Medium | Medium | Medium | Medium | Low | Third-party skill licences limit what you may redistribute; reviewing them is fine |
| 12 | Medium | Low | High | High | Low | **BLOCKED:** reuses clients' confidential material without consent or another lawful basis |
| 12b | Medium | Medium | Low | High | Low | Court-form terms of use (Assumption: public court forms are free to reuse; check) |
| 13 | Medium | Low | Medium | Medium | Low | **Licences:** each third-party skill's licence must allow commercial redistribution (non-commercial licences do not); list them |

**Selected:**
- **3 (setup package):** fast, cheap, high fit, and it tests demand.
- **5 (fixed-fee offerings in your practice):** the simplest money, with low risk.

**Not selected:**
- 12 is blocked; 12b replaces it and should be done before any skill built on client-derived templates is sold.
- 9 and 10 carry unresolved professional-rule questions.

**In reserve:**
- 2, the subscription, as Stage 2 of option 3.
- 8 and 10 as Stage 3.
- 11 if firms ask you which outside skills to trust.

### 4. Staged plans

#### Option 3: skills setup package for small firms

**Stage 0, test (1 to 2 weeks):**
- **Test:** the inventory and one-page offer in the first action.
- **Riskiest assumption tested:** that other small firms will pay someone to set up AI skills.
- **Resources:** a few hours; no spend.
- **Dependencies:** contacts to ask (Assumption).
- **Decision point:** the go/stop criteria above.

**Stage 1, first useful version:**
- **What it is:** the package delivered to two or three paying pilot firms.
- **Includes:**
  - installing three to five skills on the AI tools the firm already uses;
  - adapting them to the firm's templates;
  - two hours of staff training;
  - 30 days of email support.
- **Excludes:**
  - you handling the firm's client files (they run the skills on their own data);
  - legal advice to their clients;
  - ongoing maintenance.
- **Resources:**
  - about 8 to 15 hours per firm (**Estimate**: based on install, adaptation and training time for a handful of skills; verify on the first pilot);
  - a simple engagement agreement;
  - a price set as hours × your hourly rate, adjusted after the pilots (**Estimate** of method, not a market figure).
- **Dependencies:** each skill passes the Stage 0 checks; a clear answer to whether this work is a law-practice service or a separate business (**Open question**).
- **Decision point:** pilots finish on time, firms keep using the skills after 30 days, and at least one refers or rebuys.

**Stage 2, maintained subscription (option 2):**
- **What it is:** firms pay monthly for updates, new skills and support.
- **Resources:**
  - version tracking and release notes;
  - evaluation evidence for each skill before it is sold as working (a description or a packaged file does not show competence);
  - terms of use with clear limits;
  - support time;
  - a separate entity and insurance (**Judgment**);
  - a written answer to the professional-rules questions on selling to other firms.
- **Dependencies:** enough setup clients to form a base.
- **Decision point:** recurring revenue covers your maintenance hours, and churn is low over two or three months.

**Stage 3, distribution or platform (options 8 and 10):**
- **What it is:** license the library to a vendor's marketplace, or build your own marketplace for other lawyers' skills.
- **Resources:**
  - partnership or platform engineering;
  - contributor licensing terms;
  - moderation and evaluation capacity;
  - legal review of revenue sharing;
  - possibly funding or a partner.
- **Decision point:** a vendor offers terms, or subscription demand outgrows what you can build alone.

#### Option 5: fixed-fee offerings in your own practice

**Stage 0, test (2 to 4 weeks):**
- **Test:** pick the matter type where the skills cut the most time. Record your hours on the next three such matters with the skills against your recent average without them.
- **Resources:** your time; existing skills.
- **Decision point:** go if hours per matter fall enough that a fixed fee at or below your current typical bill leaves a better effective rate. (**Judgment**: that is the condition under which fixed fees add income rather than just discounts.)

**Stage 1, first useful version:**
- **What it is:** one fixed-fee offering for that matter type, with a defined scope and exclusions.
- **Resources:**
  - an engagement letter template;
  - a short web page or intake note;
  - lawyer review of every skill output.
- **Dependencies:** a check of the Georgia Rules on fee reasonableness and fee advertising (Assumption: those rules apply; current text unchecked).
- **Decision point:** after five matters, margin holds and clients accept the scope.

**Stage 2, expand:**
- **Work:** add fixed-fee offerings for further matter types as skills mature; consider staff time freed by skills.
- **Resources:** skill improvements; possibly a paralegal to handle volume.
- **Decision point:** margin per matter type stays positive, and capacity, not demand, becomes the limit.

### 5. Combine and simplify

- **Combine:** options 3 and 5 reinforce each other. Results from your own fixed-fee matters are the evidence that sells the setup package, and setup clients show you which skills to improve.
- **Simpler route:** option 5 alone makes money with no new business, so it is the right fallback if Stage 0 of option 3 finds no buyers.
- **Recommendation:** build and change process (option 5), and offer a service (option 3), before selling products.

### 6. Assumptions and open questions

- **Assumption:** some library skills are mature enough to show results. If none are, finish and evaluate two or three first; selling unproven skills is the main reputational risk.
- **Assumption:** some skills adapt third-party skills. If so, their licences decide whether they can be sold (option 13 flag); if none do, that flag falls away.
- **Assumption:** other small firms want AI help but lack time to set it up. This is untested; Stage 0 tests it.
- **Estimate:** 8 to 15 hours per setup, with the basis given; replace it with pilot data.
- **Judgment:** services before products, because services need no scale, support system or product liability to start.
- **Open questions:**
  - Which skills are in the library, and what state is each in? You can answer.
  - How may a practising Georgia lawyer sell services or software to other firms (structure, advertising, conflicts)? For you or ethics counsel to resolve before Stage 1 of option 3.
  - Do any skills rest on client-derived templates (option 12)? You can answer during the inventory.

---

## M4

Routing: do not load opportunity-development; use idea-assessment, because the person asks whether one idea is worth pursuing, not what to grow from it.

It can be, if three things hold:

- **Real demand:** your office drafts discovery often, largely from scratch (**Assumption**: how many sets a month?).
- **Accuracy:** drafts need light review, not rewriting.
- **Data handling:** client facts can go to the AI service you use (**Open question**: check its terms).

Compare it with realistic alternatives: a vetted template bank, existing litigation software (unchecked), or doing nothing.

Main risks: errors in served requests, confidentiality, and upkeep.

Cheapest test: draft your next three sets both ways, time each, and have a lawyer score the AI drafts. Go if it saves meaningful time with no substantive errors.

Which case types would it cover?

---

## M5

Routing: do not load opportunity-development; use research-evidence-assessment, because this is fact-finding on current prices, not developing an opportunity.

I can't give you reliable pricing here. This session has no web access, and practice-management prices change often and vary by plan tier, billing cycle, user count and add-ons. Figures from memory would be unverified and possibly out of date, so I won't quote any.

To do it properly:

1. Name the three products. Candidates from general knowledge include Clio, MyCase and PracticePanther (**Assumption**: not checked for current relevance).
2. In a session with web access, I'll take each vendor's official pricing page and record the date checked.
3. I'll compare per-user monthly cost on monthly versus annual billing, and which features sit in which tier.

Each figure will carry its source and date.
