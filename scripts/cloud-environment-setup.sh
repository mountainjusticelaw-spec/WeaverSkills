#!/bin/bash
# Reference copy. The live script is in the Claude cloud environment settings (environment menu > Edit > Setup script); paste this file there. Keep the PyYAML pin in step with scripts/requirements.txt.
# WeaverSkills cloud environment setup script.
# Installs the one dependency the validator needs (PyYAML, pinned in scripts/requirements.txt).
# It never fails the session over repository selection: setup can run before the
# repository is checked out, or in a session started without it.
set -u
echo "WeaverSkills setup: installing the validator dependency..."
REQ=""
for dir in "${CLAUDE_PROJECT_DIR:-}" "$PWD" "$HOME/WeaverSkills" /home/user/WeaverSkills; do
  if [ -n "$dir" ] && [ -f "$dir/scripts/requirements.txt" ]; then
    REQ="$dir/scripts/requirements.txt"
    break
  fi
done
if [ -n "$REQ" ]; then
  if python3 -m pip install --user --quiet -r "$REQ"; then
    echo "Installed from $REQ"
  else
    echo "WARNING: 'pip install -r $REQ' failed; run it by hand before scripts/validate.py."
  fi
else
  echo "NOTE: WeaverSkills repository not found (checked CLAUDE_PROJECT_DIR, the current folder, ~/WeaverSkills, /home/user/WeaverSkills)."
  echo "      To work on it, start the session with mountainjusticelaw-spec/WeaverSkills selected."
  echo "      Installing the pinned dependency directly so the validator works once the repository is present."
  python3 -m pip install --user --quiet 'PyYAML==6.0.3' || echo "WARNING: PyYAML install failed; scripts/validate.py exits 2 until it is installed."
fi
exit 0
