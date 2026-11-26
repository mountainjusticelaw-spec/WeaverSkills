# Weaver IT Reference Kernel Remediation Candidate

Offline synthetic reference only. Not a production security boundary.

## Changes addressing prior P0 findings

- **WIR-001 / WIR-002**: Shared Budget instance required by run_wave; reserve() called before each dispatch. Fresh Budget cannot reset a run.
- **WIR-004 / WIR-005**: Approvals bound to canonical SHA-256 digest of payload; approval_id tracked for single-use.
- **WIR-003**: Absolute monotonic deadline; late results rejected after await.
- **WIR-009**: _record checks cardinality before set construction.

## Limitations

Still offline. No durable state, process isolation, trusted identity authority, or concurrent atomicity beyond the single-process reference. Production acceptance not claimed.

## Negative controls

Original v0.1.0 defects remain reproducible on the prior release. This candidate must be independently re-probed.
