"""Build a synthetic Georgia-style brief and three synthetic exhibits (no client material).

Every name, fact and citation pinpoint here is invented for testing a cite-checking tool.
"""
import sys, os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
W, H = letter


def para(c, text, y, x=72, width=90, size=12, lead=24):
    c.setFont("Times-Roman", size)
    words, line = text.split(), ""
    for w in words:
        if len(line) + len(w) + 1 > width:
            c.drawString(x, y, line); y -= lead; line = w
        else:
            line = (line + " " + w).strip()
    if line:
        c.drawString(x, y, line); y -= lead
    return y - 6


# --- the brief ---
c = canvas.Canvas(os.path.join(out, "Brief in Support of Motion to Suppress.pdf"), pagesize=letter)
y = H - 72
c.setFont("Times-Bold", 12)
c.drawCentredString(W / 2, y, "IN THE SUPERIOR COURT OF EXAMPLE COUNTY, STATE OF GEORGIA"); y -= 36
c.drawCentredString(W / 2, y, "STATE OF GEORGIA v. JOHN SAMPLE, Case No. 26-CR-0001"); y -= 36
c.drawCentredString(W / 2, y, "BRIEF IN SUPPORT OF MOTION TO SUPPRESS"); y -= 36
c.drawString(72, y, "INTRODUCTION"); y -= 30
y = para(c, "The officer stopped the vehicle without reasonable suspicion. (Ex. A at 2.) The stop lasted forty minutes. (Ex. A at 3.) "
            "The officer admitted he saw no traffic violation. (Hr'g Tr. 12:4-9.) The dispatch log shows no call. (DEF-000012.)", y)
c.drawString(72, y, "ARGUMENT"); y -= 30
y = para(c, "A traffic stop is a seizure and must rest on specific, articulable facts. See Doe v. State, 312 Ga. 45, 47, 879 S.E.2d 210 (2021). "
            "An officer's hunch is not enough. Roe v. State, 365 Ga. App. 100, 104, 880 S.E.2d 300 (2022). "
            "The Fourth Amendment applies to the States. Mapp v. Ohio, 367 U.S. 643, 655 (1961).", y)
y = para(c, "Georgia law requires the State to prove the lawfulness of a warrantless search. O.C.G.A. § 17-5-30(b). "
            "See also O.C.G.A. § 24-8-801. The suppression motion was timely under Uniform Superior Court Rule 31.1.", y)
y = para(c, "Because the stop was unlawful, all evidence obtained from it must be suppressed. Id. at 48.", y)
c.showPage()
y = H - 72
y = para(c, "Respectfully submitted this 1st day of December, 2026.", y)
c.drawString(72, y, "/s/ Pat Example"); y -= 18
c.drawString(72, y, "Georgia Bar No. 000000"); y -= 18
c.drawString(72, y, "Counsel for Defendant")
c.save()

# --- Ex. A: incident report, printed page numbers ---
c = canvas.Canvas(os.path.join(out, "Ex A Incident Report.pdf"), pagesize=letter)
for p in range(1, 5):
    y = para(c, f"Synthetic incident report, page {p}. Narrative text for testing only. " * 3, H - 72)
    c.setFont("Times-Roman", 10); c.drawCentredString(W / 2, 40, str(p))
    c.showPage()
c.save()

# --- Ex. B: hearing transcript pages 10-13 with numbered lines ---
c = canvas.Canvas(os.path.join(out, "Ex B Hearing Transcript.pdf"), pagesize=letter)
for p in range(10, 14):
    c.setFont("Courier", 11)
    c.drawRightString(W - 72, H - 50, str(p))
    for ln in range(1, 26):
        c.drawString(60, H - 80 - ln * 24, f"{ln:>2}")
        c.drawString(100, H - 80 - ln * 24, f"Q. Synthetic question on page {p} line {ln}?")
    c.showPage()
c.save()

# --- Ex. C: dispatch log with Bates stamps DEF-000010..13 ---
c = canvas.Canvas(os.path.join(out, "Ex C Dispatch Log.pdf"), pagesize=letter)
for i, b in enumerate(range(10, 14)):
    para(c, f"Synthetic dispatch log entry {i + 1}. No calls for service recorded.", H - 72)
    c.setFont("Helvetica", 9); c.drawRightString(W - 40, 30, f"DEF-{b:06d}")
    c.showPage()
c.save()
print("written to", out)
