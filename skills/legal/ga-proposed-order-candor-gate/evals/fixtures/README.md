# Fixtures

Everything here is invented. No client, matter or privileged material was used, and none belongs here.

- `synthetic_proposed_order.txt` is an order with deliberate defects: a case that does not exist, a real-looking case cited for the opposite of its holding, an altered quotation, an unmarked physical-precedent cite, an unattributed quotation, a record cite past the end of the record, a statute from a mirror, and a statute with no ledger entry.
- `synthetic_clean_order.txt` is a short order with nothing wrong, used to show `ATTORNEY_REVIEW_READY` and its caveats.
- `sources/` holds invented opinion text for the authorities in those orders, with star-page markers.
- `sources.json` maps authority keys to those files, with tier and scope.
- `synthetic_ledger_defective.json` and `synthetic_ledger_clean.json` are ledgers for the two orders, bound to each order's sha256.
- `record_index.json` says how long the invented record is, so out-of-range record cites can be caught.

Reporter volumes start at 900 so the invented citations cannot collide with a real reporter volume. Names, dockets and facts are made up. If a name happens to match a real person or case, the match is a coincidence and should be changed.

If you edit either order, its sha256 changes and the ledger will report `LEDGER_STALE`. Re-run the extractor and copy the new `source_sha256` into the matching ledger. The tests will tell you when this is needed.
