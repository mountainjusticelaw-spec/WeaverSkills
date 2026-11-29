# Playbook: due diligence and build versus buy

Use for technology choices, vendor selection, build versus buy, and technical due diligence on a product, codebase or company.

## Method

1. **Frame the decision.** The problem, the users, must-have requirements, constraints (budget, timeline, skills, compliance, data residency), and what would make each option fail. Include doing nothing and using what already exists.
2. **Shortlist credibly.** Two to four real options from primary sources (vendor documentation, pricing pages, repositories, status pages). Label every price and version claim with its source and date, and as unverified when it cannot be checked.
3. **Evaluate every option on the same axes:** fit to requirements; total cost of ownership over three years (licences, hosting, integration, people, exit); security and privacy posture (SSO, MFA, audit logs, certifications such as SOC 2 or ISO 27001 with report dates, data handling); reliability (SLA, incident history); lock-in and exit path (export formats, contract terms); vendor health and roadmap; reversibility.
4. **Prove the risky parts.** A time-boxed spike or trial against the hardest requirement, with pass criteria set in advance.
5. **Technical due diligence on a codebase or company.** Sample architecture and code quality; test coverage and CI health; dependency and licence exposure; security findings; infrastructure and cost; operational maturity (on-call, incidents, backups); key-person risk. Check claims against evidence and label each by how it was verified.
6. **Recommend one option** with the reasoning, the main risk and its mitigation, and the trigger that would change the decision.

## Deliverables

Decision memo with a comparison table (each option's cost, failure modes, security and reversibility in its own row), evidence list with sources and verification status, spike results, and the recommendation.

## Pitfalls

Comparing features alone; ignoring integration and exit cost; trusting marketing claims or expired certifications; choosing by popularity or novelty instead of the simplest option that survives the projected volume; leaving out the option of keeping things as they are.

## Boundaries

Trials that bill, sign-ups with company data and contact with vendors need approval; contract terms go to the owner for legal review.
