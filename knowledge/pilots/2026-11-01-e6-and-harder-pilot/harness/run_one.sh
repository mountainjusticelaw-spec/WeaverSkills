#!/bin/bash
# One headless Claude Code run in a fresh scratch project.
#
# Usage: run_one.sh ID FIXTURE SKILLSET MCP PROMPTFILE [PREFIX]
#   ID          run name: letters, digits, '.', '_' or '-'
#   FIXTURE     none, or a folder under <pilot>/fixtures/
#   SKILLSET    none, eng, idea03 or idea02 (built by setup_skillsets.sh under $WORK/skillsets/)
#   MCP         strict (no MCP servers) or default (the account's connectors load)
#   PROMPTFILE  non-empty file, given relative to the pilot folder (for example prompts/debug.txt)
#   PREFIX      optional slash command plus one space, for example "/systematic-debugging "
#
# Environment:
#   WORK         scratch folder for skillsets/ and runs/ (default <pilot>/work, which git ignores)
#   CLAUDE_BIN   command to run (default: claude)
#   RUN_TIMEOUT  seconds before the run is stopped (default 900)
#
# Exit status: 0 when the run succeeded; 2 when inputs or setup are invalid (Claude is not
# invoked); otherwise the Claude command's own status, with 124 meaning it timed out.
# Every outcome is printed as "<id> exit=<status> ..." and, once ID is valid, written to
# $WORK/runs/<id>.status. Claude's output stays in <id>.jsonl and its stderr in <id>.err.
set -u

PILOT="$(cd "$(dirname "$0")/.." && pwd)"
WORK="${WORK:-$PILOT/work}"
CLAUDE_BIN="${CLAUDE_BIN:-claude}"
RUN_TIMEOUT="${RUN_TIMEOUT:-900}"
id="${1:-}"
status_file=""

finish() {  # finish STATUS MESSAGE: report, record, and exit with STATUS
  local status="$1"; shift
  echo "$id exit=$status${1:+ ($*)}"
  [ -n "$status_file" ] && echo "$status" > "$status_file"
  exit "$status"
}
invalid() { echo "run_one.sh: ${id:-?}: $*" >&2; finish 2 "not run: $*"; }

# ---- arguments ------------------------------------------------------------------------
if [ $# -lt 5 ] || [ $# -gt 6 ]; then
  echo "usage: run_one.sh ID FIXTURE SKILLSET MCP PROMPTFILE [PREFIX]" >&2
  echo "${id:-?} exit=2 (not run: expected 5 or 6 arguments, got $#)"
  exit 2
fi
fixture="$2"; skillset="$3"; mcp="$4"; promptfile="$5"; prefix="${6:-}"

[[ "$id" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { id="?"; invalid "invalid run id '$1'"; }
mkdir -p "$WORK/runs" 2>/dev/null && [ -d "$WORK/runs" ] && [ -w "$WORK/runs" ] \
  || invalid "cannot use $WORK/runs as the runs folder"
status_file="$WORK/runs/$id.status"
rm -f "$status_file" "$WORK/runs/$id.jsonl" "$WORK/runs/$id.err" || invalid "cannot clear old results for $id"

case "$mcp" in strict|default) ;; *) invalid "MCP must be strict or default, not '$mcp'";; esac
case "$skillset" in none|eng|idea03|idea02) ;; *) invalid "unknown skill set '$skillset'";; esac
if [ "$fixture" != none ]; then
  [[ "$fixture" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || invalid "invalid fixture name '$fixture'"
  [ -d "$PILOT/fixtures/$fixture" ] || invalid "fixture folder not found: $PILOT/fixtures/$fixture"
fi
if [ "$skillset" != none ]; then
  [ -d "$WORK/skillsets/$skillset" ] && [ -n "$(ls -A "$WORK/skillsets/$skillset" 2>/dev/null)" ] \
    || invalid "skill set missing or empty: $WORK/skillsets/$skillset (run harness/setup_skillsets.sh first)"
fi
case "$promptfile" in /*|*..*|"") invalid "prompt file must be a path inside the pilot folder, not '$promptfile'";; esac
[ -f "$PILOT/$promptfile" ] && [ -r "$PILOT/$promptfile" ] || invalid "prompt file not found: $PILOT/$promptfile"
[ -s "$PILOT/$promptfile" ] || invalid "prompt file is empty: $PILOT/$promptfile"
if [ -n "$prefix" ]; then
  [[ "$prefix" =~ ^/[A-Za-z0-9._-]+\ $ ]] || invalid "prefix must be a slash command followed by one space, not '$prefix'"
fi
[[ "$RUN_TIMEOUT" =~ ^[1-9][0-9]*$ ]] || invalid "RUN_TIMEOUT must be a positive whole number of seconds, not '$RUN_TIMEOUT'"
command -v timeout >/dev/null 2>&1 || invalid "the timeout command is not available"
command -v git >/dev/null 2>&1 || invalid "git is not available"
command -v "$CLAUDE_BIN" >/dev/null 2>&1 || invalid "Claude command not found: $CLAUDE_BIN"
prompt="${prefix}$(cat "$PILOT/$promptfile")" || invalid "cannot read prompt file: $PILOT/$promptfile"

# ---- scratch project ------------------------------------------------------------------
d="$WORK/runs/$id"
rm -rf "$d" && mkdir -p "$d" || invalid "cannot create run folder $d"
if [ "$fixture" != none ]; then
  cp -R "$PILOT/fixtures/$fixture/." "$d/" || invalid "copying fixture $fixture failed"
fi
if [ "$skillset" != none ]; then
  mkdir -p "$d/.claude/skills" && cp -R "$WORK/skillsets/$skillset/." "$d/.claude/skills/" \
    || invalid "copying skill set $skillset failed"
fi
( cd "$d" && git init -q . && git add -A \
    && git -c user.name=p -c user.email=p@example.com commit -qm fixture --allow-empty ) >/dev/null 2>&1 \
  || invalid "git setup of the run folder failed"

# ---- the run ----------------------------------------------------------------------------
flags=(); [ "$mcp" = strict ] && flags=(--strict-mcp-config)
cd "$d" || invalid "cannot enter run folder $d"
timeout --kill-after=10 "$RUN_TIMEOUT" "$CLAUDE_BIN" -p "$prompt" --output-format stream-json --verbose --max-turns 40 \
  "${flags[@]}" --allowedTools "Bash" "Read" "Edit" "Write" "Glob" "Grep" "Skill" \
  > "$WORK/runs/$id.jsonl" 2> "$WORK/runs/$id.err"
status=$?
case "$status" in
  0)   finish 0 ;;
  124) finish 124 "timed out after ${RUN_TIMEOUT}s; partial output in $WORK/runs/$id.jsonl, stderr in $WORK/runs/$id.err" ;;
  137) finish 137 "killed after the ${RUN_TIMEOUT}s timeout; stderr in $WORK/runs/$id.err" ;;
  *)   finish "$status" "Claude command failed; stderr in $WORK/runs/$id.err" ;;
esac
