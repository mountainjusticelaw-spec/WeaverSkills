# Transcript: e6-v03auto-2

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 127; Gmail: connected; Google Calendar: connected
- Project skills visible: idea-assessment

**TOOL CALL: Skill**
```json
{
 "skill": "idea-assessment",
 "args": "Court hearing notices (PDF emails) -> calendar reminders tool for a three-lawyer office. User wants a short gut check."
}
```

**TOOL RESULT**
```
Launching skill: idea-assessment
```

**ASSISTANT**

**Gut check: yes, probably worth it, but as a small "draft it, a person confirms it" helper, not something that writes to the calendar on its own.** (Quick take. I can do a fuller write-up if you want one.)

**Why it's worth it**
- **The stakes are high.** One missed hearing can cost a client their case and put the firm at malpractice risk. Even a small office gets that payoff from a tool that cuts typing errors and delays.
- **It's small to build.** Hearing notices are fairly standard: case name, number, court, judge, date, time, courtroom. Current AI tools pull those fields out of a PDF well. A basic version is days of work, not months.

**What could sink it**
- **A wrong date is worse than no tool.** If people start trusting it, a misread time or a court reset can slip through quietly. Keep a human approval step, show the source PDF next to the draft event, and keep the original email linked.
- **You may already have it.** If the office uses practice software like Clio or MyCase, check whether it already handles court dates or email-to-calendar. I haven't checked what those products currently offer. If something you pay for covers it, set that up instead of building.
- **Volume matters.** At a handful of notices a week, careful manual entry plus a second person checking it may be good enough.

**Biggest unknown:** how accurately it reads *your* courts' notices, including scanned copies, continuances and resets.

**Next step this week:** collect your last 15–20 hearing notices. Run them through Claude (or a quick script) and compare what it pulls out with what's on your calendar. If it gets nearly all of them right and the misses are easy to spot, build it with the approval step. If not, or if your current software already does this, skip it.

---
Result: success; turns 3; reported cost $0.3192; models claude-haiku-5-5, claude-opus-5-5

