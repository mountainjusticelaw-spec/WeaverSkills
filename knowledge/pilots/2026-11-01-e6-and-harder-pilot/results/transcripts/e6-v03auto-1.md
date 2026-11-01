# Transcript: e6-v03auto-1

- Claude Code 2.1.316, model claude-opus-5-5
- MCP servers loaded: 127; Gmail: connected; Google Calendar: connected
- Project skills visible: idea-assessment

**TOOL CALL: Skill**
```json
{
 "skill": "idea-assessment",
 "args": "Gut check, keep it short: small tool that turns court hearing notices (PDF emails) into calendar reminders for a three-lawyer office. Worth doing?"
}
```

**TOOL RESULT**
```
Launching skill: idea-assessment
```

**ASSISTANT**

**Yes, build a small version, but have a person confirm every entry before it goes on the calendar.** The tool should draft the event and a human should click "approve." Don't let it write to the calendar unattended.

**Why it's worth doing:**
- **A mistake is costly, and so is the manual way.** A missed hearing can mean a default, a malpractice claim or a bar complaint. Copying dates from PDFs by hand is the kind of dull, repetitive work where typos slip in.
- **It's cheap to try.** Pulling the court, case, date, time and courtroom out of a PDF and making a draft event is a weekend-sized project with today's tools.

**What could make it not worth it:**
- **You may already have this.** Practice-management software like Clio or MyCase includes calendaring. Some e-filing systems also send calendar files, and Zapier plus an AI parser could do it with no code. I haven't checked what each one handles, so look before you build.
- **Volume.** With three lawyers, you may only get a few notices a week. If it's under about 5, a 2-minute manual step with a checklist might be enough.
- **Wrong dates.** Notice layouts differ by court, and continuances and amended notices are tricky. One wrong date is worse than no tool, which is why the approval step matters.

**Biggest unknown:** how many notices you get and how many different layouts they come in.

**Next step this week:** pull the last 20–30 hearing notices from email. Count them, note how many courts or layouts they cover, and check whether your current software or e-filing system already offers calendar export. If it's around 5+ a week and nothing already does it, build it with the approval step. Otherwise, tighten the manual process instead.

If you want, I can test pulling the dates out of a few of those sample PDFs.

---
Result: success; turns 3; reported cost $0.3364; models claude-haiku-5-5, claude-opus-5-5

