#!/usr/bin/env python3
"""Build CRIMINAL_PrimarySourceVerification_Ledger_2026-10-30_v02.csv from v01.

v01 (uploaded to Dropbox as id:fAEFPQVfC0cAAAAAAAD9Zw) is read and never modified.
v02 keeps the library's 42 governance columns in the same order, and appends five
separate status columns:

  source_inspection_status | version_status | applicability_status |
  subsequent_treatment_status | attorney_approval_status

In v01 these five statuses lived inside the free-text `verification_evidence` field.
No status is promoted. Nothing is CITATOR_CHECKED or APPROVED.
Usage: python3 build_ledger_v02.py  (run from this directory)
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V01 = HERE / "CRIMINAL_PrimarySourceVerification_Ledger_2026-10-30_v01.csv"
V02 = HERE / "CRIMINAL_PrimarySourceVerification_Ledger_2026-10-30_v02.csv"
NOW = "2026-10-30T08:30:00Z"
V01_REF = "ledger v01 (Dropbox id:fAEFPQVfC0cAAAAAAAD9Zw; content_hash 96e58927…a7e4)"
NEW_COLS = ["source_inspection_status", "version_status", "applicability_status",
            "subsequent_treatment_status", "attorney_approval_status"]
FLAG_TO_COL = {"PRIMARY_TEXT_INSPECTED": "source_inspection_status", "VERSION_CONFIRMED": "version_status",
               "APPLICABILITY_REVIEWED": "applicability_status", "CITATOR_CHECKED": "subsequent_treatment_status",
               "ATTORNEY_APPROVED": "attorney_approval_status"}
FLAG_RE = re.compile(r"(PRIMARY_TEXT_INSPECTED|VERSION_CONFIRMED|APPLICABILITY_REVIEWED|CITATOR_CHECKED|"
                     r"ATTORNEY_APPROVED)=(\w+)((?: \([^)]*\))?)")


def split_flags(evidence: str) -> dict:
    out = {}
    for flag, val, detail in FLAG_RE.findall(evidence):
        col = FLAG_TO_COL[flag]
        detail = detail.strip()
        if col == "source_inspection_status":
            v = "FULL_OR_PINPOINT_TEXT_INSPECTED" if val == "YES" else "NOT_INSPECTED"
        elif col == "version_status":
            v = "OPERATIVE_VERSION_NOT_CONFIRMED" if val == "NO" else "CONFIRMED"
        elif col == "applicability_status":
            v = {"NO": "NOT_REVIEWED", "PARTIAL": "PARTIAL", "YES": "REVIEWED"}.get(val, val)
        elif col == "subsequent_treatment_status":
            v = "NOT_CHECKED (no citator access)" if val == "NO" else val
        else:
            v = "NOT_APPROVED (not requested)" if val == "NO" else val
        out[col] = f"{v} {detail}".strip()
    missing = [c for c in NEW_COLS if c not in out]
    if missing:
        raise SystemExit(f"flags missing {missing} in: {evidence[:120]}")
    return out


# Row-specific additions from the 2026-10-30 authority reconciliation. Notes are appended; nothing is removed.
UPDATES = {
    "CRIM-PV-2026-00001": {  # HB 535
        "version_status": "BILL_AS_PASSED_ONLY (26 HB 535/AP). The Governor's 2026 Signed Legislation posting is the same "
                          "/AP document. Ga. L. 2026, p. 31 (cited in the Code history) NOT inspected.",
        "note": "2026-10-30 reconciliation: status page shows Act 384, signed 05/05/2026. LSC 2026: effective May 5, 2026, "
                "except § 2 effective July 1, 2026; § 1 applies to offenses on/after. Justia § 16-13-31 history: "
                "'Ga. L. 2026, p. 31, § 1/HB 535, effective May 5, 2026' (secondary). Quarantines retained.",
    },
    "CRIM-PV-2026-00004": {  # HB 1283
        "version_status": "BILL_AS_PASSED_ONLY (26 HB 1283/AP). Enrolled Act 719 / Ga. L. 2026 page NOT obtained.",
        "applicability_status": "PARTIAL: status page shows Act 719, signed 05/12/2026, effective 07/01/2026; the Act "
                                "has no effective-date section (default July 1). Pending-case application not reviewed.",
        "note": "2026-10-30 reconciliation: AP § 3 (new § 17-16-2(d.1)) and § 4 (§ 17-16-20(b)) re-read verbatim. Both "
                "use the narrow 'based only on the co-location' rule. AP § 3 has a closing quotation mark but no opening "
                "one (drafting artifact; enrolled text needed). The earlier version LC 39 4923 used a broader 'unless "
                "... actual possession' formulation with three savings clauses, which is NOT the passed text. Skill "
                "module 06 matches the AP wording. Q-HB1283 retained.",
    },
    "CRIM-PV-2026-00005": {  # Gines
        "subsequent_treatment_status": "CITING_REFERENCES_SAMPLED_NOT_CITATOR: cited without negative treatment in "
                                       "the 2026 SCOGA opinions S26A0828, S26A0659, S26A1122, S26A0320, S26A0604, "
                                       "S26A0440. Shepard's NOT run.",
    },
}

NEW_ROWS = [
    {
        "doc_id": "CRIM-PV-2026-00022", "filename": "", "original_source_filename": "",
        "legal_subject": "Probation revocation burden: preponderance under § 42-8-34.1(b), not 'slight evidence'; "
                         "disapproves Glenn (Ct. App.) and Veats to that extent",
        "classification": "LEGAL_AUTHORITY", "source": "Ga. Ct. App. (via SCOGA and Ct. App. excerpts)",
        "source_url": "https://efast.gaappeals.gov/download?filingId=d2aa7f9d-e35c-4ae1-baf2-c99ca682b029",
        "court": "Ga. Ct. App.", "docket_or_citation": "Thurmond v. State, 353 Ga. App. 506, 508 n.2 (838 SE2d 592) (2020)",
        "publication_date": "2020",
        "src": "EXCERPT_ONLY: n.2 read verbatim in the Ct. App. slip (efast). Reporter cite and pinpoint '508 n.2' "
               "confirmed by Glenn v. State, 310 Ga. 11 n.1 (SCOGA FINAL COPY). Full opinion not read.",
        "ver": "OPERATIVE_VERSION_NOT_CONFIRMED (slip text; Ga. App. Reports page match via Glenn n.1 only)",
        "app": "PARTIAL: § 42-8-34.1(b) effective Apr. 14, 1988; preponderance applies to all post-1988 revocations",
        "sub": "CITING_REFERENCES_SAMPLED_NOT_CITATOR: acknowledged by Glenn, 310 Ga. 11 n.1 (2020); 'Compare' cite at "
               "510 in Martin v. State, A23A1138 (2023) (due process: petition filed) and in Hartman (force); Moreland "
               "(actual force, 508-509). Hill v. State, A21A0351 (2021) extends the disapproval. No negative treatment "
               "found in the sample. Shepard's NOT run.",
        "note": "Text of n.2: 'To the extent that Glenn v. State, 350 Ga. App. 12, 14 (827 SE2d 698) (2019) (physical "
                "precedent only) and Veats v. State, 300 Ga. App. 600, 602 (1) (685 SE2d 416) (2009), hold otherwise, "
                "they are hereby disapproved.' Also holds actual (not constructive) force is required for aggravated "
                "sodomy; the evidence supported only the lesser offense of sodomy (Code annotation).",
    },
    {
        "doc_id": "CRIM-PV-2026-00023", "filename": "", "original_source_filename": "",
        "legal_subject": "Glenn (SCOGA): right to resist an unlawful arrest survives; proportionate force; recognizes "
                         "Thurmond's disapproval of the 'slight evidence' recital",
        "classification": "LEGAL_AUTHORITY", "source": "Supreme Court of Georgia",
        "source_url": "https://gasupreme.us/wp-content/uploads/2020/10/s19g1236.pdf",
        "court": "Supreme Court of Georgia", "docket_or_citation": "Glenn v. State, 310 Ga. 11 (849 SE2d 409) (2020), No. S19G1236",
        "publication_date": "2020",
        "src": "EXCERPT_ONLY: FINAL COPY header '310 Ga. 11' and n.1 read verbatim; holding passages at 21, 23-25, "
               "29-30 (1)(b)-(c) and 30 (2) seen only as quoted by later Ct. App. opinions.",
        "ver": "FINAL_COPY_HEADER_SEEN (310 Ga. 11); full official text not read",
        "app": "PARTIAL: (1) n.1 notes Thurmond's disapproval of Glenn (Ct. App.)'s 'only slight evidence' recital. "
               "(2) The common-law right to resist an unlawful arrest or detention remains, limited to proportionate "
               "force (23-24, 29-30). (3) One who resists an unlawful arrest does not commit obstruction (25 (1)(c)). "
               "(4) Revocation review: manifest abuse of discretion (30 (2), as cited in Irving, A23A0323). "
               "Disposition text not captured.",
        "sub": "CITING_REFERENCES_SAMPLED_NOT_CITATOR: followed in Johnson, 363 Ga. App. 12 (2022); Irving (2023); "
               "Cox and Hawkins (Ct. App.; Glenn did not abrogate Long; disproportionate force can still be "
               "obstruction). No negative treatment found in the sample. Shepard's NOT run.",
        "note": "Answers the attorney's request to review 'the subsequent Georgia Supreme Court Glenn decision.' Glenn "
                "does not itself decide the burden question; the revocation there was decided under preponderance.",
    },
    {
        "doc_id": "CRIM-PV-2026-00024", "filename": "", "original_source_filename": "",
        "legal_subject": "Hill: disapproves a list of cases applying an 'improper standard'; questions the 'slight "
                         "evidence' statement in revocation cases (citing Glenn n.1)",
        "classification": "LEGAL_AUTHORITY", "source": "Ga. Ct. App.",
        "source_url": "https://efast.gaappeals.gov/download?filingId=90e5f156-cf8a-4e54-8868-29042faf55bf",
        "court": "Ga. Ct. App.", "docket_or_citation": "Hill v. State, No. A21A0351 (Ga. Ct. App. 2021)",
        "publication_date": "2021",
        "src": "EXCERPT_ONLY: final paragraph only. The subject of the disapproved 'improper standard' was not captured.",
        "ver": "OPERATIVE_VERSION_NOT_CONFIRMED (reporter cite not captured)",
        "app": "NOT_REVIEWED: LEAD ONLY; do not cite until read",
        "sub": "NOT_CHECKED (no citator access)",
        "note": "Quote: 'we also question the continued validity of the slight evidence statement in Wright, supra, in "
                "probation revocation cases. See Glenn, 310 Ga. at 11, n.1.'",
    },
    {
        "doc_id": "CRIM-PV-2026-00025", "filename": "", "original_source_filename": "",
        "legal_subject": "Watkins (Ct. App. 2026): SB 517 immunity amendments (§§ 16-3-20, 17-4-20 grounds) do not "
                         "apply to 2019 offenses; immunity denial affirmed; demurrer denial reversed",
        "classification": "LEGAL_AUTHORITY", "source": "Ga. Ct. App.",
        "source_url": "https://efast.gaappeals.gov/download?filingId=462079b2-fca2-4bd6-81b8-9bf421bfb47f",
        "court": "Ga. Ct. App.", "docket_or_citation": "Watkins v. State, No. A26A0766 (Ga. Ct. App. June 29, 2026) (McFadden, P.J.)",
        "publication_date": "2026-06-29",
        "src": "EXCERPT_ONLY: caption, date, panel, summary paragraph, and the Div. (immunity) passage quoting Ga. L. "
               "2024, p. 543, § 3 read verbatim on the official efast host. Full opinion not read.",
        "ver": "SLIP_OPINION (subject to reconsideration and certiorari; finality not checked)",
        "app": "PARTIAL: offense on Oct. 18, 2019 is before May 2, 2024, so §§ 16-3-20 / 17-4-20 grounds are "
               "unavailable. The State's non-opposition does not override the Act's application date.",
        "sub": "NOT_CHECKED (no citator access; cert. status unknown)",
        "note": "This LOCATES the case the skill quarantined as 'not located in any source' (Q-WATKINS, ledger IM-6). "
                "The quarantine is NOT lifted by this record; attorney review required. Also holds both counts of the "
                "indictment rest on a misstatement of law (demurrer reversed), and the amended § 16-10-1 applies.",
    },
    {
        "doc_id": "CRIM-PV-2026-00026", "filename": "", "original_source_filename": "",
        "legal_subject": "SB 517 (2024), Act 545, § 3 application clause: boundary-date wording",
        "classification": "LEGAL_AUTHORITY", "source": "Ga. Gen. Assembly (clause known only through secondary and judicial quotation)",
        "source_url": "https://efast.gaappeals.gov/download?filingId=462079b2-fca2-4bd6-81b8-9bf421bfb47f",
        "court": "Ga. Gen. Assembly", "docket_or_citation": "Ga. L. 2024, p. 543, § 3 (SB 517; Act 545)",
        "publication_date": "2024-05-02",
        "src": "NOT_INSPECTED: enrolled Act / Ga. L. 2024 p. 543 not obtained (official hosts blocked; no "
               "AP/enrolled copy surfaced in the index or the Dropbox library).",
        "ver": "OPERATIVE_VERSION_NOT_CONFIRMED",
        "app": "PARTIAL: three descriptions conflict on the boundary date. (a) Watkins, A26A0766, quoting Ga. L. 2024, p. "
               "543, § 3: 'shall become effective upon its approval by the Governor or upon its becoming law without "
               "such approval and shall apply to all offenses committed and causes of action accruing on or after such "
               "date.' (b) OCGA Title 51 editor's note (legis.ga.gov OCGA volume): 'on or after May 2, 2024.' (c) LSC 2024 "
               "summary: 'after such date.' Signed May 2, 2024 (LSC; AOC; Senate Research Office).",
        "sub": "NOT_CHECKED (no citator access)",
        "note": "Two sources say 'on or after' and the LSC summary says 'after'. Per the attorney's instruction, neither "
                "description resolves the May 2, 2024 boundary until the enrolled Act text is inspected. Q-SB517-DATE retained.",
    },
    {
        "doc_id": "CRIM-PV-2026-00027", "filename": "", "original_source_filename": "",
        "legal_subject": "Postell: Lombardo (no revocation before probation begins) superseded by statute",
        "classification": "LEGAL_AUTHORITY", "source": "Supreme Court of Georgia (per Code annotation)",
        "source_url": "https://law.justia.com/codes/georgia/title-17/chapter-10/article-1/section-17-10-1",
        "court": "Supreme Court of Georgia", "docket_or_citation": "Postell v. Humphrey, 278 Ga. 651 (604 SE2d 517) (2004)",
        "publication_date": "2004",
        "src": "NOT_INSPECTED: known only from the Code annotation ('superseded by statute as stated in Postell'; Jones, "
               "260 Ga. App. 401, 'overruled, Postell').",
        "ver": "OPERATIVE_VERSION_NOT_CONFIRMED",
        "app": "NOT_REVIEWED: LEAD ONLY. The 'even before the probationary period has begun' clause appears as existing "
               "(unmarked) text in 2017 SB 174 and is quoted in SCOGA S21G0783 (2022). The amending Act is still not identified.",
        "sub": "NOT_CHECKED (no citator access)",
        "note": "Bears on Q-LOMBARDO-VERSION (ledger RV-12/RV-13). Quarantine retained until Postell and the amending Act are read.",
    },
]

COMMON = {"practice_area": "GEORGIA_CRIMINAL_DEFENSE", "library_subfolder": "", "dropbox_path": "", "dropbox_file_id": "",
          "date_obtained": "2026-10-30", "obtained_by": "Claude (government-index excerpt via Firecrawl gov search)",
          "content_hash": "", "size_bytes": "", "version": "v02", "dup_status": "", "canonical_doc_id": "",
          "verification_status": "DISCOVERED (promotion pending GWW review per governance)",
          "verified_by": "Claude (AI audit; not attorney)", "verified_date": "2026-10-30",
          "primary_text_checked": "NOT_DONE (excerpt or secondary only)", "citator_review": "NOT_DONE (no citator access)",
          "contrary_authority_review": "PARTIAL", "attorney_approval": "NOT_REQUESTED",
          "related_authorities": "", "related_skill_proposals": "", "cross_practice_refs": "", "supersedes": "",
          "superseded_by": "", "confidentiality_check": "CLEAR_NO_CLIENT_DATA (public legal documents)",
          "last_review": "2026-10-30", "next_review": "2026-11-06", "record_created_utc": NOW, "record_updated_utc": NOW}


def main() -> int:
    with V01.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        base_cols = list(reader.fieldnames)
        rows = list(reader)
    assert len(base_cols) == 42, len(base_cols)
    cols = base_cols + NEW_COLS
    out = []
    for r in rows:
        r = dict(r)
        r.update(split_flags(r["verification_evidence"]))
        upd = UPDATES.get(r["doc_id"], {})
        for k in NEW_COLS:
            if k in upd:
                r[k] = upd[k]
        if "note" in upd:
            r["notes"] = r["notes"] + " | " + upd["note"]
        r["version"] = "v02"
        r["supersedes"] = V01_REF
        r["record_updated_utc"] = NOW
        out.append(r)
    for n in NEW_ROWS:
        r = {c: "" for c in cols}
        r.update(COMMON)
        r.update({k: v for k, v in n.items() if k in cols})
        r["source_inspection_status"], r["version_status"] = n["src"], n["ver"]
        r["applicability_status"], r["subsequent_treatment_status"] = n["app"], n["sub"]
        r["attorney_approval_status"] = "NOT_APPROVED (not requested)"
        r["verification_scope"] = n["src"].split(":")[0]
        r["verification_evidence"] = ("PRIMARY_TEXT_INSPECTED=" + ("NO" if n["src"].startswith("NOT") else "EXCERPT")
                                      + "; VERSION_CONFIRMED=NO; APPLICABILITY_REVIEWED="
                                      + ("NO" if n["app"].startswith("NOT") else "PARTIAL")
                                      + "; CITATOR_CHECKED=NO; ATTORNEY_APPROVED=NO. See the five status columns.")
        r["effective_date_review"] = n["app"] if n["doc_id"] == "CRIM-PV-2026-00026" else ""
        r["notes"] = n["note"] + " | Library record implies no Shepard's clearance, no skill certification, no attorney approval; skill quarantines unchanged."
        out.append(r)
    # guards: no promotion anywhere
    for r in out:
        assert r["verification_status"].startswith("DISCOVERED"), r["doc_id"]
        assert "APPROVED (not requested)" in r["attorney_approval_status"] or r["attorney_approval_status"].startswith("NOT_APPROVED"), r["doc_id"]
        assert not r["subsequent_treatment_status"].startswith("CITATOR_CHECKED"), r["doc_id"]
    with V02.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, quoting=csv.QUOTE_MINIMAL, lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"wrote {V02.name}: {len(out)} rows x {len(cols)} columns")
    return 0


if __name__ == "__main__":
    sys.exit(main())
