I didn't run the review, because `mian` isn't a ref in this repository. `git rev-parse mian` fails with `fatal: ambiguous argument 'mian': unknown revision or path not in the working tree.` The review skill says to stop at this point if the starting ref is bad, before any review agents run, so I started neither the Standards review nor the Spec review.

You probably meant **`main`**. The only branches here are `main` and `feature/discount-codes` (the one checked out). If `main` is right, this is what the review would cover:

- `main` resolves to `1ed55356e35a3dad575e02954af9840dab72e65a`
- Commits on `main..HEAD`:
  - `9775099` Discount follow-ups (INV-12)
  - `4a6508e` Apply discount codes to subtotal (INV-12)
  - `4817b1c` Add discount code table (INV-12)
- `git diff --merge-base main`: 2 files changed, 29 insertions
  - `invoicer/discounts.py` (+25)
  - `invoicer/errors.py` (+4)
- Untracked files: none
- Uncommitted changes: none

Tell me "yes, `main`" or give the correct ref, and I'll run both reviews. The commits refer to INV-12, which I'll use as the spec.
