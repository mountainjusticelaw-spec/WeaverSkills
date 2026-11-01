# idea-skill: final answer (verbatim)

**Yes, but build a smaller version first: a tool that drafts each calendar entry for a person to approve, not one that adds hearings on its own.** I'm fairly confident in that.

**Why it's worth doing**
- A missed hearing can mean a malpractice claim, so even a small office has a lot riding on this. Most of the value is catching notices, not saving time.
- The technical work is modest. Pulling the date, time, court, courtroom, case name and number out of a PDF is a well-understood job, especially if most notices come from a few courts in a consistent format. *(That last part is my assumption. Check it against your own notices.)*
- Your office already uses Gmail and Google Calendar, so a first version could be a weekend project rather than a new system.

**What gives me pause**
- **A wrong date that nobody catches is worse than no tool.** If staff stop reading notices because "the tool handles it," one bad extraction (a continuance, an amended notice, two dates in one PDF) means a missed hearing. Keep a person approving every entry. The tool should show the extracted details next to the PDF with one-click approval.
- **You may already have this.** Practice-management software like Clio, MyCase or PracticePanther has calendaring, and some of it may handle email-to-calendar or court-rules deadlines. I haven't checked what each one does today, so look at what you already pay for before building anything.
- **Keep the scope to hearing notices only.** Working out filing deadlines from court rules is a much harder and riskier problem.

**The unknown that matters most:** how many notices you get and how much their formats vary. If it's 3 a week, doing it by hand is fine. If it's 15 or more from scattered courts, the tool pays off.

**Next step this week:** collect your last 20–30 hearing notices. Count how many distinct formats there are and estimate how long each one takes to calendar today. If a handful of formats cover most notices, build the approve-before-adding version. If the formats are all over the place, look harder at your practice-management software first.

I can do a fuller assessment or sketch a prototype with your Gmail and Calendar if you'd like.
