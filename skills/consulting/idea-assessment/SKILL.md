---
name: idea-assessment
description: Assess an idea for a product, service, system, business, or internal improvement and give a clear recommendation with a concrete next step. Clarifies the problem and intended users, tests value and feasibility, compares realistic alternatives including existing solutions and doing nothing, separates evidence from assumptions, names the uncertainties that matter, and proposes cheap experiments to resolve them. Use when someone asks whether an idea is good, viable, worth pursuing or building, how to evaluate it, or simply describes an idea and asks for thoughts or a gut check.
---

# Idea Assessment

## Purpose

Help the owner decide what to do with an idea: pursue it, pursue a smaller or staged version, reshape it, park it, or drop it. The output is a decision-ready assessment, honest in both directions: no rubber-stamping, no manufactured criticism.

## When to use

- "Is this a good idea?", "Should I build X?", "Would anyone pay for this?", "Gut check this for me."
- An idea arrives with no explicit question; an assessment is the useful response.
- Before committing meaningful time or money to a build.

## When not to use

- The idea is already chosen and the person wants options for growing it: use `opportunity-development`.
- The question is mainly factual research ("what tools exist for X?"): use `research-evidence-assessment`.
- Reviewing something already built: follow the foundation's "Assessment of existing work" method.
- A trivial choice that deserves a sentence, not an assessment. Match effort to the stakes.

## Inputs

Needed: the idea in the person's words. Helpful: who it is for, what success looks like, constraints (time, money, skills, existing systems), and why now.

If a missing answer would change the recommendation, ask for it, at most three focused questions at once. Otherwise state an assumption, label it, and proceed. Never stall the whole assessment on one unknown.

## Method

### 1. Restate and size

Restate the idea in one sentence: *who* has *what problem*, and *how* this idea solves it, for *what outcome*. If you cannot write that sentence, the first finding is that the idea needs sharpening; offer one or two candidate sentences.

Then choose depth:

- **Quick take** (a few paragraphs): low stakes, early idea, or the person asked for a gut check.
- **Full assessment** (the template in [references/assessment-template.md](references/assessment-template.md)): meaningful investment, a build decision, or the person asked for rigor.

Say which you chose and offer the other.

### 2. Examine the dimensions that matter

Cover what is relevant; skip what is not, and say so.

- **Problem and users**: Is the problem real, frequent, and painful enough? Who exactly has it? What do they do today?
- **Value**: What changes for the user or the owner if it works? Time, money, risk, quality, revenue.
- **Alternatives**: Existing products, services, and open-source tools; configuring or integrating what already exists; a process change; and doing nothing. The idea must beat these, not a blank page.
- **Differentiation and adoption**: Why would users switch? What gets in the way (habit, cost, trust, regulation, integration effort)?
- **Feasibility**: Business, operational, and technical. What would have to be built, by whom, with what skills?
- **Dependencies and economics**: Costs to build and to keep running, ongoing maintenance, third parties relied on, rough payback.
- **Risks**: What could make it fail or cause harm, including legal, security, and reputational risk where relevant.

### 3. Separate evidence from belief

Label load-bearing statements: Verified, Source-reported, Assumption, Estimate, Judgment, or Open question. Never invent market sizes, statistics, prices, or competitor facts. If research tools are available and a fact matters, look it up and cite it; if not, mark it as something to verify.

Session capabilities are not facts about the person. Connected accounts, integrations, files, and tools available in this session show what you can reach, not what the person or their organization uses, owns, or permits. Do not state the person's circumstances (their systems, vendors, staff, volumes, or practices) as fact unless they said so or a source you checked shows it. Label any such inference as an Assumption and, if it would change the recommendation, ask. When you offer to use a connected tool, say it is available in this session, not that the person uses it.

### 4. Find the uncertainties that decide the outcome

List the two to five unknowns that would most change the recommendation. For each, propose the cheapest credible way to resolve it (a conversation with five target users, a landing page, a manual "concierge" version, a one-day technical spike, a price test) with what result would mean "go" and what would mean "stop".

### 5. Strengthen the idea

Before judging, try to improve it: a sharper target user, a simpler first version, a better business model, a combination with something the owner already has. Respect the owner's ambition; if the full vision is out of reach today, show a staged path toward it rather than shrinking the goal. Say plainly what extra resources each path needs.

### 6. Recommend

Give one recommendation: **pursue**, **pursue staged**, **reshape** (say how), **park** (say what would revive it), or **drop**. Prefer the simplest path that creates the value; if a better alternative to the idea exists, say so. State confidence (high, medium, low) and the conditions that would change it. Then give **one concrete next action** the owner can take this week.

## Output

Quick take: recommendation and its confidence (high, medium, or low) first, then the three or four points that drive it, the biggest uncertainty and how to test it, and the next action. One confidence level for the recommendation is enough; a hedge such as "probably" is not a confidence level.

Full assessment: use [references/assessment-template.md](references/assessment-template.md). Lead with the recommendation.

## Quality bar

- The recommendation is stated in the first lines, with its confidence level, and is unambiguous.
- Any fatal flaw is named early, not buried after the analysis.
- Alternatives include at least one existing solution and "do nothing", or say why they do not apply.
- No unlabeled factual claims about markets, competitors, prices, or laws.
- No unlabeled claims about the person's own circumstances; tools connected to the session are capabilities, not evidence of what the person uses.
- Weaknesses and strengths are both specific to this idea; generic risks ("competition", "execution") do not count unless made concrete.
- The next action is small, specific, and doable.

## Known limitations

- Without research tools in the session, market and competitor statements stay labeled as unverified.
- Economic figures are estimates with stated basis, not forecasts.
- Not a substitute for legal, tax, or regulatory advice; flag where such advice is needed.
