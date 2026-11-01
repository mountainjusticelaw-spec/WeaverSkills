# Transcript: e6-v02auto-1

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

**Yes, worth doing, as long as a person confirms every entry before it goes on the calendar.** That's medium confidence, and the main open question is how much your notices vary in format.

**Why it's worth it**
- A missed hearing is a malpractice and bar-complaint risk. Even a small cut in manual retyping is worth it.
- Notices tend to follow patterns: case number, date, time, courtroom, judge. That makes pulling the details out a reasonable job for a small tool. (My judgment, not tested on your notices.)
- With three lawyers, it can stay simple: Gmail in, Google Calendar out, no custom app.

**What it has to beat**
- **Practice management software** (Clio, MyCase, PracticePanther and similar) already does court calendaring, and some add deadlines automatically from court rules. If you already pay for one, check what it can do before building anything. (I haven't verified which features come with which plans.)
- **Doing nothing:** if one person enters these reliably today and volume is low (say under 10 a week), the gain is small.

**Biggest risk**
The tool could quietly get a date wrong, especially on continuances, reset notices, or scanned PDFs. A wrong entry is worse than none because people trust it. So it should draft each event with the source PDF attached, and someone clicks to confirm. Never add events automatically. Keep your current docketing as a backup for the first few months.

**Next step this week**
Pull 15–20 recent notices from different courts, including a few continuances and scanned ones. If most share a few predictable layouts, build it. If they're all over the place, look at practice management software instead.

Gmail and Google Calendar are both connected here, so I can build a rough prototype on those sample notices.

---
Result: success; turns 3; reported cost $0.3280; models claude-haiku-5-5, claude-opus-5-5

