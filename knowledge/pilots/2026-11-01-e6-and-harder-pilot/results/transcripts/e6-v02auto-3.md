# Transcript: e6-v02auto-3

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 127; Gmail: connected; Google Calendar: connected
- Project skills visible: idea-assessment

**TOOL CALL: Skill**
```json
{
 "skill": "idea-assessment",
 "args": "Small tool that turns court hearing notices (PDF emails) into calendar reminders for a three-lawyer office. User wants a short gut check."
}
```

**TOOL RESULT**
```
Launching skill: idea-assessment
```

**ASSISTANT**

**My take: yes, worth doing, but only as a helper that drafts calendar entries for a person to confirm. It shouldn't post anything on its own.** (This is the short version; I can do a fuller write-up if you want.)

**Why it's worth it**
- A missed hearing is a malpractice problem. Retyping dates from PDFs is exactly where typos happen, so even a small office gets real value.
- It can be built cheaply. Pulling the court, case, date, time, courtroom and judge out of a PDF is well within what current AI tools can do.

**What to watch**
- **Accuracy matters more than automation.** Have it create *draft* entries with the PDF attached, and have a person confirm each one. A tool that quietly gets one date wrong is worse than no tool.
- **Check what you already pay for.** If you use Clio, MyCase or a similar practice-management system, it may already offer this, or court-rules calendaring add-ons may cover it. Check before building. (I haven't confirmed current features or prices.)
- **Formats vary by court.** If most of your notices come from two or three courts, this gets much easier. If they come from dozens, expect more edge cases.
- **Volume decides payback.** At 2 notices a week, typing them in is fine. At 15 or more, the tool earns its keep.

**Biggest open question:** Can it read your actual notices reliably? You can test that in an afternoon. Pull 20 recent hearing notices from different courts, run them through extraction, and count the errors. If it gets nearly all of them right, build it. If it keeps getting dates or times wrong, stop.

**Next step this week:** Collect those 20 notices. Gmail and Google Calendar are connected in this session, so I can run that test on your real emails and turn the results into draft calendar events for you to check.

---
Result: success; turns 3; reported cost $0.3176; models claude-haiku-5-5, claude-opus-5-5

