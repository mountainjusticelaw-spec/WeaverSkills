#!/bin/bash
# Build the skill sets the runs install into scratch projects.
# Usage: [WORK=dir] harness/setup_skillsets.sh REPO_ROOT [WORK_DIR]   (WORK_DIR, else $WORK, else <pilot>/work)
#   eng    = systematic-debugging, verification-before-completion, test-driven-development at the repository's checked-out revision
#   idea03 = idea-assessment at the checked-out revision (0.3.0 when this pilot ran, main 0ed0dbc)
#   idea02 = idea-assessment 0.2.0 from commit 885b537
set -euo pipefail
REPO="$(cd "$1" && pwd)"; PILOT="$(cd "$(dirname "$0")/.." && pwd)"; WORK="${2:-${WORK:-$PILOT/work}}"
rm -rf "$WORK/skillsets"; mkdir -p "$WORK/skillsets/eng" "$WORK/skillsets/idea03" "$WORK/skillsets/idea02"
for s in systematic-debugging verification-before-completion test-driven-development; do
  cp -R "$REPO/skills/engineering/$s" "$WORK/skillsets/eng/"
done
cp -R "$REPO/skills/consulting/idea-assessment" "$WORK/skillsets/idea03/"
git -C "$REPO" archive 885b537 skills/consulting/idea-assessment | tar -x -C "$WORK/skillsets/idea02" --strip-components=2
echo "skill sets ready in $WORK/skillsets"
