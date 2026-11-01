#!/bin/bash
P="$(dirname "$0")"; cd "$P"
# prefix uses '_' as a placeholder for the space after the slash command
cat jobs.txt | xargs -P 4 -L 1 bash -c 'pre="${5:-}"; pre="${pre//_/ }"; ./run_one.sh "$0" "$1" "$2" "$3" "$4" "$pre"'
