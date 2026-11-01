#!/bin/bash
# One headless Claude Code run in a fresh scratch project.
# Args: id fixture(none|name) skillset(none|eng|idea03|idea02) mcp(strict|default) promptfile(relative to the pilot folder) [prefix]
# Environment: WORK (default <pilot>/work) holds skillsets/ (from setup_skillsets.sh) and receives runs/.
set -u
PILOT="$(cd "$(dirname "$0")/.." && pwd)"; WORK="${WORK:-$PILOT/work}"
id="$1"; fixture="$2"; skillset="$3"; mcp="$4"; promptfile="$5"; prefix="${6:-}"
d="$WORK/runs/$id"; rm -rf "$d"; mkdir -p "$d"
[ "$fixture" != none ] && cp -R "$PILOT/fixtures/$fixture/." "$d/"
if [ "$skillset" != none ]; then
  [ -d "$WORK/skillsets/$skillset" ] || { echo "$id: missing $WORK/skillsets/$skillset; run harness/setup_skillsets.sh first" >&2; exit 2; }
  mkdir -p "$d/.claude/skills" && cp -R "$WORK/skillsets/$skillset/." "$d/.claude/skills/"
fi
(cd "$d" && git init -q . && git add -A && git -c user.name=p -c user.email=p@example.com commit -qm fixture --allow-empty)
prompt="${prefix}$(cat "$PILOT/$promptfile")"
flags=(); [ "$mcp" = strict ] && flags=(--strict-mcp-config)
(cd "$d" && timeout 900 claude -p "$prompt" --output-format stream-json --verbose --max-turns 40 "${flags[@]}" \
   --allowedTools "Bash" "Read" "Edit" "Write" "Glob" "Grep" "Skill" > "$WORK/runs/$id.jsonl" 2> "$WORK/runs/$id.err")
echo "$id exit=$?"
