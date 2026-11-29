# 0007 — Refresh the supervised Evidence Ingest installation to 0.3.1

- **Status:** accepted. The copy into ChatGPT Work is not done.
- **Date:** 2026-11-04
- **Decided by:** owner, in this repository's working conversation, replying "Approve" to the bounded action quoted below.
- **Engagement:** firm-wide

## Context

[Decision 0006](0006-evidence-ingest-supervised-installation.md) authorized both packages in ChatGPT Work personal skills for supervised internal use and recorded the installed copies as 0.2.0 from `main` `0f249e539273e2a2b5ae86d1769977bfa7f773bd`. PR #13 then merged 0.3.1 into `main` at `f4d47d5ff7b5c9e8fa2ef6b42a4d76ae8fd3dc6b`. PR #16 recorded that fact at `6e173f87e4783bf799c7fb58a91f69cb1f07f93a`. The skill trees at those two commits are the same. The installed copies were still 0.2.0 (B-054).

0.3.1 stops treating an unknown image count as complete coverage, reports a Bates number found only in the OCR supplement, and blocks that number until the page image is confirmed. A disagreement between the primary text and the supplement stays ambiguous. The post-merge Actions run `41961263064` on `f4d47d5` passed `validate`, `packages`, and `packages-ocr`. The packages remain structurally checked, not evaluated (B-050).

## Decision

1. The owner approved this action and no other: replace the two ChatGPT Work personal skills, `evidence-ingest` and `evidence-ingest-legal`, with the copies on `main` at `6e173f87e4783bf799c7fb58a91f69cb1f07f93a`, then confirm the installed files match that revision. The owner's reply was the single word "Approve".
2. The limits in decision 0006 stay in force. Supervised internal use stays the limit. The installation is not autonomous deployment. Evidence Ingest does not make legal judgments. Handwriting, low-confidence OCR, compound documents, and legally consequential facts still need human visual review. Status stays `structurally-checked`. This approval does not close B-050.
3. Reversal is reinstalling both packages from `main` `0f249e539273e2a2b5ae86d1769977bfa7f773bd` (0.2.0).
4. The approving session did not perform the copy. It has no ChatGPT Work personal-skill directory and did not observe discovery there. B-054 stays open until a session in that environment replaces both folders and the installed bytes match the hashes below.

## Alternatives considered

- Waiting for the independent evaluation (B-050) before refreshing. Not chosen: the office is already running 0.2.0 under decision 0006, and 0.2.0 still has the accounting behavior 0.3.1 corrects.
- Treating "Approve" as permission to promote either package to `evaluated` or `installed` on the status ladder. Not chosen: discovery in ChatGPT Work has not been confirmed for 0.3.1, and B-050 is open.

## Consequences

- A session that can write ChatGPT Work personal skills copies each package flat, per [skills/LOADING.md](../skills/LOADING.md): the folder name is the skill name, with no category layer. Both `SKILL.md` files at this revision have only `name` and `description` in frontmatter.
- After the copy, that session checks the installed bytes against the hashes below, confirms both names are discoverable, and only then updates `installed_in`, `STATUS.md`, and `skills/VERIFICATION.md` from 0.2.0 to 0.3.1 at `6e173f8`.
- Reviews recorded against 0.2.0 extractions have to be re-recorded. The catalog already states that reviews bind to the exact extraction and location.

## Evidence

Target commit `6e173f87e4783bf799c7fb58a91f69cb1f07f93a`. Git tree ids at that commit:

- `skills/research/evidence-ingest` `5c247744706b8296843b79f460bccf6a75f9d8f0`
- `skills/research/evidence-ingest-legal` `6a3123fca2cfd31ab03ca8bfe2f0759faae80e34`

SHA-256 of each file's bytes, paths relative to the installed skill folder. Computed in this session with `git show` of that commit piped to SHA-256.

`evidence-ingest`:

```
a9944617a4b48d326e91ef006a87ca282c90940ecc3ede933b9b60a3fbcb0199  SKILL.md
97fdd3f222b674e7b032d0dc7bf718eae441af487da7355d7ac3b2fec874b1ed  THIRD_PARTY_NOTICES.md
fcfab3630ecf395ba4578922a366cc008f7eb8600509ac921b6ffa75f41e3475  evals/cases.md
bdcca5dc0099854d361a3d77e7381fba3e48efa3e0e1acab2488f300ed77d332  evals/fixtures/geometry.pdf
25e37f46b054696691362b4bee0a9b6aae830ce8282dfe5b593211436eb4dfa5  evals/fixtures/geometry_expected.json
87ef225020244021f2a4f84773fa3b24dd6fd6e4d91799a869649773a74b59ab  evals/fixtures/make_fixtures.py
74279238d407bf4bda99bf464856b03ccc7de4df95cd7dd002c66d496ec27627  evals/fixtures/memo_v1.pdf
fc45d67d75397170cc79a93eccd2c347058eca501bc0c02f8dcbaf71e1cfe278  evals/fixtures/memo_v2.pdf
d768c97e4a11230f2166070483439c3e9fa23a14ef13b03b5569236756d5ed6e  evals/fixtures/mixed_scan.pdf
07d1b6f4f3dc8423736bfcc0f549b7ab01a24b259fef40c192b687de0a383d1c  evals/fixtures/sample_assertions.json
c180b337299dbe200faf20ef260cb0db7d7c8e0b953d73dfe4a72968817883f1  evals/fixtures/stamp_scan.pdf
48787277f91ab136e77ed4294aa72e50756d63f413f42286bd432411602eb5e9  evals/results.md
165608abeaaa483b68a13a09198eda76c9e51d4973b8a9e004dedcfd1fcc14e9  evals/results/2026-10-31-walkthrough/check-report.md
42c7f430913b7b1cfc12c29d8e657003619907738c226d6d393821750b5742f8  evals/results/2026-10-31-walkthrough/check.json
e416fa7c8a89c6b919da5d27fdd4e62ed14902c71222ce6734846966e7db3942  evals/results/2026-10-31-walkthrough/mixed-extraction.json
3b2bc6781ed65bbe6821aaadc5d588acf7f0a1865776001362869d599d9f470d  evals/results/2026-10-31-walkthrough/mixed-ocr-off-extraction.json
bb917a961421fc69f3ebcb680e0b7488784141195300a827c1e562ebf2402467  evals/results/2026-10-31-walkthrough/transcript.txt
1bba0e726391d92c258ed9f40f13b67197b2344cbe9f8c7dacd905b6e8e3f51a  references/gap-and-design.md
3c8dcda9179a2eecc87d34f36ea622af8bd0253c323772bbfc8a53a63ba3a371  references/record-formats.md
b136772b721428912d73ea0da3ca723bc950699f23f74bc7ea5024709c2d05fb  scripts/evidence_ingest.py
0c7f85ebb17c501fd1ab74bf90caac2becd98a84856f27c9d09ab547064ac68d  scripts/requirements.txt
c60f53ea1d01cfa1a4a246597727f999c5e6321a94d21779d04b3146fa8a4316  tests/mutation_check.py
ff60c60a4f6a7b5eb2d17106bd054be6c058811031491a51db27be37d49bfd94  tests/test_evidence_ingest.py
```

`evidence-ingest-legal`:

```
117e452acc1da462fe74e3213040a066363f6f5c45169b8574b49fd85bd4721f  SKILL.md
23eebd981751dfbba78398275b76292bca63c3c298fc800522232f0a6178fe8f  evals/cases.md
1d4bfd557ac483648c78e235f33e00890942a3185b4bf89a4e323cb1c54783f5  evals/results.md
20399ac4ce8a16463b02bfbc5b878bb440cd3a2d71296d641375345977a1f5c1  evals/results/2026-10-31-walkthrough/gate.json
11ad1e6334ff24e3cbfa420c0cb9fe5c76126fc6b3ab4fa8bedc9905976f5ab0  evals/results/2026-10-31-walkthrough/gate.md
d55868e2f2304e32f5c3fd06a948dff84a68731d92f22f96e8d4c879fe8148ef  scripts/legal_gate.py
0660b9ec8fd88dd244a486868769976118c23d2b61e3511b945b60d6291220ea  tests/test_legal_gate.py
```
