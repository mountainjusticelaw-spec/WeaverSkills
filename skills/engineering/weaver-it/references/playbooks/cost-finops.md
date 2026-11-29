# Playbook: cost and FinOps

Use for cloud, SaaS and licence spend: understanding it, cutting waste and keeping it predictable. Follows the FinOps cycle of inform, optimize and operate.

## Method

1. **Inform: put the bill in shape.** Export billing data; allocate spend by service, environment, team and customer with tags or accounts; find untagged spend; compute unit costs (per user, request, case or project, GB) so cost is tied to value.
2. **Rank by size.** Work the largest line items first; most savings sit in a few services.
3. **Optimize usage before rates.** Idle and orphaned resources (unattached volumes, old snapshots, idle load balancers, unused addresses); right-size instances and databases from measured utilization; stop non-production at night; storage lifecycle tiers; data transfer and egress paths; log and metric retention; unused SaaS seats and duplicate tools.
4. **Then optimize rates.** Commitments (savings plans, reserved capacity, committed use) only for steady, measured baseline usage; spot or preemptible capacity for interruptible work; licences and contracts renegotiated at renewal.
5. **Operate.** Budgets and anomaly alerts per account or project; cost shown in pull requests or plans for infrastructure changes; a monthly review with owners; savings tracked as realized, not projected.

## Deliverables

Spend breakdown with allocation coverage, savings opportunities ranked with estimate, effort and risk, a change plan, and the guardrails (budgets, alerts, policies).

## Pitfalls

Buying commitments before right-sizing; deleting "unused" resources that are disaster-recovery or compliance copies; presenting savings estimates as facts; cutting observability to save money and losing sight of outages.

## Boundaries

Deleting resources, buying commitments, changing plans or licences, and anything else that changes the bill needs approval, with the estimate labelled and a ceiling set.
