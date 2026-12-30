---
name: ga-discovery
description: >
  This skill should be used when drafting, responding to, or
  compelling discovery in a Georgia civil case. Triggers include
  "Georgia interrogatories", "interrogatories under O.C.G.A.
  § 9-11-33", "requests for production Georgia", "requests for
  admission deemed admitted", "RFA Georgia", "Georgia deposition",
  "discovery period", "discovery deadline Georgia", "motion to compel
  Georgia", "protective order Georgia", "subpoena Georgia". Covers the
  Georgia Civil Practice Act discovery framework (O.C.G.A. §§ 9-11-26
  to 9-11-37): the scope of discovery, the 50-interrogatory cap,
  requests for production, the requests-for-admission deemed-admitted
  trap, depositions, the 30-day response window (a defendant may take
  until 45 days after service of the summons and complaint), requests
  to non-parties under § 9-11-34(c), the six-month USCR 5 discovery
  period, protective orders, supplementation, motions to compel with
  expenses, and subpoenas.
metadata:
  version: "0.3.4"
---

# Georgia Discovery

> **NOT LEGAL ADVICE.** This skill helps draft and respond to
> discovery. Verify against the current Georgia Civil Practice Act,
> the Uniform Court Rules, and the assigned judge's standing orders
> before serving or filing.

Use this skill alongside `ga-statewide-format`, `ga-law-references`,
and (where applicable) `ga-first-30-days`. Georgia civil discovery
derives from the **Georgia Civil Practice Act, O.C.G.A. §§ 9-11-26
through 9-11-37**, with the discovery *period* set by the Uniform
Court Rules.

## Snapshot — Georgia discovery clock

| Trigger | Deadline / event | Authority |
|---|---|---|
| Discovery period | **6 months** from the filing of the answer | USCR 5 |
| Written-discovery responses | **30 days** after service of the requests | O.C.G.A. §§ 9-11-33(a)(2), 9-11-34(b)(2), 9-11-36(a)(2) |
| Defendant's responses | may take until **45 days** after service of the **summons and complaint** on that defendant; the later of the two dates governs (in terms for admissions; the firm's reading for interrogatories and production) | same sections |
| Extension / shortening of the discovery period | by stipulation or court order | USCR 5 |
| Pre-answer motion to dismiss | stays discovery until the ruling; the stay ends at once for a defendant who answers first; the discovery period and all discovery deadlines extend by the length of the stay; limited discovery is still allowed (below) | O.C.G.A. § 9-11-12(j)(1), (2), (4) (SB 68, 2025) |

> **WeaverSkills note (0.3.0, 2026-12-04).** Upstream said the 45 days
> apply to requests "served with the summons" and run from service of
> the requests. The statute text (`ga-law-references`, FindLaw snapshot
> current as of 2024-03-28) gives a defendant until 45 days after
> service of the summons and complaint, whenever the requests were
> served, and does not tie the 45 days to service of the requests.
> Example: complaint served March 2, requests served March 10 — the
> defendant's responses are due on the later of 30 days after March 10
> and 45 days after March 2, each rolled under § 1-3-1(d)(3).

> **Discovery stay, § 9-11-12(j) (2025 Code on Justia, read
> 2026-12-30).** "If a party files a motion to dismiss before filing an
> answer ... discovery shall be stayed until the ruling of the court on
> such motion." The court "shall decide the motion to dismiss within 90
> days following the conclusion of briefing"; if it has not, a party may
> move, for good cause, to terminate or modify the stay ((j)(1), (3)).
> Even during the stay, "limited discovery needed to respond to such
> defenses" (or to identify parties or establish jurisdiction) "shall be
> permitted" when the motion raises lack of personal jurisdiction, improper venue,
> insufficiency of service of process or failure to join a party
> (§ 9-11-12(b)(2), (3), (5), (7)), or when a party needs discovery to
> identify persons to join or substitute or to establish jurisdiction
> ((j)(4)). The stay does not limit § 9-11-23(f)(2) or the court's other
> powers to stay discovery ((j)(5)). A pre-answer motion also moves the
> answer date: 15 days after notice of a denial or postponement
> (§ 9-11-12(a)(2); `ga-deadlines` rule `answer-after-motion-ruling`).
> The 90-day period was held directory under the earlier text (*Hawkins
> v. Blair*, 334 Ga. App. 898 (2015), from Justia's annotation;
> Source-reported, not read).

> Frame day counts and the period start with cites; defer the exact
> calendar arithmetic (weekend / § 1-4-1 holiday roll-forward under
> O.C.G.A. § 1-3-1(d)(3)) to `ga-deadlines` / `case-calendar.py`.

## Scope of discovery — O.C.G.A. § 9-11-26(b)

Parties may obtain discovery of any matter, not privileged, that is
**relevant to the subject matter** of the action (O.C.G.A.
§ 9-11-26(b)). It need not be admissible if it appears reasonably
calculated to lead to admissible evidence. The scope governs every
device below.

- **Insurance agreements** are discoverable: their existence and
  contents, but disclosure does not make them admissible
  (§ 9-11-26(b)(2)).
- **Litigation financing agreements** (as defined in § 7-10-1) whose
  subject is or includes the action: a party may discover their
  existence and terms and conditions; against a non-party only when the
  agreement is for $25,000.00 or more in funding. Disclosure does not
  by itself make the information admissible, and "nothing in this
  subparagraph shall be construed to limit the admissibility of such
  information as evidence of a party's claim or defense" (§ 9-11-26(b)(2.1), added by SB 69,
  the "Georgia Courts Access and Consumer Protection Act", effective
  April 21, 2025). Under SB 69 § 5, as Justia's editor's note quotes it,
  the paragraph applies to proceedings commenced on or after that date
  and to contracts entered into on or after it (Source-reported: the
  note, not the act, was read). Whether a funder is a "nonparty" for a
  request served on a party is not addressed by the text (Open
  question).

## Interrogatories — O.C.G.A. § 9-11-33

Georgia **DOES allow written interrogatories**.

- **Cap: 50 interrogatories**, **including subparts** (O.C.G.A.
  § 9-11-33). Count each discrete subpart toward the limit; exceeding
  it requires leave of court.
- Service without leave: on the plaintiff after commencement; on any
  other party with or after service of the summons and complaint on
  that party (O.C.G.A. § 9-11-33(a)(1)). More than 50 needs leave of
  court on the showing that paragraph requires.
- Response due: **30 days** after service; a defendant may take until
  **45 days** after service of the summons and complaint
  (O.C.G.A. § 9-11-33(a)(2)).
- Form: each interrogatory answered separately and fully, under oath,
  with any objection stated in lieu of an answer.

```
INTERROGATORIES

Pursuant to O.C.G.A. § 9-11-33, [Defendant] requests that [Plaintiff]
answer the following Interrogatories separately and fully, in writing
and under oath, within the time allowed by law.

INTERROGATORY NO. 1: State the name, address, and telephone number of
each person with knowledge of the facts alleged in the Complaint.

ANSWER:
[Response]

INTERROGATORY NO. 2: [...]
```

## Requests for Production — O.C.G.A. § 9-11-34

- Reach documents, electronically stored information, and tangible
  things within a party's possession, custody, or control, and entry
  on land for inspection (O.C.G.A. § 9-11-34).
- Response due: **30 days** after service; a defendant may take until
  **45 days** after service of the summons and complaint
  (O.C.G.A. § 9-11-34(b)(2)).
- Each request must be responded to specifically; production or a
  stated objection per item.

## Requests for Admission — O.C.G.A. § 9-11-36

> ⚠ **The deemed-admitted trap.** Under O.C.G.A. § 9-11-36, a matter
> is **admitted** unless the party served answers or objects **within
> the response period** (30 days after service of the request; unless
> the court shortens the time, a defendant is not required to respond
> before 45 days after service of the summons and complaint).
> Silence or a late response can conclusively establish the
> requested facts for the case. This is the single most dangerous
> discovery device for an unrepresented party — calendar RFA
> deadlines first.

- Each request must be admitted, denied, or met with a statement of
  why the party cannot truthfully admit or deny.
- A party may move to **withdraw or amend** an admission under the
  standard in O.C.G.A. § 9-11-36(b), but relief is not automatic.

### Requests to non-parties — O.C.G.A. § 9-11-34(c)

Georgia lets a party serve a request for production on a **non-party**
without a subpoena (O.C.G.A. § 9-11-34(c)(1)):

- Serve a copy of the request on **all parties of record**.
- The non-party or any party may object as provided in § 9-11-34(b).
- A motion to compel against the non-party under § 9-11-37(a) requires
  a showing of **good cause**.
- On request, the requesting party must make reasonable efforts to make
  what is produced available to the other parties; a reasonable copying
  charge may be required.
- Medical providers and health care facilities: a copy of the request
  must also go to the person whose records are sought (or, if known,
  that person's counsel) by certified mail or statutory overnight
  delivery, return receipt requested (§ 9-11-34(c)(2)). The non-party,
  any party, or that person may object within 20 days of service of the
  request; after an objection the provider must not furnish the records
  until the court orders it. Read that paragraph in full before serving;
  HIPAA authorization and any other notice the provider requires are
  separate questions.

(WeaverSkills 0.3.0: upstream did not mention this device. Text
verified against the snapshot in `ga-law-references`.)

## Depositions — O.C.G.A. §§ 9-11-30, 9-11-31

- **Oral depositions** under O.C.G.A. § 9-11-30; **depositions on
  written questions** under O.C.G.A. § 9-11-31.
- Notice must state the time and place; a non-party deponent is
  compelled by subpoena (see below).
- An organization may be deposed through a designated representative
  on described matters (O.C.G.A. § 9-11-30(b)(6)).
- **Recording, from July 1, 2026.** HB 1208 (2026), Act 387, revised
  § 9-11-28(a) and § 9-11-30(b)(4). Unless the court orders otherwise,
  testimony at a deposition is recorded by a certified court reporter
  as defined in § 15-14-22 (formerly "by stenographic means"); sound or
  video recording may be added. Within Georgia a deposition is taken
  and conducted before a certified court reporter; the former
  alternative of a reporter "as otherwise provided by the rules of the
  Board of Court Reporting" was struck. A deposition by telephone or
  other remote electronic means still needs the parties' stipulation or
  a court order; the act now deems it taken in "this state" (formerly
  "the state") at the place where the deponent answers. Read from the
  enrolled act as passed (legis.ga.gov), not a consolidated Code text.

## Protective orders — O.C.G.A. § 9-11-26(c)

On motion and for good cause, the court may enter a protective order
to shield a party or person from annoyance, embarrassment,
oppression, or undue burden or expense — including orders that
discovery not be had, be had on specified terms, or be limited in
scope (O.C.G.A. § 9-11-26(c)). A motion for a protective order should
document a good-faith effort to resolve the dispute first.

## Supplementation — O.C.G.A. § 9-11-26(e)

A party is under a duty to **supplement** prior responses in the
circumstances set out in O.C.G.A. § 9-11-26(e) — including newly
identified witnesses and corrections of responses later learned to be
incorrect.

## Motion to compel and expenses — O.C.G.A. § 9-11-37

If a party fails to answer, answers evasively or incompletely, or
asserts unfounded objections, the requesting party may move to
**compel** under O.C.G.A. § 9-11-37(a). The motion should:

1. **Identify each deficient response** (which interrogatory / request
   for production / request for admission and why it is inadequate).
2. **Attach the requests and the responses** as exhibits.
3. **Document the effort to confer** in good faith to obtain the
   discovery without court action.
4. **Request specific relief** — an order compelling responses by a
   date certain and an award of the **reasonable expenses, including
   attorney's fees**, that O.C.G.A. § 9-11-37(a)(4) authorizes against
   the losing party absent substantial justification.

Stronger sanctions for disobeying a discovery order — including
striking pleadings, dismissal, or default — are available under
O.C.G.A. § 9-11-37(b).

## Subpoenas — O.C.G.A. § 24-13-23 and § 9-11-45

- Subpoenas to **non-parties** for testimony or documents issue under
  the Evidence Code, O.C.G.A. § 24-13-23, with the civil-discovery
  subpoena mechanics of O.C.G.A. § 9-11-45.
- A subpoena may command attendance at a deposition or trial and may
  require production of documents and tangible things.
- Serve a copy of any documents-only subpoena consistent with the
  notice requirements so opposing parties can object.

## Discovery in Magistrate Court

Magistrate Court (civil cap $15,000 for cases filed through December
31, 2026, $25,000 for cases filed on or after January 1, 2027,
§ 15-10-2(a)(5) as amended by HB 999 (2026)) has its own procedure
(O.C.G.A. §§ 15-10-40 to 15-10-53), and pretrial discovery there is
governed by **Uniform Magistrate Court Rule 40**:

- Discovery under §§ 9-11-26 to 9-11-37 "is not favored", but the
  court may entertain it on a **joint request of all parties**, and
  may allow it to preserve testimony, obtain evidence from out of
  state, minimize expense and similar purposes.
- "No party or attorney may file any discovery request pursuant to
  OCGA §§ 9-11-26 through 9-11-37 **without permission of the court**;
  any such filing shall be a **nullity**." Ask for permission first;
  do not serve interrogatories, requests for production or requests
  for admission in magistrate court on the State/Superior Court
  schedule above.
- Where discovery is allowed, the magistrate may decline to rule on a
  § 9-11-37 motion, which can then be renewed on de novo appeal.

The full §§ 9-11-26 to 9-11-37 framework above is the State /
Superior Court regime. Post-judgment discovery is different: § 9-11-69
discovery in aid of execution is available in magistrate court
notwithstanding § 15-10-42 (§ 15-10-50(g)), alongside the statutory
post-judgment interrogatories of § 15-10-50 (see `ga-post-judgment`).
Simplified procedure does not mean relaxed evidence: the rules of
evidence apply at the magistrate trial (see `ga-magistrate`).

## Composition

- For format baseline: `ga-statewide-format`
- For deadline arithmetic (period start, response windows):
  `ga-deadlines`
- For drafting the motion to compel: `ga-draft-motion`
- For the supporting affidavit / declaration: `ga-draft-declaration`
- For the usual debt forum and the simplified Magistrate procedure:
  `ga-state-court`, `ga-magistrate`
- For consumer-debt RFP / RFA / interrogatory banks and the
  business-records (O.C.G.A. § 24-8-803(6)) foundation fight:
  `ga-consumer-debt`
- For verifying citations before serving or filing: `ga-fact-check`

## References

> **WeaverSkills note.** Upstream did not ship the `references/` files listed below for this skill (checked at codearranger/claude-legal `ff9c340`); only paths that exist in this package can be read. Do not say you consulted a missing file. Use `../ga-law-references/references/` for statute and rule text.


- `references/interrogatory-templates.md` — Georgia interrogatory
  sets (50-cap aware) and answer/objection forms
- `references/rfp-rfa-templates.md` — requests for production and
  requests for admission, with deemed-admitted warnings
- `references/motion-to-compel.md` — § 9-11-37 motion-to-compel
  scaffold with the expenses request
