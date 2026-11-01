#!/bin/bash
# One headless Claude Code run in a fresh scratch project. Args: id fixture(none|name) skillset(none|name) mcp(strict|default) promptfile prefix
set -u
P="$(cd "$(dirname "$0")" && pwd)"; id="$1"; fixture="$2"; skillset="$3"; mcp="$4"; promptfile="$5"; prefix="${6:-}"
d="$P/runs/$id"; rm -rf "$d"; mkdir -p "$d"
[ "$fixture" != none ] && cp -R "$P/fixtures/$fixture/." "$d/"
[ "$skillset" != none ] && mkdir -p "$d/.claude/skills" && cp -R "$P/skillsets/$skillset/." "$d/.claude/skills/"
(cd "$d" && git init -q . && git add -A && git -c user.name=p -c user.email=p@example.com commit -qm fixture --allow-empty)
prompt="${prefix}$(cat "$promptfile")"
flags=(); [ "$mcp" = strict ] && flags=(--strict-mcp-config)
(cd "$d" && timeout 900 claude -p "$prompt" --output-format stream-json --verbose --max-turns 40 "${flags[@]}" \
   --allowedTools "Bash" "Read" "Edit" "Write" "Glob" "Grep" "Skill" > "$P/runs/$id.jsonl" 2> "$P/runs/$id.err")
echo "$id exit=$?"
