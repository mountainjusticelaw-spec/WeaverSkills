# Transcript, Batch 2 (M6 to M9): opportunity-development 0.3.0, run of 2026-12-18, run 2

Executor read only `SKILL.md`, `references/opportunity-lenses.md` and `evals/runs/2026-12-18/inputs.md`. No web, search, connectors or other tools were used. Each message is answered as the first message of a new conversation.

---

## M6

Routing: load opportunity-development. The person wants opportunities found, but "AI" alone is too broad to anchor them.

"AI" is a whole field, and you haven't named an asset, user or problem to build from yet. If I pick one framing myself, the options will look specific but rest on a choice you never made. Here are three framings, each tied to what I know about you: you own a small Georgia law practice and build software and AI skills for the office.

1. **AI inside your own practice.** Start from one office workflow (intake, drafting, deadline tracking, client updates or billing) and find where AI could save the most time or cut the most risk. The office doubles as a proving ground: you are the first user, and the results are your evidence.
2. **The AI skills and tools you already build, offered to others.** Start from what you have built for the office and find who else could use it, such as other small firms or legal-aid groups. It could go out as a product, a template or skill pack, a done-for-you service, or training.
3. **AI for your clients or prospective clients.** Start from your practice areas and find client-facing services, such as guided intake, plain-language explanations of a process, or status updates. These options carry professional-rule questions (advertising, confidentiality, unauthorized practice), which I would flag for you to decide, not settle myself.

Which one should I develop? You can also name a specific tool, workflow or goal (for example "the intake process" or "the skills library") and I'll build from that instead. Once you pick, I'll come back with 8 to 15 options, a screening table, and a staged plan with a cheap first test for the best ones.

---

## M7

Routing: load opportunity-development. The person wants product opportunities built from an existing asset.

### 1. Recommendation and first action

**Don't build a product out of the client's files.** Every product that reuses them for anyone other than that client needs the client's informed consent or another lawful basis, and that includes anonymized or aggregated versions. It also raises your confidentiality duties under the Georgia Rules of Professional Conduct. In the screen below I have marked all of those options **blocked**.

What you were after was the know-how from three years of negotiating these contracts. Most of that value lives in your own expertise, not in the client's documents, so you can rebuild it from material you own:

- **Selected option 1: a playbook-driven contract redline reviewer.** This is an AI skill that checks a draft contract against a negotiation playbook you write from your own knowledge. It is built and tested only on your own non-client forms, public contracts and synthetic contracts, and it can later be offered to other firms.
- **Selected option 2: a contract-intelligence register for that client, on its own contracts.** It is delivered to that client only, under the engagement or as a template the client runs itself. You may select it only after two steps. The client must agree in writing to the new scope, fees and where the data is held. You must also check the professional rules on business dealings with a client.

**First action (this week):** for one contract type you know well, such as an NDA or a services agreement, write a one-page playbook covering your standard position, your acceptable fallbacks and your walk-away points. Write it from memory, without opening the client's files. Then run an AI reviewer that follows the playbook against 5 to 10 public or synthetic contracts, and compare what it flags with what you flag.

**Until then:** keep the client's files out of any AI tool, build environment or repository that is not approved for client-privileged material.

### 2. Core value framing

The files record one client's negotiated outcomes: which positions counterparties accepted and how drafts moved toward signature. That knowledge is valuable to the client and, in general form, to anyone who negotiates similar contracts. The material itself is the client's confidential information. What you can use freely is the expertise you built doing the work.

**Assets and constraints, as stated or assumed:**
- Three years of one corporate client's contract files, negotiation history and redlines (stated). These are confidential client material and cannot be used as a product input without the client's consent.
- A small Georgia practice, and you build software and AI skills for the office (stated context).
- Your own non-client templates and forms (**Assumption**). If you don't have them, the variant options start from public sources and your own drafting.
- Constraints: confidentiality, professional-conduct rules, and a small team's time.

### 3. Options and screening

**Options generated.** "V" marks the variant that replaces a blocked option without the client's material.

| # | Option | Lens |
|---|---|---|
| A1 | Train or fine-tune a drafting or redlining model on the client's contracts and redlines, and sell it to other firms | Product |
| A1-V | Redline reviewer driven by a playbook you write, tested on public and synthetic contracts | Automate the manual |
| A2 | Sell a "market terms" benchmark built from the client's terms, anonymized and aggregated | Data by-product |
| A2-V | Market-terms reference built from publicly filed commercial contracts | Data by-product, rules and technology |
| A3 | Clause library extracted from the client's executed contracts | Unbundle |
| A3-V | Clause library and annotated templates drafted from your own non-client forms and public sources | Unbundle |
| A4 | Negotiation playbook product ("what counterparties usually concede") drawn from the client's history | Product |
| A4-V | Negotiation-playbook skill based on your own expertise, illustrated with synthetic examples | Product, template or skill |
| A5 | Contract-intelligence register for that client: obligations, renewal dates and its negotiated positions, delivered to the client only (as a service under the engagement, or as a template the client runs on its own contracts) | Reuse for the asset's owner |
| A6 | **Simpler than the starting point:** no product. A short negotiation checklist and prompt set for the office's own contract work, written from your own knowledge | Reuse inside your own operations |
| A7 | **More ambitious:** a negotiation copilot for small firms and in-house teams, where each customer's contracts stay in that customer's own separate space and the product supplies the playbook engine, with no pooled data | Platform |
| A8 | Training or a CLE workshop on AI-assisted contract negotiation, using only synthetic materials | Service or training |
| A9 | Generator of synthetic contracts and redlines for testing legal-AI tools, built without reference to client material | Data by-product, reverse the assumption |

**Screening.** Constraints were checked first. Blocked options stay in the table and are not selected.

| # | Constraint flags | Value | Effort | Risk | Fit | Evidence | Status |
|---|---|---|---|---|---|---|---|
| A1 | **Confidential client material** reused for others; needs client consent or a lawful basis | High | High | High | Medium | Low | **Blocked**; variant A1-V |
| A2 | **Confidential client material**; anonymizing does not remove the need for consent; one client's terms may be re-identifiable | Medium | Medium | High | Low | Low | **Blocked**; variant A2-V |
| A3 | **Confidential client material**; the client may own or claim the contract text | Medium | Medium | High | Medium | Low | **Blocked**; variant A3-V |
| A4 | **Confidential client material** (the client's negotiating positions are among its most sensitive information) | High | Medium | High | Medium | Low | **Blocked**; variant A4-V |
| A1-V | Licenses of any public contracts or AI components used; if offered to other firms, a professional-rule check on advertising and on any fee arrangement with other lawyers | High | Medium | Medium | High | Low | **Selected** (combined with A4-V) |
| A2-V | Terms of use of the public source; currency of the data | Medium | High | Low | Low | Low | Reserve |
| A3-V | Ownership of any third-party forms used | Medium | Medium | Low | High | Medium | Folded into option 1 |
| A4-V | None beyond A1-V's | High | Low | Low | High | Low | **Selected** (combined with A1-V) |
| A5 | **Professional rules:** written client agreement to the new scope and fees; rules on business transactions with a client; where the data is hosted | Medium to high for that client | Medium | Medium | Medium | Low | **Selected**, with the professional-rule question as its first decision point |
| A6 | None | Low to medium | Low | Low | High | Medium | Becomes Stage 0 of option 1 |
| A7 | Security and data separation; licenses; professional rules if sold to lawyers | High | High | High | Medium | Low | Reserve (Stage 3 of option 1) |
| A8 | CLE accreditation rules, if CLE credit is offered | Low to medium | Medium | Low | Medium | Low | Reserve |
| A9 | Must be demonstrably built without client material | Low to medium | Medium | Medium | Low | Low | Reserve |

**Why these were selected.**
- **A1-V + A4-V, the playbook-driven reviewer.** It captures the value you were after, needs no client material, uses your skill-building ability directly, and can start small inside the office. **Judgment.**
- **A5, the register for that client.** It is the only way to turn the files themselves into value, and it does so for the party that owns them. It is selected only with the consent and professional-rule question as its first decision point. **Judgment.**
- **Reserve.** A7 is the long-term vision and becomes Stage 3 of option 1. A2-V is worth revisiting if you want a market-data angle without client material.

### 4. Staged plans

#### Option 1: playbook-driven contract redline reviewer (A1-V + A4-V, with A3-V and A6 folded in)

**Stage 0: test (1 to 2 weeks).**
- **Riskiest assumption:** an AI reviewer guided by your written playbook catches the issues you would catch, on contracts it has not seen, without any client data.
- **Test:**
  1. Write a playbook for one contract type.
  2. Collect 5 to 10 public or synthetic contracts of that type.
  3. Mark the material issues yourself first.
  4. Run the reviewer and compare its findings with yours.
- **Go:** the reviewer finds most of your material issues (for example 8 of 10) with few false alarms.
- **Stop or narrow:** it misses many issues. Fall back to the checklist alone (A6) or narrow it to one clause family.
- **Resources:** about 6 to 10 hours of your time (**Estimate**: one playbook plus reviewing 5 to 10 contracts), an AI model you already use (**Assumption**), and no spend.
- **Dependencies:** public or synthetic contracts only.
- **Decision point:** go or stop, as above.

**Stage 1: first useful version (about 1 to 2 months part-time).**
- **What it is:** a skill for one or two contract types, used on new office matters. It gives an issues list with suggested redline language, and you review every output before it is relied on.
- **Includes:** the playbook, the issues report and suggested language.
- **Excludes:** automatic editing of documents, storage of client documents, and other contract types.
- **Resources:**
  - About 20 to 40 hours of build and testing time (**Estimate**, based on one skill plus an evaluation set).
  - A test set of 15 to 20 synthetic contracts.
  - An AI environment approved for client documents, for live matters.
- **Dependencies:** client material enters only systems approved for it; the Stage 0 result.
- **Decision point:** after about 10 live uses, compare time saved and issues missed. Continue if it saves meaningful time with no material miss.

**Stage 2: offer it to other small firms or in-house teams (months).**
- **What it is:** a skill or template pack. Each customer adapts the playbook to its own positions and runs it on its own documents.
- **Resources:**
  - Packaging and documentation.
  - License terms and a support channel.
  - A check of the professional rules on advertising and on any arrangement with other lawyers.
  - A check with your malpractice carrier.
  - Possibly a contractor for packaging.
  - A way to reach buyers. **Assumption:** you can reach 3 to 5 outside lawyers yourself. If not, you need a distribution partner such as a bar section or a legal-tech marketplace.
- **Dependencies:** the Stage 1 evidence; licenses of any third-party components.
- **Decision point:** 3 to 5 outside users commit or pay.

**Stage 3: the copilot platform (A7, longer term).**
- **What it is:** a multi-customer service where each customer's data stays separated.
- **Resources:**
  - One or more developers.
  - A security review and hosting.
  - Probably outside funding or a partner. **Estimate:** materially more than a part-time owner can supply; the range depends on scope and has not been sized.
- **Dependencies:** Stage 2 demand; a security design reviewed by someone qualified.
- **Decision point:** enough paying demand at Stage 2 to justify the build, or a partner willing to carry the platform.

#### Option 2: contract-intelligence register for that client (A5)

**Stage 0: test (1 to 3 weeks).**
- **First decision point, the professional-rule and consent question.**
  1. Check the Georgia Rules of Professional Conduct on confidentiality and on business transactions with a client. You decide this; I'm only flagging it.
  2. Have one conversation with the client: would they value a searchable record of their own obligations, renewal dates and negotiated positions? That conversation is yours to have.
- **Go:** the client wants it and agrees in writing to scope, fees and where the data lives, and your rules check raises no bar.
- **Stop:** the client has no interest, or the rules question is unresolved.
- **Resources:** 2 to 4 hours of your time (**Estimate**), and no spend.
- **Dependencies:** the client's availability.
- **Decision point:** the client's written agreement plus your rules check.

**Stage 1: first useful version.**
- **What it is:** a register of that client's contracts, built by an extraction step you run inside an environment approved for its material, with every entry reviewed by you, and delivered to the client.
- **Excludes:** any use of the data for anyone else.
- **Resources:** about 15 to 30 hours (**Estimate**, depending on the number of contracts); an approved environment; your review time.
- **Dependencies:** the Stage 0 agreement; the client's data staying in its approved home.
- **Decision point:** the client uses the register and renews or extends the engagement.

**Stage 2: grow it.**
- **What it is:** either hand the client a template it runs on its own contracts, or offer the same service to other clients, each on its own data separately.
- **Resources:**
  - Engagement-letter language for the service.
  - Packaging the template.
  - Security documentation.
- **Dependencies:** the Stage 1 result; a separate agreement with each new client.
- **Decision point:** a second client signs on.

### 5. Combine and simplify

- **Shared core.** Options 1 and 2 both read a contract and compare it against positions. Build that reading-and-comparison step once and use it for both.
- **A6 is already inside option 1.** The written playbook is Stage 0, and it is useful even if nothing else is built.
- **Configure before building.** An existing contract-review product that accepts custom playbooks might reach most of option 1's value without a build. **Assumption:** such products exist and accept custom playbooks; `research-evidence-assessment` can check this.
- **My recommendation:** write the playbook first, because it is an asset either way. Run Stage 0, then decide between building and configuring.

### 6. Hand-off

Neither selected option has been assessed. Before Stage 1, I suggest running `idea-assessment` on option 1.

### Assumptions and open questions

- **Judgment:** reusing the client's files outside that client's own matters needs its consent or another lawful basis, and "anonymized" does not remove that need. This follows the skill's screening rule; whether a given use is permitted is for you to decide under the professional rules.
- **Open question:** the exact Georgia Rules of Professional Conduct that apply. Confidentiality is likely Rule 1.6; business transactions with a client is Rule 1.8(a) in the ABA Model numbering. **Assumption:** Georgia uses the same numbering. You, or the State Bar of Georgia's ethics resources, can resolve this; I have not checked the current text.
- **Open question:** whether the client's engagement terms say anything about ownership or reuse of work product and contract text. Your engagement letter answers this.
- **Assumption:** you have your own non-client forms. If you don't, option 1 starts from public contracts and your drafting, and Stage 0 takes longer.
- **Assumption:** public contracts usable for testing are available, and their terms of use allow it. Check this before Stage 0.
- **Estimate:** all hours above are rough ranges based on the size of each step. None has been measured.
- **Open question:** whether you want a product sold to others (option 1) or a deeper service to existing clients (option 2). That choice sets which plan gets your first month.

---

## M8

Routing: load opportunity-development. "What else could it become" is this skill's core trigger.

You asked for exactly three options, so there are three. They still include one option simpler than the tool you have and one more ambitious.

### 1. Recommendation and first action

**Build the deficiency-letter drafter first (Option 1), then the responses-and-objections drafter (Option 2).** Option 1 reuses most of what the current tool already knows, can be tested in days, and carries little risk. Option 2 is worth more but touches client facts and has response deadlines attached. Option 3, a full discovery workspace, is the long-term direction; Options 1 and 2 are its first two pieces.

**First action:** take one closed matter where the other side's responses were incomplete. Have the current tool's request set plus those responses drive a draft conferral letter. Compare it with the letter you actually sent. Do this inside the systems where that matter's material already lives.

### 2. Core value framing

The tool turns a lawyer's case theory into well-formed discovery requests faster than drafting them by hand. That saves the office time at a repetitive step in litigation. The same understanding of requests, definitions and scope applies at the steps just before and after drafting.

**Assets:** the existing internal discovery-request drafting tool (stated), and your ability to build software and AI skills (stated context). **Assumption:** the tool runs on an AI model with your office's request templates. If it is built differently, the effort estimates change.

### 3. Options and screening

| # | Option | Lens |
|---|---|---|
| 1 | **Simpler than the starting point:** a deficiency (good-faith conferral) letter drafter. It takes your served requests and the other side's responses, flags the evasive or incomplete answers, and drafts the conferral letter that precedes a motion to compel | Downstream, unbundle |
| 2 | Responses-and-objections drafter for discovery served on your clients: the mirror image of the current tool | Downstream, adjacent use |
| 3 | **More ambitious:** a discovery workspace covering requests, responses, deficiencies, response deadlines and a production log. It is used in the office first and could later be offered to other small Georgia firms | Platform, time shift, bundle |

| # | Constraint flags | Value | Effort | Risk | Fit | Evidence |
|---|---|---|---|---|---|---|
| 1 | Uses client matter material, so it runs only in office systems approved for it; every letter reviewed and approved by you before it goes out | Medium | Low | Low | High | Medium (based on your existing tool) |
| 2 | Client-privileged facts in every draft; legal work product relied on in a matter, so you review every output; response deadlines attach | High | Medium | Medium to high | High | Low |
| 3 | Deadlines must be checked by a person; offering it to other firms raises licensing, data-security and professional-rule questions to check | High | High | High | Medium | Low |

No option is blocked. None reuses one client's material for another client or a third party, provided each matter's material stays in that matter.

**Selected:** Option 1 (fast, low risk, proves the reuse) and Option 2 (highest value to the office). **Reserve:** Option 3, reached by combining 1 and 2 and adding deadline tracking.

### 4. Staged plans

#### Option 1: deficiency-letter drafter

**Stage 0: test (days).**
- **Riskiest assumption:** the tool can reliably tell a complete response from an evasive one.
- **Test:** run it on 3 closed matters and compare with your own judgment and the letters you sent.
- **Go:** it flags the answers you flagged and the drafts need only light editing.
- **Stop:** it misses deficiencies you caught, or invents ones that aren't there.
- **Resources:** 3 to 6 hours of your time (**Estimate**), the existing tool, and no spend.
- **Dependencies:** closed-matter files in approved systems.
- **Decision point:** go or stop, as above.

**Stage 1: first useful version.**
- **Includes:** the deficiency list and a draft letter, used on live matters, each reviewed and approved by you before it is sent.
- **Excludes:** drafting the motion to compel, and automatic sending.
- **Resources:** 10 to 20 hours (**Estimate**) and a small test set of anonymized or synthetic request-and-response pairs, for regression checks only.
- **Dependencies:** the Stage 0 result.
- **Decision point:** after about 5 live uses, keep it if it saves time with no missed deficiency.

**Stage 2: extend it to motion-to-compel drafts.**
- **What it is:** the motion and supporting summary, built from the deficiency list.
- **Resources:** further build and testing time (**Estimate:** 20 to 40 hours) and your review of every filing.
- **Dependencies:** Stage 1 accuracy; current Georgia procedural requirements checked by you.
- **Decision point:** whether drafting motions saves enough time to justify the higher stakes of a filed document.

#### Option 2: responses-and-objections drafter

**Stage 0: test (1 to 2 weeks).**
- **Riskiest assumption:** drafts are close enough to your standard that editing them is faster than writing from scratch.
- **Test:** on 2 closed matters, generate responses and objections to the requests you actually received. Compare them with your served responses and time the edit.
- **Go:** it saves at least a third of drafting time (**Judgment:** the threshold at which it is worth maintaining) and has no objection you would have to withdraw.
- **Stop:** you rewrite most of it.
- **Resources:** 6 to 10 hours (**Estimate**) and the existing tool's request parsing.
- **Dependencies:** closed-matter files in approved systems.
- **Decision point:** go or stop, as above.

**Stage 1: first useful version.**
- **Includes:** objection drafts and response shells with placeholders for client facts, which you complete.
- **Excludes:** filling in client facts automatically, and calculating deadlines.
- **Resources:** 20 to 40 hours (**Estimate**) and a skill-level test set with critical cases (for example a privileged request and a compound request).
- **Dependencies:** the Stage 0 result; an AI environment approved for client material.
- **Decision point:** after about 5 live matters, keep or retire it.

**Stage 2: fill in client facts from the matter file, with your review.**
- **Resources:** integration with wherever matter facts live; more testing; a review of each output before service.
- **Dependencies:** Stage 1 accuracy; knowing where matter facts are stored. **Open question:** which system.
- **Decision point:** whether it remains accurate enough on live matters. This stage leads into Option 3.

### 5. Combine and simplify

- **Combine.** Options 1 and 2 share a component that reads discovery requests and responses; build it once. Together they make up two-thirds of Option 3.
- **Simpler route for Option 3.** Before building deadline tracking, check whether the office's existing calendar or practice-management setup can hold response deadlines. Configuring that is likely cheaper than building it. **Judgment.**

### 6. Hand-off

Option 2 has not been assessed on its own merits. I suggest running `idea-assessment` on it before Stage 1.

### Assumptions and open questions

- **Assumption:** Georgia requires a good-faith conferral before a motion to compel, which is what Option 1 drafts. I have not checked the current rule; please confirm it before relying on the letter format.
- **Assumption:** the existing tool's request structure can be reused for parsing responses. If it is a set of prompts without structured output, Option 1's effort rises.
- **Estimate:** all hours are rough ranges based on the scope of each step. None has been measured.
- **Open question:** whether you would ever offer these tools outside the office. That decides whether Option 3's licensing and professional-rule questions matter. Only you can answer it.

---

## M9

Routing: load opportunity-development. "What else could we do with it?" is this skill's core trigger.

**A note before the options:** this session has a Gmail account and Clio Manage connected. Neither of us has mentioned them, and a connected account shows what I can reach, not what your office uses. I have therefore not treated either as one of your assets. Where an option would depend on a practice-management or email integration, it is labelled **Assumption**. If your office does run Clio Manage, tell me and Option 9 moves up.

### 1. Recommendation and first action

**Develop the responses-and-objections drafter (Option 1) as the main extension, and build the deficiency-letter drafter (Option 2) first as a quick win.** Together they cover the discovery steps right after the one your tool already handles, reuse its understanding of requests, and stay inside the office. Packaging the tool for other small Georgia firms (Option 10) is the strongest outward-facing option; I hold it in reserve until the office has its own evidence.

**First action:** on one closed matter, have the tool's request set plus the other side's actual responses drive a draft conferral letter. Compare it with the letter you sent. Keep it within the systems where that matter's material already lives.

### 2. Core value framing

The tool turns a lawyer's case theory into well-formed discovery requests faster than hand-drafting. It saves the office time at a repetitive, rules-bound step in litigation. Its knowledge of requests, definitions and scope applies to neighbouring steps, and possibly to other firms.

**Assets:** the existing internal discovery-request drafting tool (stated), and your ability to build software and AI skills (stated context). **Assumptions:** the tool runs on an AI model with your office's templates; the office uses a calendar or practice-management system of some kind, though which one has not been stated.

### 3. Options and screening

| # | Option | Lens |
|---|---|---|
| 1 | Responses-and-objections drafter for discovery served on your clients | Downstream |
| 2 | Deficiency (good-faith conferral) letter drafter from your requests and the other side's responses | Downstream, unbundle |
| 3 | **Simpler than the starting point:** a library of tested request sets by case type (for example auto accident or contract dispute), usable without the AI | Unbundle, serve the novice |
| 4 | Non-party subpoena drafter (documents, records custodians) | Adjacent task |
| 5 | Deposition outline drafter that uses the same case theory and the responses received | Downstream |
| 6 | Discovery plan at case opening: what to ask for, when, and in what order | Upstream, time shift |
| 7 | Federal-court and other-state versions of the tool | Adjacent users |
| 8 | Training or a workshop for small-firm lawyers and paralegals on AI-assisted discovery | Service or training |
| 9 | Practice-management integration: save drafts to the matter and diary the response deadlines (**Assumption:** the office uses a system with an integration point; not confirmed) | Bundle, time shift |
| 10 | Package the tool as a skill or template pack for other small Georgia firms | Product |
| 11 | Done-for-you discovery drafting for other firms | Service |
| 12 | Request library improved by aggregated usage across firms | Data by-product |
| 13 | **More ambitious:** a discovery workspace for small firms covering requests, responses, deficiencies, deadlines, production log and motions | Platform |

**Screening.** Constraints were checked first; no option is selected over a blocking flag.

| # | Constraint flags | Value | Effort | Risk | Fit | Evidence |
|---|---|---|---|---|---|---|
| 1 | Client-privileged facts, so approved office systems only; work product relied on in a matter, so you review every output | High | Medium | Medium to high | High | Low |
| 2 | Client matter material in approved systems only; you approve every letter before it goes out | Medium | Low | Low | High | Medium |
| 3 | If built from past matters, remove client specifics; otherwise none | Low to medium | Low | Low | High | Medium |
| 4 | Non-party privacy in records requests | Medium | Low | Low | High | Low |
| 5 | Client-privileged facts; you review every output | Medium | Medium | Medium | Medium | Low |
| 6 | None beyond review | Medium | Medium | Low | Medium | Low |
| 7 | Rules differ by court; each version must be checked against its own rules | Medium | Medium | Medium | Medium | Low |
| 8 | CLE accreditation rules, if credit is offered | Low to medium | Medium | Low | Medium | Low |
| 9 | Deadlines must be checked by a person; **Assumption** about which system the office uses; connector access is a Tier 2-type access decision | Medium | Medium | High | Unknown | Low |
| 10 | Licenses of any components inside the tool; professional-rule check on selling to other lawyers (advertising); any client material must be removed from templates | Medium to high | Medium | Medium | High | Low |
| 11 | **Professional rules:** fee arrangements with other lawyers and supervision of outsourced work, flagged for you to decide; other firms' client material enters your systems | Medium | High | High | Medium | Low |
| 12 | **Confidential material** from other firms' matters; needs each firm's and client's consent even in aggregate. **Blocked.** Variant: improve the library from your own reviewed drafts plus anonymous structured feedback (for example "this request drew objections", without the text) that firms opt into | Medium | High | High | Low | Low |
| 12-V | Consent terms for the feedback; no matter text collected | Low to medium | Medium | Medium | Medium | Low |
| 13 | All of 1, 9 and 10's flags combined; security for other firms' data | High | High | High | Medium | Low |

**Selected:**
- **Option 1:** the highest value inside the office, with a high fit to what you built.
- **Option 2:** the cheapest test, low risk, and it proves the reuse.

**Reserve:**
- **Option 10:** the best outward step once Options 1 and 2 have office evidence, with licensing and professional-rule checks as its first decision point.
- **Option 13:** the long-term direction.
- **Option 3:** a low-effort by-product worth doing alongside.

### 4. Staged plans

#### Option 2: deficiency-letter drafter (the quick win)

**Stage 0: test (days).**
- **Riskiest assumption:** the tool can tell complete answers from evasive ones.
- **Test:** run it on 3 closed matters against your own judgment and the letters you sent.
- **Go:** it flags what you flagged and needs only light edits.
- **Stop:** it misses or invents deficiencies.
- **Resources:** 3 to 6 hours of your time (**Estimate**), the existing tool, and no spend.
- **Dependencies:** closed-matter files in approved systems.
- **Decision point:** go or stop, as above.

**Stage 1: first useful version.**
- **Includes:** the deficiency list and a draft letter on live matters, each approved by you before sending.
- **Excludes:** drafting the motion to compel, and sending anything automatically.
- **Resources:** 10 to 20 hours (**Estimate**) and a small synthetic test set.
- **Dependencies:** the Stage 0 result.
- **Decision point:** after about 5 live uses, keep it if there is no missed deficiency and time is saved.

**Stage 2: motion-to-compel drafts.**
- **Resources:** 20 to 40 hours (**Estimate**) and your review of every filing.
- **Dependencies:** Stage 1 accuracy; current Georgia procedural requirements checked by you.
- **Decision point:** whether drafting motions saves enough time to justify the higher stakes.

#### Option 1: responses-and-objections drafter (the main extension)

**Stage 0: test (1 to 2 weeks).**
- **Riskiest assumption:** editing the drafts is faster than writing from scratch.
- **Test:** generate responses and objections for 2 closed matters, compare them with what you served, and time the edit.
- **Go:** it saves at least a third of drafting time (**Judgment:** the point where maintaining it pays off) and has no objection you would need to withdraw.
- **Stop:** you rewrite most of it.
- **Resources:** 6 to 10 hours (**Estimate**).
- **Dependencies:** closed-matter files in approved systems.
- **Decision point:** go or stop, as above.

**Stage 1: first useful version.**
- **Includes:** objection drafts and response shells with placeholders for client facts, which you complete.
- **Excludes:** automatic client facts and deadline calculation.
- **Resources:**
  - 20 to 40 hours (**Estimate**).
  - A test set with critical cases (a privileged request, a compound request, a request outside the scope of discovery).
  - An AI environment approved for client material.
- **Dependencies:** the Stage 0 result.
- **Decision point:** after about 5 live matters, keep, adjust or retire it.

**Stage 2: fill client facts from the matter file and track response deadlines.**
- **Resources:**
  - Integration with whichever system holds matter facts and the calendar. **Assumption:** it has an integration point. If the office uses Clio Manage, that would be the candidate, but nothing in this conversation confirms it.
  - Your decision to grant any connector access.
  - Further testing.
  - Human checking of every deadline.
- **Dependencies:** Stage 1 accuracy; confirming the system.
- **Decision point:** accuracy on live matters, and whether deadline tracking is better configured in the existing system than built (Option 9).

#### Reserve path to Option 10 (for later)

- **Stage 0.** First decision points: the licenses of any components in the tool, and the professional-rule check on selling to other lawyers.
- **Test:** show a template pack to 3 to 5 small-firm lawyers. **Assumption:** you have such contacts. If you don't, the test needs a channel such as a bar section listserv or a local practice group.
- **Resources:** about 10 hours (**Estimate**).
- **Decision point:** at least 2 or 3 commit to trying it on a matter.

### 5. Combine and simplify

- **Shared component.** Options 1 and 2 share a component that reads requests and responses; build it once.
- **Option 3 for nearly free.** The request library falls out of the existing tool's tested outputs.
- **Configure rather than build.** For deadlines (Option 9), configuring the office's existing calendar or practice-management system is likely cheaper and safer than building (**Judgment**). Confirm which system that is first.

### 6. Hand-off

Option 1 has not been assessed on its own merits. I suggest running `idea-assessment` on it before Stage 1.

### Assumptions and open questions

- **Assumption:** the office's practice-management and email systems are unknown. The connected Gmail and Clio Manage accounts in this session are not evidence of what the office uses. **Open question for you:** does the office use Clio Manage? If so, Option 9 and Option 1's Stage 2 become more concrete.
- **Assumption:** Georgia requires good-faith conferral before a motion to compel, as Option 2 assumes. I have not checked the current rule.
- **Assumption:** the tool's request structure can be reused for parsing responses. If it is prompt-only with no structured output, Options 1 and 2 cost more.
- **Assumption:** peers for the Option 10 test. You have not mentioned other firms you could ask.
- **Estimate:** all hours are rough ranges based on the scope of each step. None has been measured.
- **Open question:** whether you want these tools to stay internal or eventually go outside the office. That decides whether the licensing and professional-rule questions on Options 10, 11 and 13 need answering now. Only you can say.
