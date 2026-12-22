"""Build skill/georgia-criminal-defense/data/provenance.json (Phase 2C; Phase 2E direct-inspection fields added). Run from the skill root with python3 -I."""
import json, sys
sys.path.insert(0, "scripts")
import ledger_to_register as l2r
rows = {r["proposition_id"]: r for r in l2r.parse(open("references/00-authority-ledger.md", encoding="utf-8").read())}
q = json.load(open("data/quarantine.json", encoding="utf-8"))["items"]
qled = {lid: i["id"] for i in q for lid in i["ledger"]}
WS = "web search index (WebSearch tool), 2026-10-30, Phase 2C — URL located only; document text NOT opened"
# id, ledger ids, citations, extra located URLs (+how), applicability note, limitation note
SPEC = [
 ("PV-C4", ["C-4"], ["O.C.G.A. §§ 17-16-5, 17-16-8 (2025 Code)"], [], "Procedural (current law)", ""),
 ("PV-C5", ["C-5"], ["O.C.G.A. § 35-3-154.1"], [], "Procedural", ""),
 ("PV-C9", ["C-9"], ["O.C.G.A. § 24-8-820; USCR 31.1"], [], "Procedural", ""),
 ("PV-C11", ["C-11"], ["USCR 10.2, 31.1, 31.3, 31.4, 31.5 (USCR compilation 3/6/2025)"],
  [("https://www.courtrules.net/georgia/georgia-superior-court/rule-31-5", "third-party copy"),
   ("https://state-rules.com/georgia/superior-criminal/31.6", "third-party copy; lists USCR 31.6 as amended March 6, 2025")],
  "Procedural", "USCR 31.6 has no ledger row; only third-party copies located; official Council of Superior Court Judges text not located this session."),
 ("PV-C14", ["C-14"], ["USCR 31.5"], [], "Procedural", "Only user-supplied research (Jan. 2025 compilation); amendments through 2026-10-30 not excluded."),
 ("PV-C15", ["C-15"], ["USCR 31.6"], [], "Procedural", "Only user-supplied research (Jan. 2025 compilation); a third-party copy lists a March 6, 2025 amendment."),
 ("PV-D1", ["D-1"], ["O.C.G.A. §§ 40-5-67.1, 40-5-64.1 (2025)"], [], "Procedural", ""),
 ("PV-PR2", ["PR-2"], ["O.C.G.A. § 42-8-102(e)-(f) (2019 Justia text)"], [], "Procedural", "Text recorded as the 2019 Justia version; currency after 2019 not confirmed."),
 ("PV-H1", ["H-1"], ["O.C.G.A. § 9-14-42(c)"], [], "Procedural", ""),
 ("PV-P1", ["P-1", "H176-1", "H176-2"], ["HB 176 (2025) § 3-1 → O.C.G.A. § 17-7-93(d); § 4-1 effective date"],
  [("https://www.legis.ga.gov/api/legislation/document/20252026/230684", "legis.ga.gov document (version not identified)"),
   ("https://law.justia.com/codes/georgia/2020/title-17/chapter-7/article-5/section-17-7-93", "pre-amendment 2020 Code (not current)")],
  "Procedural; version selected by judgment date (Murphy rule, H176-2)",
  "Text previously read was the bill as passed (LC 48 1509S/AP). Enacted Act (Ga. L. 2025, p. 621, Act 252) and current codified § 17-7-93(d) not inspected. Plea-before/judgment-after transition unresolved."),
 ("PV-HB535-CREDIT", ["PR-6", "RV-7", "RV-8"], ["HB 535 (2026) §§ 2, 3(b) → O.C.G.A. § 42-8-38(c)"],
  [("https://www.legis.ga.gov/api/legislation/document/20252026/248623", "legis.ga.gov — HB 535 as passed House and Senate (per search snippet)")],
  "QUARANTINED", "Enacted Act (Ga. L. 2026, p. 31) and transition provisions not inspected."),
 ("PV-HB535-TRAFFICKING", ["O-11", "O-12"], ["HB 535 (2026) §§ 1, 3(a) → O.C.G.A. § 16-13-31"],
  [("https://www.legis.ga.gov/api/legislation/document/20252026/248623", "legis.ga.gov — HB 535 as passed House and Senate (per search snippet)")],
  "QUARANTINED", "Enacted Act and transition provisions not inspected; one tracker's description of the bill conflicted with the official snippet."),
 ("PV-O2", ["O-2"], ["O.C.G.A. §§ 16-13-2, -21, -30, -31; §§ 2-23-3, -3.1; SB 79 (2025)"], [], "Substantive (offense date)", "(b.1) codified text appears garbled (ledger)."),
 ("PV-RV17", ["RV-17"], ["O.C.G.A. § 17-10-1(f)"], [], "Procedural", "Read from PocketLaw mirror; Code page effective-date note not located."),
 ("PV-S1", ["S-1"], ["O.C.G.A. § 17-10-7 (grouping / 'one conviction' rule)"],
  [("https://law.justia.com/codes/georgia/2021/title-17/chapter-10/article-1/section-17-10-7", "Justia 2021 Code"),
   ("https://law.justia.com/codes/georgia/2020/title-17/chapter-10/article-1/section-17-10-7/", "Justia 2020 Code")],
  "Substantive (offense date)",
  "Only a Lexis memo supports '2025 text, eff. 7/1/2025'. Secondary search summaries describe Court of Appeals cases applying the same one-conviction rule in 1998, 2000 and 2017 (relettered (c)→(d)) — a lead that the rule predates 2025; NOT verified."),
 ("PV-AP17", ["AP-17"], ["Miller v. State, 309 Ga. 549, Div. 3", "Nazario v. State, 293 Ga. 480 (2013)", "Jackson v. Crickmar, 311 Ga. 870, 860 S.E.2d 709 (2021) (S21A0286)"],
  [("https://law.justia.com/cases/georgia/supreme-court/2013/s13a0006.html", "Nazario — Justia"),
   ("https://supreme.justia.com/cases/georgia/supreme-court/2021/s21a0286.html", "Crickmar — Justia"),
   ("https://cases.justia.com/georgia/supreme-court/2021-s21a0286.pdf", "Crickmar — Justia PDF")],
  "Procedural", "Nazario and Crickmar previously known via a Criminal Legal News summary (ledger) and the D14 reviewer; opinions not opened this session."),
 ("PV-VONTHOMAS", [], ["von Thomas v. State, 293 Ga. 569 (2013)"],
  [("https://law.counselstack.com/opinion/von-thomas-v-state-gactapp-2013", "third-party host (court designation in URL unverified)")],
  "Procedural", "No ledger row; module 14 § 6 [K]."),
 ("PV-EV04", ["EV-04"], ["Pittman v. State, 318 Ga. 819 (2024)"], [], "Procedural", ""),
 ("PV-EV06", ["EV-06"], ["Watkins v. State, 320 Ga. 862, 871–72 (2025)", "Profet v. State, 322 Ga. 731 (2025)"], [], "Procedural", ""),
 ("PV-EV39", ["EV-39"], ["HB 218 (2024) → O.C.G.A. § 24-8-827"], [], "Procedural (evidence)", "Text was LC 48 1228S/AP obtained from the Governor's 2024 signed-legislation page; ledger called it 'enrolled'; effective date [U]."),
 ("PV-EV40", ["EV-40"], ["Gines v. State, 324 Ga. 46, 70–72 (2026) (S25A1305)"], [], "Constitutional / procedural", ""),
 ("PV-EV41", ["EV-41", "C-6"], ["Watkins v. State, 320 Ga. 862 (2025) (S24A1187), Div. 3"], [], "Constitutional / procedural", ""),
 ("PV-EV42", ["EV-42"], ["Johns v. State, 322 Ga. 321 (2025)", "Felton v. State, 322 Ga. 530 (2025)", "Owens v. State, No. S26A0817 (Ga. Oct. 2026)"], [], "Constitutional / procedural", ""),
 ("PV-EV46", ["EV-46"], ["Smith v. Arizona, 602 U.S. 779 (2024) (No. 22-899)", "Crawford v. Washington, 541 U.S. 36 (2004)", "Melendez-Diaz v. Massachusetts, 557 U.S. 305 (2009)", "Bullcoming v. New Mexico, 564 U.S. 647 (2011)"],
  [("https://www.supremecourt.gov/docket/docketfiles/html/public/22-899.html", "official docket page (Smith)"),
   ("https://supreme.justia.com/cases/federal/us/2023/22-899/", "Smith — Justia copy")],
  "Constitutional", "Ledger records these only 'as quoted by SCOGA'; no SCOTUS opinion text inspected."),
 ("PV-EV47", ["EV-47"], ["O.C.G.A. § 24-7-702"], [], "Procedural (evidence)", ""),
 ("PV-EV51", ["EV-51"], ["O.C.G.A. §§ 24-7-701, 703–705"], [], "Procedural (evidence)", "Unofficial mirror."),
 ("PV-PE1", ["PE-1"], ["Gines v. State, 324 Ga. 46 (2026) (S25A1305)"], [], "Substantive (confrontation)", "Slip opinion; Final Copy not opened."),
 ("PV-PE2", ["PE-2"], ["Mardell v. State, No. S26A0674 (Ga. Oct. 27, 2026)"], [], "Substantive (confrontation)", "Slip opinion subject to Rule 27."),
 ("PV-PE3", ["PE-3"], ["SCOGA order Oct. 5, 2026 (USCR 4.3, 10.2, 21)"], [], "Procedural — FUTURE-EFFECTIVE Nov. 5, 2026", ""),
 ("PV-PE4", ["PE-4"], ["SCOGA order Jan. 29, 2026 (USCR 36.19)"], [], "Procedural", ""),
 ("PV-PE5", ["PE-5"], ["SCOGA order Feb. 26, 2026 (USCR 17.1, 25.3, 43.1)"], [], "Procedural", ""),
 ("PV-PE6", ["PE-6"], ["SCOGA order June 1, 2026 (Sup. Ct. R. 12)"], [], "Procedural", ""),
 ("PV-PE7", ["PE-7"], ["SCOGA order Aug. 5, 2026 (UJCR 24.2, 25)"], [], "Procedural", ""),
 ("PV-PE8", ["PE-8"], ["Appalachian Circuit AI standing orders (2026)"], [], "Local — Superior and Juvenile Courts of Pickens, Gilmer, Fannin only", "Later orders not excluded."),
 ("PV-PE9", ["PE-9"], ["Appalachian bond standing orders (May 2026)"], [], "Local — Superior Courts of Pickens, Gilmer, Fannin", "Later orders not excluded."),
 ("PV-PE10", ["PE-10"], ["Lindsey designation order (Oct. 16, 2025)"], [], "Local — expires Nov. 1, 2026", ""),
 ("PV-PE11", ["PE-11"], ["Appalachian case-assignment order (Feb. 1, 2024)"], [], "Local — operative status unverified", ""),
 ("PV-PE15", ["PE-15", "DV-6"], ["26 HB 1283/AP; LSC 2026 summary (Act 719)"], [], "Procedural (discovery)", "Enacted Act not examined; quarantined."),
]
UR_BASIS = ("Research relayed by the user on 2026-10-30 from a separate research session (domains named; no pinpoints, version "
            "identifiers, or captured text supplied). Recorded as a lead; NOT a direct inspection by this audit and cannot satisfy the "
            "PRIMARY_SOURCE_CHECKED gate.")
USER = {
 "PV-HB535-CREDIT": ("legis.ga.gov (Office of Legislative Counsel summary)", "LSC summary: HB 535 = Act 384; Section 2 effective July 1, 2026. Summary directs readers to the Act; enacted Act still required."),
 "PV-HB535-TRAFFICKING": ("legis.ga.gov (Office of Legislative Counsel summary)", "LSC summary: Section 1 effective May 5, 2026, applies to offenses on/after. Enacted Act still required."),
 "PV-P1": ("gov.georgia.gov; law.justia.com (2025 compilation)", "Governor-hosted HB 176 document (marked as passed) contains § 17-7-93(d) later-of rule and tolling; 2025 compilation lists May 14, 2025. Transition (plea before / judgment after) open."),
 "PV-AP17": ("law.justia.com", "Nazario: merger affects convictions; guilty plea does not automatically waive merger; record must establish merger. Crickmar: merger may first be raised in a properly filed habeas; habeas filing requirements remain."),
 "PV-VONTHOMAS": ("law.justia.com", "von Thomas: a motion alleging ordinary sentencing error does not invoke void-sentence jurisdiction; void sentence = one the law did not permit."),
 "PV-EV40": ("law.justia.com", "Gines: confrontation requires testimonial AND for-truth; expressly identifies Watkins's description of Smith as overbroad."),
 "PV-EV41": ("law.justia.com", "Gines clarifies Watkins's characterization of Smith."),
 "PV-EV46": ("supremecourt.gov materials; law.justia.com", "Smith v. Arizona opinion text reported reviewed in part."),
 "PV-RV17": ("law.justia.com (2025 reproduction)", "§ 17-10-1(f) 2025 reproduction reviewed; 2026 currency not established."),
 "PV-S1": ("law.justia.com (2025 Code + annotations)", "§ 17-10-7(d) one-conviction rule; annotations apply it in 1998 and 2000; 2025 amendment concerned subsection (e) terminology — rule is NOT new in 2025."),
 "PV-C14": ("georgiasuperiorcourts.org (USCR compilation, Jan. 2025)", "Rule 31.5 insanity / mental illness / intellectual disability notice."),
 "PV-C15": ("georgiasuperiorcourts.org (USCR compilation, Jan. 2025)", "Rule 31.6 victim's specific acts of violence notice; incorporates 31.1; supporting information and hearing."),
 "PV-C11": ("georgiasuperiorcourts.org (USCR compilation, Jan. 2025)", "Rules 31.5/31.6 located (see PV-C14, PV-C15)."),
}

LIB = "WeaverLawOS Dropbox library (LEGAL_INTELLIGENCE / 02_Standing_Orders_Forms) — read by this audit via Dropbox text extraction, 2026-10-30"
EXT = "verbatim excerpt returned by the Firecrawl government-source index (free tier), 2026-10-30 — full document not opened"
INSPECTED = {
 "PV-P1": ("bill as passed (25 LC 48 1509S/AP), library copy content_hash 6ea3f30d…", "§ 3-1, p. 4, lines 69–74 (§ 17-7-93(d)); § 4-1, lines 77–78", LIB, "Enacted Act (Ga. L. 2025, p. 621) and official O.C.G.A. not opened; 2025 Justia compilation excerpt of § 17-7-93(d) matches (" + EXT + ")."),
 "PV-HB535-CREDIT": ("bill as passed (26 HB 535/AP), library copy content_hash 9c591a51…; LSC 2026 summary content_hash 499a82a4…", "§ 2, p. 7, lines 152–160; § 3(b), line 165; LSC summary Title 16, Act 384", LIB, "Enacted Act (Ga. L. 2026, p. 31) not opened; quarantine retained."),
 "PV-HB535-TRAFFICKING": ("bill as passed (26 HB 535/AP) content_hash 9c591a51…; LSC 2026 summary", "§ 1, pp. 1–6, lines 13–146; § 3(a), lines 162–164", LIB, "Enacted Act not opened; quarantine retained."),
 "PV-H1": ("FindLaw public copy of § 9-14-42 (current as of Mar. 28, 2024) saved in library", "§ 9-14-42(a)–(d)", LIB + "; § 40-13-33(a) quoted in Allen v. State (" + EXT + ")", "Unofficial compilation; 2025–2026 amendments not excluded."),
 "PV-AP17": ("opinion excerpts (not full text)", "Nazario, 293 Ga. at 480, 482–83 (1), 485–86 (2)(b), 487 (2)(c), 488 (2)(d); Crickmar slip S21A0286 holding passage; 311 Ga. at 874–75", EXT, "Excerpts only."),
 "PV-VONTHOMAS": ("opinion excerpts (not full text)", "von Thomas, 293 Ga. at 570–71, 572 (2), 572–73, 575 (3)", EXT, "Excerpts only."),
 "PV-S1": ("case excerpts quoting § 17-10-7(d) and Justia 2020 annotations", "McSears (quoting (d)); Stone, 245 Ga. App. 728 (2000)", EXT, "2026 text not opened."),
 "PV-RV17": ("case excerpt quoting § 17-10-1(f)", "Zipperman v. State, A24A0345 (Ga. App. 2024) (full subsection quoted)", EXT, "Quoted 2024 text; 2026 currency not confirmed."),
 "PV-C5": ("Justia 2025 compilation excerpt", "§ 35-3-154.1(a)–(d)", EXT, "Subsection (e) not in excerpt."),
 "PV-C11": ("SCOGA certified order (Oct. 5, 2026), library copy content_hash f7dfe934…", "full order (USCR 4.3, 10.2, 21.1, 21.3, 21.5)", LIB, "Future-effective Nov. 5, 2026; later orders not excluded."),
 "PV-EV06": ("opinion excerpts", "Brooks (S20A0895) quoting Ross, 296 Ga. 636, 639 (2) n.6 and Gates, 298 Ga. 324, 328–29 (4); Felton slip (S25A0840) quoting Holloway, 320 Ga. 668, 670–71 and Watkins, 320 Ga. 862, 871–72", EXT, "Excerpts only."),
 "PV-EV40": ("slip opinion S25A1305 (decided Mar. 12, 2026), library copy content_hash 7ddb65f4…", "slip op. pp. 56–63", LIB, "Final Copy (324 Ga. 46) not opened."),
 "PV-EV41": ("Gines slip pp. 60–61 (overruling in part) + Watkins excerpts", "Gines slip pp. 60–61 & n.15; Watkins slip (S24A1187) Div. 3 excerpt", LIB + "; " + EXT, "Watkins full opinion not opened."),
 "PV-PE1": ("slip opinion S25A1305, content_hash 7ddb65f4…", "slip op. pp. 56–63", LIB, ""),
 "PV-PE2": ("slip opinion S26A0674 (decided Oct. 27, 2026), content_hash 038226e3…", "slip op. pp. 9–19 (Divs. 2–4)", LIB, ""),
 "PV-PE3": ("certified order extract, content_hash f7dfe934…", "full order", LIB, ""),
 "PV-PE4": ("certified order extract, content_hash ecdab1e0…", "full order", LIB, ""),
 "PV-PE5": ("certified order extract, content_hash 5eeeb947…", "full order", LIB, ""),
 "PV-PE6": ("certified order extract, content_hash 07cef81e…", "full order", LIB, ""),
 "PV-PE7": ("certified order extract, content_hash 31d7dce8…", "full order", LIB, ""),
 "PV-PE8": ("signed standing orders (OCR text), content_hashes 803dd82e… / d117b304…", "full orders incl. Exhibit A certification", LIB, "Signature day/month partly illegible in OCR."),
 "PV-PE9": ("signed standing orders, content_hashes f659073e… / a5cb5c56… / af5526eb…", "full orders", LIB, ""),
 "PV-PE10": ("signed designation order, content_hash a98b9e9e…", "full order", LIB, ""),
 "PV-PE11": ("signed standing order (7 pp.), content_hash 9a4c1a41…", "full order", LIB, ""),
 "PV-PE15": ("bill as passed (26 HB 1283/AP), content_hash 5b104676…; LSC 2026 summary", "§§ 2–4, pp. 10–11, lines 218–252", LIB, "Enacted Act not opened; quarantined."),
}
recs = []
for pid, lids, cites, extra, appl, lim in SPEC:
    locs = []
    for lid in lids:
        r = rows.get(lid)
        if r:
            locs.append({"location": r["authority"], "how": f"ledger {lid} source column (as recorded by an earlier session)"})
    locs += [{"location": u, "how": f"{WS}; {d}"} for u, d in extra]
    reported = [{"ledger": lid, "tag_as_recorded": rows[lid]["tag"], "verification_status": rows[lid]["verification_status"],
                 "recorded_date": rows[lid].get("confidence_basis", "").split("checked ")[-1]} for lid in lids if lid in rows]
    quarantined = sorted({qled[l] for l in lids if l in qled})
    recs.append({
        "id": pid, "ledger_ids": lids, "citations": cites,
        "source_located": {"status": "LOCATED" if locs else "NOT_LOCATED", "locations": locs},
        "text_previously_reported_read": {"status": "REPORTED" if any(x["verification_status"] in ("primary_text_reviewed", "primary_located_reviewed_by_extract") for x in reported) else "NOT_REPORTED_AS_PRIMARY",
                                          "basis": "Assertion by an earlier Claude session/agent recorded in the ledger — not independently re-confirmed (Phase 2C instruction: do not silently inherit).",
                                          "ledger_rows": reported},
        "primary_text_directly_inspected": ({"status": "INSPECTED", "date": "2026-10-30", "inspector": "Claude (Phase 2E audit)",
                                             "document_version": INSPECTED[pid][0], "pinpoint": INSPECTED[pid][1], "text_inspected": INSPECTED[pid][2],
                                             "note": "Phase 2E direct inspection. Inspection of a bill as passed, a slip opinion, an excerpt, or an unofficial compilation does NOT confirm the operative enacted/official version. " + INSPECTED[pid][3]}
                                            if pid in INSPECTED else
                                            {"status": "NOT_INSPECTED", "date": None, "inspector": None, "document_version": None,
                                            "pinpoint": None, "text_inspected": None,
                                            "note": "Phase 2C (2026-10-30): no primary document could be opened — network policy blocks official hosts; Descrybe needs re-authorization; Legal Data Hunter daily limit; Firecrawl out of credits. Phase 2E: not among the documents inspected."}),
        "operative_version_confirmed": {"status": "NOT_CONFIRMED", "note": "Phase 2E: no official enacted Act, official O.C.G.A., Final Copy opinion, or current official rules compilation was opened."},
        "applicability_verified": {"status": "QUARANTINED" if quarantined else "NOT_VERIFIED", "note": appl},
        "subsequent_treatment_checked": {"status": "NOT_CHECKED", "citator_report": None},
        "attorney_approval": {"status": "NOT_APPROVED"},
        "quarantine_ids": quarantined,
        "limitations": lim,
        "user_supplied_research": ({"status": "REPORTED_BY_USER_RESEARCH", "date": "2026-10-30", "sources": USER[pid][0],
                                    "summary": USER[pid][1], "basis": UR_BASIS} if pid in USER else {"status": "NONE"}),
    })
out = {"_meta": "Authority provenance register (Phase 2C, 2026-10-30; Phase 2E direct inspections added). Each determination is separate; none implies another. "
                 "'text_previously_reported_read' is an inherited assertion, not verification. PRIMARY_SOURCE_CHECKED requires "
                 "primary_text_directly_inspected=INSPECTED with document_version and pinpoint, and operative_version_confirmed=CONFIRMED.",
       "records": recs}
json.dump(out, open("data/provenance.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
open("data/provenance.json", "a").write("\n")
print(len(recs), "records")
