---
name: opportunity-development
description: Develop a promising idea, capability, or problem area into concrete opportunities and a staged path to pursue them. Generates options with structured lenses (adjacent users, upstream and downstream workflow, unbundling and bundling, automation, data by-products, distribution partners), screens them on value, effort, risk, and fit with existing assets, and shapes the best into staged plans with experiments and resource needs. Use when someone wants to grow, expand, extend, monetize, or find more value in an idea or something they already have, asks what else it could become, or wants a roadmap from a small start to a big vision.
---

# Opportunity Development

## Purpose

Grow value from a starting point. Where `idea-assessment` judges one idea, this skill multiplies and shapes options: better formulations, adjacent opportunities, useful combinations, simpler entry points, and staged versions that lead to the owner's larger ambition.

## When to use

- "What else could this become?", "How do we get more out of this?", "How could this make money?"
- An idea passed assessment and needs a shape and a path.
- The owner has an asset (a system, a body of knowledge, a skill, a customer base, data) and wants to find opportunities around it.
- The owner has a big vision and needs an achievable first stage.

## When not to use

- Deciding whether a single idea is worth pursuing at all: use `idea-assessment` first, or run it on the top option afterwards.
- Pure fact-finding: use `research-evidence-assessment`.

If an earlier assessment found a fundamental flaw, spend the effort on viable alternatives rather than polishing the flawed concept.

## Inputs

The starting point (idea, asset, or problem area), the owner's goal or ambition, and known constraints. Helpful: existing assets the owner can leverage (skills, systems, relationships, data, reputation) and anything already ruled out.

Ask at most three questions if a missing answer would change the direction; otherwise label assumptions and continue.

The exception is a starting point too broad to anchor any option: a single word or a whole field ("AI", "blockchain", "legal tech") with no asset, user or problem named. Options built on a guessed anchor read as specific but rest on a choice the person never made. Do not pick one framing silently. Offer two or three concrete framings, each tied to something the person has told you (an asset, a workflow, a goal), ask which to develop, and stop there. If the person has asked you not to ask questions, name the framing you chose and why before the options.

## Method

### 1. Frame the core value

State in one or two sentences what value the starting point creates and for whom. List the owner's assets and constraints. This anchors every option to something real.

List as the owner's assets only what the person told you or a source you checked shows. Accounts, integrations, files, and tools connected to this session show what you can reach, not what the owner has or uses; an option built on one is an Assumption until confirmed. The same holds for people: a Stage 0 test that relies on the owner's peers, customers or partners labels that reliance an Assumption unless the person mentioned them.

### 2. Generate options

Use the lenses in [references/opportunity-lenses.md](references/opportunity-lenses.md). Aim for breadth first: eight to fifteen options, each one line, before judging any. Include at least one option that is simpler than the starting point and at least one that is more ambitious. If the person asks for a particular number of options, give that number and still screen them; with fewer than three, the simpler and more-ambitious requirement does not apply, and say so.

### 3. Screen

First, check each option against the constraints that decide whether it is usable at all. Do this before scoring, so that a blocked option cannot become the recommendation:

- **Confidential or privileged information.** An option that reuses a client's or third party's confidential material (documents, data, matter details, even in "anonymized" form) needs that party's consent or a lawful basis. Mark it blocked and always add at least one variant that does not depend on that material (within a requested count, the variant takes the blocked option's place rather than adding to it) (for example, built from the owner's own non-client material, public or synthetic data, or a template the client could use on their own data). Screen the variant like any other option.
- **Licenses and ownership.** Reusing third-party code, skills, content, or data depends on its license and any contract terms. Say which licenses need checking.
- **Professional and regulatory rules.** In regulated professions, rules can limit who may own, share fees in, advertise, or deliver the service. For a law practice, check the jurisdiction's rules of professional conduct, for example on confidentiality and on fee sharing with or ownership by non-lawyers. Flag the question for the responsible professional; do not decide it here.

An option blocked by one of these stays in the table, marked as blocked with the reason, and is not selected; its variant can be. An option with an unresolved licensing or professional-rule question can be selected only with that question named as its first decision point.

Then score each remaining option roughly (high, medium, low) on:

- **Value**: size of the benefit to users or the owner.
- **Effort**: time, money, and skills to reach a first useful version.
- **Risk**: what could go wrong, including legal, security, or reputational risk.
- **Fit**: how well it uses the owner's existing assets and direction.
- **Evidence**: how much of the above is supported versus assumed.

Show the screen as a table, with a column for constraint flags. Pick the top one to three and say why. Note any option worth keeping in reserve.

### 4. Shape the top options into staged paths

For each selected option:

- **Stage 0, test (days to weeks):** the cheapest experiment that tests the riskiest assumption; what result means go or stop.
- **Stage 1, first useful version:** the smallest thing real users would use; what it includes and excludes.
- **Stage 2 and beyond:** how it grows toward the larger vision, and what must be true to move on.
- For each stage, Stage 2 and later included: resources needed (people, money, tools, skills), dependencies, and the decision point. A later stage is where resources are most often left out, and where the owner most needs them named.

Prefer reversible and staged paths over large one-way commitments. Where the work is authorised and it would help, outline or build a minimal prototype or experiment instead of only describing it.

Respect the owner's ambition. If the larger vision needs resources the owner lacks, say what they are and how they might be obtained (partners, contractors, funding, buying instead of building) rather than quietly shrinking the goal.

### 5. Combine and simplify

Check whether two options combine into something stronger, or whether a simpler approach (configure an existing product, change a process, partner) reaches most of the value. Recommend whichever fits best: buy, configure, integrate, build, change a process, or take no action.

### 6. Recommend and hand off

Give the recommended option and its Stage 0 action. If the top option has not been assessed, suggest running `idea-assessment` on it.

## Output

1. Recommendation and the first action (top of the response).
2. Core value framing (two sentences).
3. Option list and screening table.
4. Staged plan for each selected option.
5. Assumptions and open questions. Label each load-bearing statement: **Verified** (checked against a primary source, say how), **Source-reported** (a source you can name says so; not confirmed; general knowledge with no nameable source is an Assumption), **Assumption** (state what changes if false), **Estimate** (give basis and range), **Judgment** (give the reasoning), or **Open question** (say who or what could resolve it).

## Quality bar

- Options are specific to this starting point, not generic business advice. A starting point too broad to anchor them gets framings and a question first, not a plan built on a guessed framing.
- At least one simpler-than-start option and one more-ambitious option appear (unless fewer than three options were requested).
- Every stage has a decision point and a resource statement.
- No invented market facts; estimates carry their basis.
- No unlabeled claims about the owner's own assets or circumstances; tools connected to the session are not evidence of what the owner uses.
- Options that depend on confidential information, unlicensed material, or a professional-conduct question are flagged. Every option blocked for confidential information has at least one variant that avoids the material; for licensing and professional-rule questions, a variant is offered where one exists.

## Known limitations

- Option screening is judgment, not measurement; it is a starting point for testing.
- Market and competitor details need research tools or later verification.
- Flags professional-conduct and licensing questions; does not answer them.
