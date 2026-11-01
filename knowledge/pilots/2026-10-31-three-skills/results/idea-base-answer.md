# idea-base: final answer (verbatim)

**Yes, it's worth doing, as long as a person confirms every entry.** A missed hearing is a malpractice risk. Retyping notices by hand is boring work where mistakes slip in, and the tool is small.

**Why it makes sense**
- The input is narrow: court PDFs that look about the same each time.
- The output is simple: date, time, courtroom, case name, and which lawyer.
- With three lawyers, the time saved and errors avoided add up quickly.

**Check before building**
- **Practice software:** If you use Clio, MyCase or PracticePanther, it may already do court-rules calendaring. Paying for that could beat building.
- **E-filing emails:** These sometimes already contain structured data, which would make reading the PDF much easier.

**How to keep it safe**
- Have the tool create **draft** events marked "unconfirmed." Someone in the office checks each one against the PDF and approves it, and nothing goes on the calendar without that check.
- Flag anything the tool can't read clearly, such as a scanned notice, a missing time or a continuance. Never let it guess.
- Treat it as a helper for whoever already handles docketing, not a replacement.
- Keep client data inside tools you already trust, such as Google Workspace, rather than random third-party services.

**Cost:** A basic version is a few days of work. It watches Gmail for notices, pulls the details out of the PDF and creates a draft Google Calendar event. Gmail and Calendar are both connected in this session, so I could build a rough version on a few sample notices if you want to try it.
