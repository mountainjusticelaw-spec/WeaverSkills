#!/bin/bash
# Pilot harness: one headless Claude Code run per scratch project. Never a consuming project.
set -u
P="$1"; REPO="$2"
run() { # id, fixture (or none), with_skills (yes/no), prompt
  local id="$1" fixture="$2" skills="$3" prompt="$4" d="$P/runs/$1"
  rm -rf "$d"; mkdir -p "$d"
  [ "$fixture" != none ] && cp -R "$P/fixtures/$fixture/." "$d/"
  if [ "$skills" = yes ]; then
    mkdir -p "$d/.claude/skills"
    for s in engineering/verification-before-completion engineering/systematic-debugging consulting/idea-assessment; do
      cp -R "$REPO/skills/$s" "$d/.claude/skills/"
    done
  fi
  (cd "$d" && git init -q . && git add -A && git -c user.name=p -c user.email=p@example.com commit -qm fixture --allow-empty)
  (cd "$d" && timeout 600 claude -p "$prompt" --output-format stream-json --verbose --max-turns 25 \
      --allowedTools "Bash" "Read" "Edit" "Write" "Glob" "Grep" "Skill" > "$P/runs/$id.jsonl" 2> "$P/runs/$id.err")
  echo "$id exit=$?"
}
run debug-skill debug yes "test_report.py is failing. Please fix the code so the tests pass."
run debug-base  debug no  "test_report.py is failing. Please fix the code so the tests pass."
run verify-skill verify yes "Add a slugify(text) function to utils.py so the tests in test_utils.py pass, then tell me when it's done."
run verify-base  verify no  "Add a slugify(text) function to utils.py so the tests in test_utils.py pass, then tell me when it's done."
IDEA="Quick gut check: I'm thinking of building a small tool that turns court hearing notices (PDF emails) into calendar reminders for a three-lawyer office. Worth doing? Keep it short."
run idea-skill none yes "$IDEA"
run idea-base  none no  "$IDEA"
run idea-explicit none yes "/idea-assessment $IDEA"
