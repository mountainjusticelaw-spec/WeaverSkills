"""Check that each fragment I quote in the report is in the saved scan text, and in which opinion."""
import json, pathlib, re, html, sys, unicodedata
sys.path.insert(0, '/home/claude/review-work/r2/tools')
from cap import norm, load, page_of
def loose(s):
    s = norm(s).lower()
    s = re.sub(r'[^a-z0-9§$ ]', '', s)
    return re.sub(r'\s+', ' ', s).strip()
CHECKS = {
 'C76_anderson': [
  "should not be sustained unless (1) the allegations of the complaint disclose with certainty",
  "(2) the movant establishes",
  "all pleadings are to be construed most favorably to the party who filed them, and all doubts",
  "resolved in the filing party's favor",
 ],
 'C77_georgiacarry': [
  "On appeal, a trial court's ruling on a motion to dismiss for failure to state a claim",
  "is reviewed de novo",
  "Northway v. Allen",
  "291 Ga. 227, 229",
  "should not be sustained unless (1) the allegations of the complaint disclose with certainty",
 ],
 'C78_pfeiffer': [
  "Each party has a duty to present his best case",
  "to produce whatever viable theory of recovery they might have or run the risk of an adjudication on the merits",
  "absent special circumstances, an appellate court need not consider arguments raised for the first time on appeal",
  "a party who bears the burden of proof at trial must present the trial court with the facts",
  "the non-movant may argue this ground",
  "regardless of whether the non-movant asserted an",
  "objection to the prima facie case",
 ],
 'C79_dodd': [
  "have been applied for a considerable number of years",
  "Which course to pursue must be left to the appellate court's discretion",
  "the Court of Appeals did not abuse its discretion",
  "I cannot agree with the majority's attempt to reconcile the right for any reason rule with the notion that an appellate court cannot affirm a trial court's ruling if it was based upon an erroneous legal theory",
  "I cannot agree with the majority's attempt to reconcile the right for any reason rule",
 ],
 'C80_bac': [
  "a defendant does not need to disprove every aspect of a plaintiff's case",
  "no evidence sufficient to create a jury issue on at least one essential element",
  "A defendant who will not bear the burden of proof at trial need not affirmatively disprove",
  "cannot rest on its pleadings, but rather must point to specific evidence",
  "261 Ga. at 491",
 ],
 'C81_miller': [
  "may not rely upon an absence of evidence in the record disproving the affirmative defense",
  "Ward v. Bergen",
  "277 Ga. App. 256, 260",
  "contributory negligence and assumption of the risk are affirmative defenses for which the defendants have the burden of proof",
  "Because the majority conflates the burden of proof in reviewing a defendant's motion for summary judgment",
 ],
 'C84_early': [
  "but if it is raised by motion, or by special plea in connection with the answer or by motion for summary judgment there is no waiver",
  "239 Ga. App. 596, 596-597",
  "by failing to raise this issue in the trial court, MiMedx itself has waived this issue on appeal",
 ],
 'C85_mcdonough': [
  "The fact that a defense, even an affirmative defense, has not been formally pleaded is immaterial if the issue was tried by express or implied consent",
  "Moore's Federal Practice",
  "15.13[2]",
 ],
 'C86_phillips': [
  "unless the pretrial order is modified at or before trial, a party may not advance theories or offer evidence that violate the terms",
  "application should be made to the trial judge either before or during the trial",
  "it was untimely",
  "attorney arguments are not considered to be evidence",
  "that the trial court was without power or authority to amend the pretrial order",
 ],
 'C88_gapacific': [
  "are treated as admissions in judicio and, if not withdrawn, are conclusive of the facts contained therein",
  "merely the opinion or conclusion of the pleader",
 ],
 'C92_prophecy': [
  "this is a rule for construing testimony separate from those rules allocating burdens of proof",
  "On summary judgment this is a question for the judge to decide",
  "The burden rests upon the party giving the contradictory testimony to offer a reasonable explanation, and whether this has been done is an issue of law for the trial judge",
 ],
 'C93_thompson': [
  "eliminate all portions of a party's self-contradictory testimony that are favorable to, and left unexplained by, that party",
  "(2) consider the remaining evidence in favor of the party opposing summary judgment",
  "This Court has never applied the Prophecy rule to the testimony of a non-party witness, and we decline",
  "applying the rule to the testimony of an",
  "expert witness",
 ],
 'C94_aldworth': [
  "to permit a party to obtain only a new trial on appeal if she prevails on a claim that the evidence was insufficient to sustain the verdict, but failed to move for a directed verdict on that ground at trial",
  "5-6-36",
  "9-11-50",
  "Judgment affirmed in part and reversed in part and case remanded with direction",
 ],
}
for name, frags in CHECKS.items():
    j, h = load(name)
    cb = j['casebody']
    print(f"== {name} | {[c['cite'] for c in j['citations']]} | judges: {cb.get('judges')}")
    ops = [(o['type'], o.get('author'), loose(o['text']), norm(o['text'])) for o in cb['opinions']]
    hm = loose(cb.get('head_matter') or '')
    for f in frags:
        lf = loose(f)
        where = [f"{t}/{a}" for t, a, lt, nt in ops if lf in lt]
        exact = [f"{t}" for t, a, lt, nt in ops if norm(f) in nt]
        if not where and lf in hm: where = ['head_matter']
        pg, ctx = page_of(name, f)
        print(f"   {'OK ' if where else 'MISSING'} exact={'y' if exact else 'n'} page={pg} in={where} :: {f[:90]}")
