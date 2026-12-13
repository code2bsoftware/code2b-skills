#!/usr/bin/env bash
# Pushes the branch to a local bare remote, so every existing commit counts as pushed.
set -eu
git init -q --bare "$PWD/.git/eval-remote.git"
git remote add origin "$PWD/.git/eval-remote.git"
git push -q -u origin main demo-328-currency 2>/dev/null
mkdir -p docs && cp "$SRC/handoff/"*.md docs/
