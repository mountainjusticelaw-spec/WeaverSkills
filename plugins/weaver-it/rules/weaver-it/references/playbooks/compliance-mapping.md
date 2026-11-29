# Playbook: compliance mapping

Use when technical work must meet a framework or duty: SOC 2, ISO 27001, HIPAA, PCI DSS, privacy laws, or professional data-handling duties such as professional confidentiality obligations. It maps requirements to technical controls and evidence; it is not legal advice.

## Method

1. **Scope.** Which framework or obligation, which systems and data, which entity, and the audit or assessment date. Get the governing text or the auditor's control list from the owner; do not reconstruct requirements from memory.
2. **Map requirements to controls.** For each requirement: the technical or process control that meets it, the system it lives in, its owner, and the evidence that proves it (a configuration export, a log, a ticket, a policy, a dated screenshot).
3. **Find gaps by checking evidence**, not by asking whether a control exists. Mark each control met, partial, missing or not applicable, with the reason.
4. **Prioritize remediation** by risk and audit impact. Prefer controls that serve several frameworks at once: identity and MFA, logging, encryption, backups, access reviews, change management, vendor management, incident response.
5. **Make evidence continuous.** Automate collection where possible (configuration checks, access-review exports, CI records), so compliance follows from operations instead of a scramble before the audit.
6. **Hand legal questions to the owner.** What a law requires, notification duties and contract terms are the owner's to decide; flag them plainly.

## Deliverables

Control matrix (requirement, control, system, owner, evidence, status), gap list with remediation and effort, and an evidence-collection plan.

## Pitfalls

Treating a policy document as proof that a control operates; mapping from memory of a framework version; one-off evidence that goes stale; mixing legal conclusions into technical findings.

## Boundaries

Client-privileged material stays out of scope: collect evidence about systems, not privileged content. Statements to auditors, regulators or clients are the owner's to send.
