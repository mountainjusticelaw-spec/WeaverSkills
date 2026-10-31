# Skills

Each skill lives at `skills/<category>/<skill-name>/` with a `SKILL.md` whose frontmatter `name` equals `<skill-name>`. Every skill folder must have a matching entry in `/catalog.json`, and every catalog entry must point to a skill folder; `scripts/validate.py` enforces both.

Categories are lowercase, hyphenated, and may evolve. Start new skills from `templates/skill/`.
