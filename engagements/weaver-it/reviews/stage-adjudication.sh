#!/bin/sh
# Rebuild the folders omitted from the sequence-adjudication bundle, in a scratch copy.
# Usage: sh stage-adjudication.sh <repo-root> <empty-scratch-dir>
set -eu
if [ "$#" -ne 2 ]; then
  echo "usage: $0 <repo-root> <empty-scratch-dir>" >&2; exit 2
fi
R="$1"; D="$2"
A="$R/engagements/weaver-it/reviews/2026-11-25-sequence-adjudication"
K="$R/skills/engineering/weaver-it"
if [ ! -d "$A" ] || [ ! -d "$K" ]; then
  echo "error: $R is not a WeaverSkills checkout with the weaver-it records" >&2; exit 2
fi
if [ -z "$D" ] || [ ! -d "$D" ]; then
  echo "error: scratch folder '$D' must already exist" >&2; exit 2
fi
D=$(cd "$D" && pwd -P); RR=$(cd "$R" && pwd -P)
if [ "$D" = "/" ] || [ -n "$(ls -A "$D")" ]; then
  echo "error: scratch folder must be empty and must not be /" >&2; exit 2
fi
case "$D/" in "$RR"/*) echo "error: scratch folder must be outside the repository" >&2; exit 2;; esac
cp -R "$A"/. "$D"/
# baseline/: the whole v0.1.0 package
mkdir -p "$D/baseline/weaver-it" "$D/baseline/tests"
cp -R "$R/engagements/weaver-it/release-v0.1.0"/. "$D/baseline"/
rm -f "$D/baseline/SHA256SUMS"
cp -R "$K/SKILL.md" "$K/agents" "$K/references" "$K/scripts" "$D/baseline/weaver-it"/
for f in "$K"/tests/*.py; do
  sed "s#parents\[1\]/'scripts'#parents[1]/'weaver-it'/'scripts'#" "$f" > "$D/baseline/tests/$(basename "$f")"
done
# snapshot/: the v0.1.0 scripts
mkdir -p "$D/snapshot/WeaverIT/weaver-it/scripts"
cp "$K"/scripts/*.py "$D/snapshot/WeaverIT/weaver-it/scripts"/
# compatibility/: the candidate scripts with the v0.1.0 tests
mkdir -p "$D/compatibility/weaver-it/scripts" "$D/compatibility/tests"
cp "$D"/candidate/*.py "$D/compatibility/weaver-it/scripts"/
cp "$D"/baseline/tests/*.py "$D/compatibility/tests"/
