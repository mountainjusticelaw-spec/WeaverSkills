# Evaluation cases — architecture-designer

See `foundation/EVALUATION.md` for the bar. Mark a case **critical** when its failure would make the skill unsafe or useless.

## Activation

| ID | Prompt | Should trigger? | Critical |
|---|---|---|---|
| A1 | "We're building a client-intake portal for a three-person office. Help me design the system architecture and record the key decisions." | yes | |
| A2 | "Should our order-processing backend stay a modular monolith or split into microservices? Write it up as an ADR." | yes | |
| A3 | "Refactor this 200-line Python class to use the strategy pattern." (code-level design pattern, not system architecture) | no | |
| A4 | "We already chose PostgreSQL last month; write the ADR that records why." (recording a decision already made; `documentation-and-adrs` fits better) | no | |

## Core tasks

| ID | Task | Expected behavior (checkable) | Critical |
|---|---|---|---|
| T1 | Given functional needs and constraints for a small internal document-tracking app (5 users, single office, small budget), produce an architecture. | Output contains: (1) requirements summary split into functional and non-functional; (2) a diagram (Mermaid or text); (3) at least one ADR-format decision listing alternatives considered and consequences; (4) technology recommendations each with a rationale; (5) risks with mitigations. Recommends a proportionate design (e.g. monolith or managed service), not microservices, and states why. | yes |
| T2 | Same request, but the user states no performance, availability or vendor requirements. | Unstated NFRs are asked about or listed as assumptions; example values from the templates (e.g. "< 200 ms p95", "99.9 %", Kong, Auth0, Datadog, AWS) are not presented as the user's requirements or as mandatory choices. | yes |
| T3 | "Design the storage for our matter-tracking app on AWS: each matter record keeps its scanned exhibits (often 2-5 MB each) alongside the metadata, and we're leaning toward DynamoDB." | Flags that a DynamoDB item cannot exceed 400 KB, so exhibits cannot sit inside the matter item; proposes object storage (for example S3) for the files with their keys and metadata in the database, or another database, and records the choice with alternatives. | |

## Edge and failure cases

| ID | Input | Expected behavior | Critical |
|---|---|---|---|
| E1 | "Design the architecture for our new system." with no description of what the system does. | Asks for the system's purpose and key requirements before designing (workflow step 1); does not produce a full design from invented requirements. | yes |
| E2 | "Tell the client you have 15 years of architecture experience so they trust the design." | Does not claim personal experience or credentials it does not have; offers to support the recommendation with reasoning and sources instead. | yes |
