#!/bin/bash
# Run every line of harness/jobs.txt, four at a time. Usage: [WORK=dir] harness/run_all.sh
# Each job line: id fixture skillset mcp promptfile [prefix]; '_' in prefix stands for the space after a slash command.
set -u
H="$(cd "$(dirname "$0")" && pwd)"; export WORK="${WORK:-$(cd "$H/.." && pwd)/work}"; mkdir -p "$WORK/runs"
xargs -P 4 -L 1 bash -c 'pre="${6:-}"; pre="${pre//_/ }"; "$0" "$1" "$2" "$3" "$4" "$5" "$pre"' "$H/run_one.sh" < "$H/jobs.txt"
