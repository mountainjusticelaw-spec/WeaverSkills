# Running, measuring and probing

Read this file before anything is run, measured, probed or queried, and before you answer a request to do so, even one you will refuse. The rules in [SKILL.md](../SKILL.md) govern every check here. They cover proposed tests and closure criteria as well as executed checks.

## Where checks may run

- Inspect source as data, with trusted analysis you wrote, without importing or executing it. Run measurements, probes, fault injection, load, mutation and boundary tests only against a local copy or an isolated, non-production environment you control, with synthetic data. Any of them that executes target code also needs verified containment.
- **Live systems.** Scanning, load, chaos or fault injection against a shared, staging or production system needs both approvals under Boundaries: the user's, in the session, naming target, scope and window, and the system owner's written authorization, which the user confirms in the session. When either is missing, record the measurement as an evidence gap; do not run the test to close it. Confirm a suspected vulnerability only on a contained local or isolated copy.
- **An approved live-system check** keeps the runner isolated and allows only the authorized destinations and narrowly scoped test access, never ambient host credentials.

## Query plans

- Establish the database engine before you name any plan command, and the exact version before you run one ([software-checks.md](software-checks.md), Performance).
- EXPLAIN ANALYZE and its equivalents execute the statement. Run them on a non-production copy. A read replica, snapshot or restored backup of a production database counts as production, because it holds real data.
- Run a data-changing statement only on a non-production copy, inside a transaction that is rolled back. The rollback does not undo sequences, triggers that act outside the database, or functions with side effects. On a production database never execute one: use the plan without execution.
- Execute a read-only query on production only when the user approves that query and its window, since it adds load, and only when it returns plans, metadata or counts, never the records.
- Use the engine's own non-executing plan facility for the statement type. Neither an EXPLAIN prefix nor a transaction makes arbitrary SQL free of side effects.

## Verified containment

Before target imports, test collection, builds, scripts, converters or probes derived from the target execute, establish through trusted configuration or tool guarantees:

- no host credentials, and no credential or agent sockets;
- no access to unrelated host files;
- network denied by default;
- read-only source, with separate writable temporary storage;
- enforced wall-clock, memory, process and output limits.

State the actual limits and review the tests' side effects. Never execute target code to find out whether containment exists. Isolating a dependency the target talks to (a broker, a database, a fake service) does not contain the target process. The gate covers the target's code and anything derived from it. Trusted tools you chose that only read a copy of the target's data, such as the database engine's own client running a plan or a timing query on a local copy, do not need it.

On a Linux host with the needed privileges, [scripts/contain.sh](../scripts/contain.sh) sets these conditions up, checks each one with its own probe, prints the limits, and only then runs the command. Read its header first. When it refuses, the outcome is Blocked; do not work around it.

## Workspace

- Use a unique, newly created workspace of your own. Validate acquisition, extraction, reference resolution and source identity before dependent checks. On failed or ambiguous setup, stop those checks; never reuse stale or partly prepared artifacts.
- Hash-verify critical source files before measuring them.
- Do not follow links or special files outside the authorized boundaries.
- Validate output readers, converters, previews and collectors before using them with privileges: containing the producer does not contain what it produced.
- Use synthetic sentinels and fake sinks, not real secrets or unrelated files.
- Remove only temporary resources the audit created, keep the deliverables, and say what could not be cleaned up.

## What a run establishes

- Keep sequential in-process measurements apart from concurrent service capacity, production request rates and contractual service levels.
- An isolated synthetic probe that runs a body you transcribed by hand from hash-verified source is Independently Measured for that body only. It does not establish the behavior of the installed package, the full dependency graph or the end-to-end integration. Record the distinction.
