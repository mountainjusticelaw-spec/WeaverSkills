# Playbook: cloud infrastructure and delivery

Use for infrastructure as code, containers and orchestration, CI/CD pipelines, environments and cloud architecture on AWS, Azure or GCP.

## Method

1. **Map what exists before designing.** Accounts or subscriptions, environments, networks, identities, state backends, pipelines, deploy paths and who can change each. Read the IaC and pipeline files; compare with live state read-only where the host allows. Record drift.
2. **Declare everything.** Infrastructure as code (Terraform or OpenTofu, Bicep, CloudFormation, Pulumi) with remote, locked, encrypted state; one state per environment and blast radius. Pin provider and module versions. Import manual changes instead of leaving them undeclared: no setting the system depends on lives only in a console. Keep environments alike in configuration, and test at production volume.
3. **Plan before apply.** Every change produces a reviewed plan (`terraform plan`, change sets, what-if). Read it for replacements and deletions; a replace on a database, volume or load balancer is a stop-and-ask.
4. **Pipelines are the only path to production.** Build once and promote the same immutable artifact (image digest, package hash) through environments. Stages: lint, unit tests, build, security scans (dependencies, leaked secrets, IaC policy, container image), integration tests, deploy to staging, smoke tests, gated production. Protected branches, required reviews and checks, and short-lived federated credentials (OIDC) instead of long-lived keys.
5. **Containers and orchestration.** Minimal pinned base images; non-root users; read-only filesystems where possible; resource requests and limits; liveness and readiness probes; secrets from a secret manager, never baked into images; network policies; signed images where supported.
6. **Release safely.** Choose rolling, blue-green or canary by risk; define the health signal and the automatic rollback trigger before release, and do not ship a change that breaks the agreed performance budget or risk threshold; a release that fails its health checks or overruns its agreed time limit rolls back by that pre-agreed trigger, configured in the deployment controller, not by a decision made mid-incident (a rollback you run yourself still needs approval naming it); keep the previous version deployable. Database changes follow the data playbook's expand and contract.
7. **Measure delivery.** Use DORA's five delivery metrics (deployment frequency, change lead time, change fail rate, failed deployment recovery time, deployment rework rate) to find the real bottleneck before adding tools.

## Deliverables

Architecture or change diagram, IaC diff and reviewed plan output, pipeline definition, release and rollback plan with health checks, and the manual steps removed or remaining.

## Pitfalls

State files holding secrets in plain text; one giant state; `latest` tags; CI keys that never rotate; skipping plan review; environments that differ in ways nobody wrote down.

## Boundaries

Apply, deploy, change shared state (`import`, `state mv`, `state rm`, `state push`, `state replace-provider`, `init -migrate-state`, `force-unlock` or the tool's equivalent), change identity and access, open network paths and create billable resources only after approval naming target and environment, with a cost estimate for new resources. A cloud test stack that bills is spending: estimate it and ask for a ceiling first. Before any plan, identify the execution mode, the state backend and its lock scope, the provider credentials and targets, and any external programs (external data sources, provisioners). Remote state does not imply remote execution: a remote plan uploads the configuration and runs in the shared workspace (an HCP Terraform plan-only run does not lock it), while a local plan against shared state takes that state's lock only where the backend as initialized (settings passed with `-backend-config` included) supports locking and has it enabled (on S3, `use_lockfile` or a `dynamodb_table`); otherwise say it runs unlocked, which still needs approval. A non-production backend does not make provider calls non-production. A plan needs no approval only when it runs locally against state that is neither shared nor production, its providers point only at non-production targets, and it sends nothing outside; otherwise propose it with those effects and ask. Never use `-lock=false` to avoid asking. Drafts and local test environments that bill nothing need no approval.
