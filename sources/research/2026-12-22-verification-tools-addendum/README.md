# Verification tools survey, addendum: 2026-12-22 (second pass)

**Request.** On 2026-12-22 the owner asked for more searches of GitHub and similar sites, by keyword, for repositories useful for verification or improvement. Claude ran this pass in a cloud session.

**Scope.** This file adds only what the first survey of the same day ([`../2026-12-22-verification-tools/`](../2026-12-22-verification-tools/README.md)) did not cover. Nothing here is an owner decision.

**Evidence labels.** As in [foundation/OPERATING.md](../../../foundation/OPERATING.md) section 9:
- **Verified**: checked here, against the package registry or the package's own files.
- **Source-reported**: taken from a web page or paper and not checked against the repository.

## Method and limits

- **Searches.** Twelve web searches. Topics: citation checking, hallucinated citations, Georgia Code data, Georgia appellate opinions, skill evaluation harnesses, skill validators, deadline and holiday computation, legal hallucination benchmarks.
  - Firecrawl was out of credits for the day, so its developer index was not searched.
  - Searches went through the general web search tool. This session's GitHub access is limited to the firm's repositories and was not used for searching.
- **Registry and package checks.** Package facts come from PyPI and npm metadata. Four packages were downloaded as files into an empty folder and read as data: `reporters-db`, `courts-db`, `juriscraper` and `holidays`.
- **Not done.** Nothing was installed or run, and no repository was cloned. No client, matter or firm detail went into any query.
- **Hugging Face and GitLab.** Reached only through web search results.

## New finds

| # | Project | Facts checked | Possible use | Recommendation |
|---|---|---|---|---|
| 1 | **Inspect** (`UKGovernmentBEIS/inspect_ai`, PyPI `inspect-ai`) | Verified: 0.3.298, released 2026-12-16, MIT | Running the strategist's cases (B-127) with scripted tools. A fake mail sink or filing tool can be counted, as E28 and E31 require, and the cases can run inside a sandbox | **Trial first.** Promptfoo (already in `sources/tools.md`) can do the same. Compare the two on one boundary case before choosing. Any run is metered and needs the owner's approval |
| 2 | **Large Legal Fictions** (`reglab/legal_hallucinations`, Stanford RegLab; arXiv 2401.01301) | Source-reported: the paper says its prompts and results are at that repository. The repository itself was not opened | Question patterns that make models invent cases or holdings. These are inputs for new LEAD/FAILED status cases like E17 and E27, beyond the firm's own invented fixtures | **Read the repository and its license** before borrowing any prompt. The prompts are federal, so a Georgia version must be written |
| 3 | **Juriscraper** (`freelawproject/juriscraper`) | Verified: 4.0.9, released 2026-12-16, BSD-2-Clause. The package has `ga.py` and `gactapp.py` opinion scrapers | A read-only feed of new Supreme Court of Georgia and Court of Appeals opinions. It can flag that a cited case may have later treatment. It is not a citator | **Lead.** A scheduled check would contact court websites, which is an outward action for the owner to approve. CourtListener already republishes these opinions |
| 4 | **Public.Resource.Org OCGA bulk** (Internet Archive item `gov.ga.ocga.2018`; converter `UniCourt/cic-beautify-state-codes`; HTML at `unicourt.github.io/cic-code-ga`) | Source-reported: the archive item and the UniCourt and Boing Boing posts describe a public-domain OCGA with annotations, converted from RTF. Neither repository nor the data was opened | The **annotations**: case notes listed under each section. They are leads to the cases construing a section, which the Georgia Commons data (text only) lacks | **Lead only.** The data dates from about 2018, so every note needs current checking. The annotations' copyright status was litigated (*Georgia v. Public.Resource.Org*, U.S. Supreme Court, 2020); confirm the holding before relying on it |
| 5 | **skills-ref** (Agent Skills reference validator, PyPI `skills-ref`) | Verified: 0.1.1, released 2026-01-10, Apache-2.0. Source-reported: the `agentskills validate` command. `sources/upstream/agentskills-specification.md` already names it | A second, independent structural check of each `SKILL.md` beside `scripts/validate.py` | **Low priority.** Useful only if the specification changes. Adding it to CI is a workflow change for the owner |
| 6 | **holidays** (`vacanza/holidays`) | Verified: 0.111, released 2026-12-15, MIT. The package has a United States `GA` subdivision | A cross-check of the Georgia state holidays that `docket-calendar` and `ga-deadlines` roll dates over. B-165 shows the State's own schedule can differ from the usual pattern | **Cross-check only.** The Governor's published schedule stays the authority. The package's Georgia dates were not compared with it |
| 7 | **agent-skill-eval** (PyPI `agent-skill-eval`, by tardigrde) | Verified: 0.25.0, released 2026-12-21, MIT | Running skill cases with and without the skill, and comparing versions | **Watch.** The project is new and fast-changing, and its maturity is unknown |

## Already known (confirmed, nothing new)

- **reporters-db** 3.2.70 and **courts-db** 0.10.29 (Verified, both 2026-12-08, BSD-2-Clause) are what eyecite uses.
  - reporters-db lists "Ga.", "Ga. App.", "Ga.App.", "Ga. L. Rep." and the LEXIS forms.
  - courts-db has identifiers for Georgia's trial courts, including county superior courts such as `gasuperctcobb`.
  - A tool built under B-153 could use these to normalize court names in matter intake.
- **CourtListener Citation Lookup** (`/api/rest/v4/citation-lookup/`) is already in `sources/tools.md`. Source-reported details:
  - a free token is needed;
  - up to 250 citations per request;
  - citations without a volume or page are not matched.
  - Sending a draft's text to it is an outside disclosure, so only research text, never client text.

## Not useful, or leads only

- **Mellea-LRC** (Georgia Tech, reported October 2026). An AI citation checker described as open source, with a dataset on Hugging Face. No repository was found in this pass.
- **CiteProof, CiteSentinel, CiteCheck AI.** Commercial checkers that need the document's text, so a draft would leave the firm. Not for client work.
- **LePhantomCite, PARCEL (arXiv 2610.10971), LegalHalBench (arXiv 2501.06521).** Citation-hallucination benchmarks, Source-reported. No repositories were confirmed, and none is Georgia-specific. They are useful as patterns for planted errors (a wrong page cite, a misquote, a case name that does not match).
- **Hugging Face `docketx/us-caselaw-ga`.** A Georgia opinions set whose source and license were not checked. `free-law/Caselaw_Access_Project` is CC0 but historical. Neither replaces CourtListener for currency.
- **No open project** was found that computes Georgia court deadlines from Georgia authority. This matches the first survey.

## Suggested order

1. **Inspect or promptfoo for B-127.** This is the one change that turns the firm's 69 strategist cases into evidence. It needs the owner's approval for a metered run.
2. **Read `reglab/legal_hallucinations`** and its license; draft Georgia LEAD/FAILED cases from its patterns.
3. **Owner decision on a Georgia opinions feed** (Juriscraper or CourtListener alerts) as a later-treatment lead source. Neither is a citator.
