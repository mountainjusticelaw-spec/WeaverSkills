import importlib.util, sys
spec = importlib.util.spec_from_file_location("cap", "/home/claude/review-work/r2/tools/cap.py"); cap = importlib.util.module_from_spec(spec); spec.loader.exec_module(cap)
checks = [
 ("C76_anderson", "should not be sustained unless (1) the allegations of the complaint disclose with certainty", "501"),
 ("C76_anderson", "all pleadings are to be construed most favorably to the party who filed them", "501"),
 ("C77_georgiacarry", "is reviewed de novo", "28"),
 ("C78_pfeiffer", "Each party has a duty to present his best case on a motion for summary judgment", "(none in row)"),
 ("C78_pfeiffer", "absent special circumstances, an appellate court need not consider arguments raised for the first time on appeal", "(none in row)"),
 ("C78_pfeiffer", "a party who bears the burden of proof at trial must present the trial court with the facts", "(none in row)"),
 ("C79_dodd", "have been applied for a considerable number of years", "835-839"),
 ("C79_dodd", "Which course to pursue must be left to the appellate court", "835-839"),
 ("C79_dodd", "the Court of Appeals did not abuse its discretion in applying", "835-839"),
 ("C80_bac", "a defendant does not need to disprove every aspect of a plaintiff", "316"),
 ("C80_bac", "A defendant who will not bear the burden of proof at trial need not affirmatively disprove", "316"),
 ("C80_bac", "cannot rest on its pleadings, but rather must point to specific evidence", "316"),
 ("C81_miller", "may not rely upon an absence of evidence in the record disproving the affirmative defense", "644"),
 ("C81_miller", "A defendant also may prevail on summary judgment", "643 (as SMG cites it)"),
 ("C84_early", "but if it is raised by motion, or by special plea in connection with the answer or by motion for summary judgment there is no waiver", "655"),
 ("C84_early", "by failing to raise this issue in the trial court, MiMedx itself has waived this issue on appeal", "656"),
 ("C85_mcdonough", "has not been formally pleaded is immaterial if the issue was tried by express or implied consent", "514-515"),
 ("C86_phillips", "unless the pretrial order is modified at or before trial, a party may not advance theories or offer evidence", "318-320"),
 ("C86_phillips", "application should be made to the trial judge either before or during the trial", "318-320"),
 ("C86_phillips", "indicate that it was untimely", "318-320"),
 ("C86_phillips", "such attorney arguments are not considered to be evidence", "318-320"),
 ("C88_gapacific", "are treated as admissions in judicio and, if not withdrawn, are conclusive of the facts contained therein", "501"),
 ("C88_gapacific", "merely the opinion or conclusion of the pleader", "501"),
 ("C92_prophecy", "this rule must necessarily be applied to summary judgment proceedings", "28-29"),
 ("C92_prophecy", "this is a rule for construing testimony separate from those rules allocating burdens of proof", "28-29"),
 ("C92_prophecy", "On summary judgment this is a question for the judge to decide", "30"),
 ("C92_prophecy", "The burden rests upon the party giving the contradictory testimony to offer a reasonable explanation", "30"),
 ("C93_thompson", "eliminate all portions of a party's self-contradictory testimony that are favorable to, and left unexplained by, that party", "851"),
 ("C93_thompson", "This Court has never applied the Prophecy rule to the testimony of a non-party witness", "851"),
 ("C94_aldworth", "to permit a party to obtain only a new trial on appeal if she prevails on a claim that the evidence was insufficient", "(none in row)"),
]
for name, phrase, rowpin in checks:
    pg, ctx = cap.page_of(name, phrase)
    print(f"{name:18s} row pin {rowpin:22s} scan page {pg!s:5s} | {phrase[:70]}")
