# Research inputs supplied 2026-10-31

Supplied by the owner with the brief "WeaverSkills — implement researched skills". Kept unchanged as received. **These are candidate material, not adopted requirements.** Where they disagree with the foundation, the foundation governs. ChatGPT read these attachments before the brief was written; that established attachment inspection only, not verification of upstream claims or execution of any skill.

## Files

| File here | Uploaded as | SHA-256 | Bytes | What it is |
|---|---|---|---|---|
| `skills-manifest.md` | `skills-manifest.md` and `skills-manifest 2.md` | `5697b4548daa3e6b2680418a528210cdcce40412863aedd88d8c9e3e60f36c8f` | 11620 | Selection manifest: 12 upstream skill candidates with repository, path, SHA, license, recommendation. The two uploads are **byte-identical** (same hash; verified with `cmp`), so one copy is kept. |
| `remaining-skills-manifest.md` | `remaining-skills-manifest.md` | `493c08c82884551211b129ec022c8ec75771992cfd774ed466089789fec69280` | 8205 | Deferred and specialist candidates (7 entries, two repeated from the first manifest) and gap notes. |
| `text-2-enterprise-catalog-report.txt` | `text 2.txt` | `bcbe2ec9170f93ece87998b869b37096d63212835035b61a723de23752ba37c0` | 68813 | "Reusable IT and Software-Engineering Agent Skills: Enterprise Catalog & Implementation Roadmap": skills, MCP tools, proposed custom skills, rollout plan, operating rules. |
| `Aetherworks_Foundation_v0.1_3.zip` | `Aetherworks_Foundation_v0.1 3.zip` | `b732a4f4d2ed1ed88eeead6a689448cf90fb07762e3e2f661b2c8eff91211a30` | 17937 | An earlier foundation package for a firm named "Aetherworks": project instructions, a skills manifest, status files, and four custom skills. |

## Archive contents (Aetherworks_Foundation_v0.1_3.zip)

| Path in archive | Bytes | SHA-256 |
|---|---|---|
| PROJECT/ADAPTATIONS.md | 645 | `1862dc6459cfdc46abbe290aea9f16a14a08e6eddfef075a70e5abcdec5bb33a` |
| PROJECT/ARCHIVE_INVENTORY.md | 1268 | `7c37f6e207248aa79fb095bb3a2edb16b943b2807095fc41e1fc051f96751c6c` |
| PROJECT/ENGAGEMENT_TEMPLATE/README.md | 954 | `48b7354492832e4cbceff5345136c9010c4a889bf0c9966f1f951f4c75089814` |
| PROJECT/IMPLEMENTATION_STATUS.md | 2988 | `c606b588bf493736b707cbfaf188ae06a8622b9a5c19a86650ef32f84f9f92c4` |
| PROJECT/LICENSES/README.md | 208 | `22bd79c0cf634d03fc8aff176518934b9034ceafe2a8672f493c1281285160dd` |
| PROJECT/OPERATING_REFERENCES/README.md | 386 | `bde9cbdc549919bca798c53ee3ba1e4bfc42f0c408a4173bec085a78d7c5a2bb` |
| PROJECT/PROJECT_DESCRIPTION.md | 5854 | `a3f52bc84df2e31f19657ae42566c6145413c7655fbbc5181b14fe7f349af3ab` |
| PROJECT/PROJECT_INSTRUCTIONS.md | 5839 | `eb90dec0351bd1a6af57801d80347e9d4356cef56b46c0fcd9c74e59a5c78d7d` |
| PROJECT/SKILLS_MANIFEST.md | 9416 | `8285e9a1958d6f16beafde6211bb1d65ac8d5546f6a798340dbb2b3a78aa5043` |
| PROJECT/SOURCES/README.md | 705 | `34d3033e6d946a613e0f5c90714f1dcef7e1118c4bfcbf8079c63a67c12be0c6` |
| PROJECT/skills/engagement-handoff/SKILL.md | 1646 | `9f509c6c86db5bcd00f75497b07f7da2bdbc0ec546e6c3a943457640a88bf8e6` |
| PROJECT/skills/idea-assessment/SKILL.md | 2261 | `ffc7d501448d23ff6398e656f91af3a8dbaf6d4c11d284c32fbe1c611091ee77` |
| PROJECT/skills/institutional-learning/SKILL.md | 2310 | `200667e4683ba2beffc713d06d89da2d01e676e78050eb30453ceea6a5b47a79` |
| PROJECT/skills/opportunity-development/SKILL.md | 1695 | `dbacea6d52c4e81ea4ec045aed0853afa4d99d15ae3a242d6ea02772f919d1bc` |

The archive contains **no upstream skill packages and no upstream license texts**. Its project instructions and description are for "Aetherworks"; they were **not installed** as a competing foundation. WeaverSkills' foundation remains `foundation/`.

### Contradictions inside the archive (verified by reading it)

- `SKILLS_MANIFEST.md` lists idea-assessment, opportunity-development, and engagement-handoff as included and says institutional-learning was "not written", yet its own table marks institutional-learning "Retrieved (custom, this delivery)... Now included", and the file is present.
- `ARCHIVE_INVENTORY.md` lists idea-assessment, opportunity-development, and institutional-learning as included but omits engagement-handoff, which is present.
- `IMPLEMENTATION_STATUS.md` says "the three included custom SKILL.md files" were structurally checked, while also listing four as delivered; `ADAPTATIONS.md` says "All three included skills".
- The archive lists empty `LICENSES/`, `SOURCES/`, `OPERATING_REFERENCES/` as placeholders while describing them as directories of records.

## How the four archive skills were used

The repository already held firm-written versions of all four skills (commit `99bf8c1`, written before these inputs arrived), which already met the two known issues: institutional-learning permits evidence-backed learning during active work and general, industry-specific, or technology-specific lessons with applicability stated; engagement-handoff uses `handoffs/_TEMPLATE.md`. The firm versions were kept as the base. Distinct, compatible points from the archive versions were added (catalog version 0.2.0):

| Skill | Taken from the archive version | Not taken, and why |
|---|---|---|
| idea-assessment | Name fatal flaws early; prefer the simplest path that creates value; say when a better alternative exists | Nothing material left out |
| opportunity-development | Focus on viable alternatives when assessment found a fundamental flaw; prefer reversible or staged paths; build a minimal prototype when authorised and useful | Nothing material left out |
| engagement-handoff | Mark each field N/A rather than leaving it blank; note the transfer in the engagement record; receiver confirms understanding and gaps and never assumes unstated authorization | "Populate the contract fields exactly as defined in the project instructions" pointed at Aetherworks instructions; replaced by the WeaverSkills template |
| institutional-learning | Propose changes to general skills rather than editing them automatically; state what stays engagement-only; prefer fewer well-supported lessons | "Do not use during active engagement work" and "only patterns independent of client, industry, or stack": both contradict the owner's instructions (FOUNDATION "Institutional Knowledge") |

## Where each input's candidates went

All candidates from these inputs, deduplicated, with dispositions: [`../../candidates.md`](../../candidates.md). Executable tools and integrations named in the report: [`../../tools.md`](../../tools.md). Proposed custom skills: `BACKLOG.md` (B-020 to B-029).

## Report recommendations not adopted as firm defaults

The report's React/Next.js, PostgreSQL, AWS, and Kubernetes choices; fixed test-pyramid percentages; the eight-week rollout; mandatory maker/checker multi-agent review; human approval gates for routine PR creation; and claims of guaranteed accessibility compliance, security, portability, or deterministic LLM results. Its zero-downtime migration outline both says "additive non-null DDL" (section 7) and "add new schema columns/tables (nullable)" (section 4), and sets an unexplained ">100k rows" threshold; it is kept only as candidate design material for backlog item B-028.
