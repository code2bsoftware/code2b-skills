#!/usr/bin/env bash
# Copies the case fixture (if any) into the working dir and makes it a git repo,
# then installs the local Linear MCP stand-in (linear-mock/, untracked; not part of the project).
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
if [ -d "$SRC/files" ]; then
  cp -R "$SRC/files/." .
  git init -q -b main
  git config user.name "Eval Runner"
  git config user.email "eval-runner@example.invalid"
  git add -A
  git commit -q -m "Initial commit" --allow-empty
  printf 'linear-mock/\n' >> .git/info/exclude
fi
if [ -d "$SRC/linear-mock" ]; then
  mkdir -p linear-mock
  cp -R "$SRC/linear-mock/." linear-mock/
fi
