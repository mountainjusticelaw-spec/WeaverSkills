"""Check that each quotation a reviewer relied on appears in the source file the reviewer downloaded.
Matching is on letters and digits only (case-folded), so spacing, quote marks and hyphenation do not matter.
Run with: python3 -I quotecheck.py <dir of sources>
"""
import json, re, sys, pathlib, hashlib, unicodedata

src = pathlib.Path(sys.argv[1])

def norm(s):
    return re.sub(r"[^a-z0-9]+", "", unicodedata.normalize("NFKC", s).lower())

def load(name):
    p = src / name
    raw = p.read_text(encoding='utf-8', errors='replace')
    meta = ''
    if name.endswith('.json'):
        try:
            d = json.loads(raw)
        except Exception as e:
            return raw, f'(json parse failed: {e})'
        cites = ', '.join(c.get('cite', '') for c in d.get('citations', []) if isinstance(c, dict))
        meta = f"{d.get('name_abbreviation') or d.get('name', '?')} | {cites} | decided {d.get('decision_date', '?')}"
        ops = d.get('casebody', {}).get('opinions', []) if isinstance(d.get('casebody'), dict) else []
        kinds = [(o.get('type'), (o.get('author') or '').strip()) for o in ops]
        meta += f" | opinions: {kinds}"
        text = ' '.join(o.get('text', '') for o in ops) or raw
        return text, meta
    return raw, meta

checks = [
 ('wh.txt', 'Williams v. Harvey', [
   'a contemporaneous objection must be made at the time an alleged violation of a ruled-upon motion in limine occurs at trial',
   'whether during the presentation of evidence or in opening statements or arguments made by counsel before the factfinder',
   'in order to preserve the error for appeal',
   'if the opposing party violates the terms of the initial ruling, objection must be made when the evidence is offered',
   'All the Justices concur, except Peterson, J., disqualified',
 ]),
 ('mcdowell.json', 'McDowell v. Hartzog', [
   'Objections made at charge conferences before the charge is given do not preserve charging issues for appellate review',
 ]),
 ('pearson.json', 'Pearson v. Tippmann Pneumatics', [
   'A party in a civil case generally must present written requests for jury instructions and complain of the giving or failure to give an instruction before the jury returns its verdict in order to preserve the issue for appeal',
   'induced error based on a charge specifically requested by counsel or the acquiescence of counsel in the giving of a charge provides no ground for reversal',
 ]),
 ('uscr.txt', 'Uniform Superior Court Rules', [
   'shall be permitted upon written request made in a separate pleading bearing the caption of the case and entitled',
   'not later than five (5) days after the time for response',
   'not later than 30 days after service of the motion',
   'at the commencement of trial, unless otherwise provided by pre-trial order',
   'Including Amendments Received Through April 9, 2026',
 ]),
 ('neely.txt', 'Neely v. Parsell', [
   'nothing remained pending in the trial court',
   'within 30 days of the judgment becoming final by the dismissal of the Parsells',
   'it was the Parsells, and not Neely, who caused the non-final order to become final',
   'Decided: September 9, 2026',
   'All the Justices concur',
   'S26G1095',
 ]),
 ('smg.txt', 'SMG Construction Services v. Cook', [
   'also may prevail on summary judgment by presenting undisputed evidence that establishes an affirmative defense',
   'All the Justices concur, except Peterson, C.J., and Ellington and McMillian, JJ., who dissent',
   'I am authorized to state that Chief Justice Peterson and Justice Ellington join in this dissent',
   'S25G0389',
 ]),
 ('aldworth.json', 'Aldworth Co. v. England', [
   'should be interpreted to permit a party to obtain only a new trial on appeal',
   'All the Justices concur',
 ]),
 ('coxnix.json', 'Cox Enterprises v. Nix', [
   'no less than 30 days within which to submit his own evidence',
   'but instead submitted his own material',
 ]),
 ('avion.json', 'Thompson v. Avion Systems', [
   'If the trial court considered such matters, then the motion is for summary judgment',
 ]),
 ('rtt.json', 'Ga. Dept. of Labor v. RTT Associates', [
   'The burden of demonstrating a waiver of sovereign immunity rests upon the party asserting it',
 ]),
 ('mcconnell.json', 'McConnell v. Dept. of Labor', [
   'a threshold determination',
 ]),
 ('rivera.json', 'Rivera v. Washington', [
   'may hear evidence and make relevant factual findings to decide the threshold issue',
 ]),
 ('eckles.json', 'Eckles v. Atlanta Technology Group', [
   'only a licensed attorney is authorized to represent a corporation in a proceeding in a court of record',
   'including any proceeding that may be transferred to a court of record from a court not of record',
   'our holding is applicable to corporate representation only',
 ]),
 ('winzer.json', 'Winzer v. EHCA Dunwoody', [
   'the rationale and holding of Eckles should, and does, apply to limited liability companies',
 ]),
 ('peachtree.json', 'Peachtree Plastics v. Verhine', [
   'an amendable defect',
 ]),
 ('rainier.json', 'Rainier Holdings v. Tatum', [
   'was in default as a matter of law',
 ]),
 ('covington.json', 'Covington Square Assocs. v. Ingles Markets', [
   'prevents a trial court from ever determining that a claimant is entitled to attorney fees as a matter of law',
   'a trial court is not authorized to grant summary judgment in favor of a claimant therefor',
   'where it sits as the trier of fact',
 ]),
 ('srm.txt', 'SRM Group v. Travelers', [
   'regardless of whether the independent claim is permissive or compulsory',
   'unless he prevails on his independent claim',
 ]),
 ('little.json', 'Little v. Walker', [
   'the payment of costs in the dismissed suit is a precondition to the filing of the second suit',
   'does not act as an adjudication on the merits',
 ]),
 ('daugherty.json', 'Daugherty v. Norville Industries', [
   'after a good faith inquiry',
 ]),
 ('claussen.json', 'DOT v. Claussen Paving', [
   'those words do not deny to a defendant who has moved for a directed verdict at the close of the plaintiff',
   'the opportunity to move for judgment notwithstanding the verdict on the grounds presented in his motion for directed verdict',
 ]),
 ('wedereit.json', 'BAC Home Loans v. Wedereit', [
   'must demonstrate that there is no genuine issue of material fact',
 ]),
 ('laus.json', "Lau's Corp. v. Haskins", [
   "A defendant who will not bear the burden of proof at trial need not affirmatively disprove the nonmoving party's case",
   'the nonmoving party cannot rest on its pleadings, but rather must point to specific evidence giving rise to a triable issue',
 ]),
 ('miller.json', 'Miller v. Turner Broadcasting', [
   'may not rely upon an absence of evidence in the record disproving the affirmative defense',
 ]),
 ('pfeiffer.json', 'Pfeiffer v. Ga. DOT', [
   'Each party has a duty to present his best case on a motion for summary judgment',
 ]),
 ('blackwell.json', 'Blackwell v. Sutton', [
   'A motion for reconsideration, unlike those for new trial, in arrest of judgment, and for judgment notwithstanding the verdict, does not toll the 30-day period',
 ]),
 ('bellcohran.json', 'Bell v. Cohran', [
   'is not in and of itself directly appealable',
 ]),
 ('t4_6.txt', 'O.C.G.A. tit. 5 ch. 6 (official supplement text)', [
   'All final judgments, that is to say, where the case is no longer pending in the court below, except as provided in Code Section 5-6-35',
 ]),
 ('t9_41.txt', 'O.C.G.A. 9-11-41 (official supplement text)', [
   'before the sixtieth day following the date the opposing party serves an answer',
   'operates as an adjudication upon the merits',
   'shall first pay',
 ]),
 ('t9_12.txt', 'O.C.G.A. 9-11-12 (official supplement text)', [
   'if a further pleading is permitted',
 ]),
]

ok = bad = 0
for fname, label, quotes in checks:
    p = src / fname
    if not p.exists():
        print(f'MISSING FILE {fname} ({label})'); bad += len(quotes); continue
    text, meta = load(fname)
    n = norm(text)
    h = hashlib.sha256(p.read_bytes()).hexdigest()[:16]
    print(f'\n== {label}  [{fname}; sha256 {h}; {len(text):,} chars]')
    if meta: print('   ' + meta[:300])
    for q in quotes:
        found = norm(q) in n
        ok += found; bad += (not found)
        print(f"   {'FOUND  ' if found else 'NOT FOUND'}  {q[:110]}")
print(f'\nTOTAL: {ok} found, {bad} not found')
