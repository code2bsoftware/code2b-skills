#!/usr/bin/env bash
# Copies the case fixture into the working dir and makes it a git repo, then installs the
# local stand-ins (untracked; not part of the project).
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial commit" --allow-empty
for mock in linear-mock slack-mock answer-mock; do
  cp -R "$SRC/$mock" .
  printf '%s/\n' "$mock" >> .git/info/exclude
done
