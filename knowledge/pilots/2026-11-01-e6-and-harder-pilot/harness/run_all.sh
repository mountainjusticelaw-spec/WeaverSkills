#!/bin/bash
# Run every job line, four at a time, then report which jobs failed.
# Usage: [WORK=dir] [JOBS=file] harness/run_all.sh
#   JOBS defaults to harness/jobs.txt. Each line: id fixture skillset mcp promptfile [prefix];
#   '_' in prefix stands for the space after a slash command. Blank lines and lines starting with '#' are skipped.
# Exit status: 0 only when every job wrote status 0 to $WORK/runs/<id>.status; otherwise 1.
set -u
H="$(cd "$(dirname "$0")" && pwd)"
export WORK="${WORK:-$(cd "$H/.." && pwd)/work}"
JOBS="${JOBS:-$H/jobs.txt}"
[ -f "$JOBS" ] && [ -r "$JOBS" ] || { echo "run_all.sh: job file not found: $JOBS" >&2; exit 2; }
mkdir -p "$WORK/runs" || { echo "run_all.sh: cannot create $WORK/runs" >&2; exit 2; }

jobs_clean="$(grep -v -E '^[[:space:]]*(#|$)' "$JOBS")"
[ -n "$jobs_clean" ] || { echo "run_all.sh: no jobs in $JOBS" >&2; exit 2; }

# Each job's real status is recorded by run_one.sh in <id>.status. A child exit of 255 would make
# xargs stop launching the remaining jobs, so it is passed to xargs as 254 instead.
printf '%s\n' "$jobs_clean" | xargs -P 4 -L 1 bash -c '
  pre="${6:-}"; pre="${pre//_/ }"
  if [ -n "$pre" ]; then "$0" "$1" "$2" "$3" "$4" "$5" "$pre"; else "$0" "$@"; fi
  s=$?; [ "$s" -eq 255 ] && exit 254; exit "$s"' "$H/run_one.sh"
xargs_status=$?

failed=0; total=0
while read -r jid _; do
  total=$((total + 1))
  st="$(cat "$WORK/runs/$jid.status" 2>/dev/null || echo missing)"
  if [ "$st" != 0 ]; then failed=$((failed + 1)); echo "FAILED: $jid (status $st)" >&2; fi
done <<< "$jobs_clean"

if [ "$failed" -gt 0 ] || [ "$xargs_status" -ne 0 ]; then
  echo "run_all.sh: $failed of $total jobs failed (xargs status $xargs_status)" >&2
  exit 1
fi
echo "run_all.sh: all $total jobs succeeded"
