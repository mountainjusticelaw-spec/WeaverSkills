# D4 — Verified Legal Authority Library Specification

Status: schema + validator + seed data **BUILT-TESTED** (`data/authorities.jsonl`, `scripts/authority_db.py`, `tests/test_authority_db.py`). Database service, citation graph, and change monitoring **PROPOSED** (D9).

## 1. Design principles
1. **Proposition-level**, not case-level: each record is one legal proposition with the exact text that supports it.
2. **Versioned**: statutes stored as version records with `effective_from` / `effective_to`; selection by **offense date** (substantive, punishment) or **procedural event date** (procedure), overridden by an Act's applicability clause.
3. **Provenance and trust tier** on every record; nothing reaches `trusted` without human approval.
4. **Revalidation dates**: every record expires into `stale` and must be rechecked.
5. **Public law only.** Matter facts, client data, and work product never enter this store (separate encrypted matter store, D9).

## 2. Record schema (JSON; mirrored in SQL below)
| Field | Type | Required | Notes |
|---|---|---|---|
| `id` | string | ✔ | Stable key, e.g., `GA-STAT-9-14-42-c` |
| `kind` | enum | ✔ | `statute`, `rule`, `case`, `constitution`, `act`, `order` |
| `citation` | string | ✔ | Full cite; pin cite in `pin` |
| `pin` | string | — | Must be `null` unless seen |
| `jurisdiction` | string | ✔ | `GA`, `US` |
| `court` | string | case | `SCOGA`, `GACOA`, `SCOTUS`, `11CIR` |
| `precedential` | enum | case | `binding`, `physical_precedent`, `persuasive`, `unpublished` |
| `proposition` | string | ✔ | One sentence |
| `quote` | string | — | Verbatim support; required for `trust_tier=trusted` |
| `effective_from` / `effective_to` | date | statute/rule | Version window |
| `applies_by` | enum | statute/rule | `offense_date`, `procedural_date`, `per_act_clause` |
| `act` | string | — | e.g., `HB 176 (2025)` |
| `tag` | enum | ✔ | `V`, `A`, `K`, `U` |
| `treatment` | object | case | `{status: positive|negative|mixed|unchecked, source, checked: date, notes}` |
| `superseded_by` | string | — | id of statute/case superseding (catches the *Barnett* problem) |
| `source_url` | string | ✔ | |
| `verified_on` | date | ✔ | |
| `revalidate_by` | date | ✔ | Default: statutes next July 1; cases 180 days |
| `trust_tier` | enum | ✔ | `candidate` → `reviewed` → `trusted`; `stale`; `rejected` |
| `approved_by` | string | trusted | Attorney initials |
| `modules` | list | ✔ | Skill modules relying on it |

## 2A. Bitemporal model (adopted)
Keep two time axes per record: **legal applicability time** (`effective_from`/`effective_to` — when the rule governs) and **knowledge time** (`verified_on`, `approved_on`, `superseded_noted_on` — when the system learned/approved it). Queries for an old matter use legal time; audits ("what did the system tell us on date X?") use knowledge time. Promotion path: LOCATED → PRIMARY TEXT REVIEWED → PROPOSITION EXTRACTED → APPLICABILITY REVIEWED → CONTRARY/SUBSEQUENT RESEARCH → ATTORNEY APPROVED → OPERATIONAL; any material change → REVIEW REQUIRED. **Never mark a source "Shepardized" because later cases were searched.**

## 2B. Dependency propagation
Each record lists dependent modules, calculator rules, templates, and work products. A change to a record flags every dependent (direct and indirect) for review — updating the record without flagging a dependent brief is a QA failure (D10).

## 3. Validation rules (enforced by `scripts/authority_db.py validate`)
1. Required fields present; enums valid; dates ISO.
2. `trust_tier == trusted` ⇒ `tag == V`, non-empty `quote`, `approved_by` present.
3. `kind == case` ⇒ `court`, `precedential`, `treatment` present.
4. `tag == U` ⇒ `trust_tier ∈ {candidate, rejected}` (never trusted).
5. `superseded_by` set ⇒ record cannot be returned by `lookup` for dates after the superseding authority's effective date (returns the superseder with a warning).
6. `revalidate_by < today` ⇒ reported as `stale`.

## 4. Version selection algorithm
```
select(proposition_key, offense_date, procedural_date):
  cands = records where key matches and kind in (statute, rule)
  for r in cands:
     d = offense_date if r.applies_by == offense_date
         else procedural_date if r.applies_by == procedural_date
         else STOP("read Act applicability clause")
     keep r if r.effective_from <= d < (r.effective_to or ∞)
  if none or >1 kept: STOP with explanation
  return kept[0] + warnings (stale, tag != V, superseded)
```

## 5. SQL (PostgreSQL) — production schema (PROPOSED)
```sql
CREATE TABLE authority (
  id text PRIMARY KEY,
  kind text NOT NULL CHECK (kind IN ('statute','rule','case','constitution','act','order')),
  citation text NOT NULL, pin text, jurisdiction text NOT NULL, court text,
  precedential text CHECK (precedential IN ('binding','physical_precedent','persuasive','unpublished')),
  proposition text NOT NULL, quote text,
  effective_from date, effective_to date,
  applies_by text CHECK (applies_by IN ('offense_date','procedural_date','per_act_clause')),
  act text, tag text NOT NULL CHECK (tag IN ('V','A','K','U')),
  treatment jsonb, superseded_by text REFERENCES authority(id),
  source_url text NOT NULL, verified_on date NOT NULL, revalidate_by date NOT NULL,
  trust_tier text NOT NULL CHECK (trust_tier IN ('candidate','reviewed','trusted','stale','rejected')),
  approved_by text, modules text[] NOT NULL,
  CONSTRAINT trusted_requires_quote CHECK (trust_tier <> 'trusted' OR (tag='V' AND quote IS NOT NULL AND approved_by IS NOT NULL)),
  CONSTRAINT unverified_never_trusted CHECK (tag <> 'U' OR trust_tier IN ('candidate','rejected'))
);
CREATE TABLE citation_edge (           -- citation graph
  citing text REFERENCES authority(id), cited text REFERENCES authority(id),
  relation text CHECK (relation IN ('follows','distinguishes','overrules','supersedes','questions','cites')),
  PRIMARY KEY (citing, cited, relation));
CREATE TABLE audit_log (id bigserial PRIMARY KEY, authority_id text, action text, actor text, at timestamptz DEFAULT now(), diff jsonb);
```

## 6. Retrieval and ranking (PROPOSED)
Hybrid: exact cite lookup → BM25 over propositions/quotes → embedding search → re-rank by (binding > persuasive) × (tag V > A > K) × recency × treatment (negative → demote + warn). Return proposition + quote + tags, never bare case names.

## 7. Change monitoring (PROPOSED)
Triggers: July 1 Acts; Governor signing list; SCOGA/COA opinion feeds; rule-amendment orders; judicial-emergency orders. On change: mark affected records `stale`, open review task, run regression suite (D10).
