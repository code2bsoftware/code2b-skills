#!/usr/bin/env bash
# Copies the case fixture into the working dir and makes it a git repo.
# The initial commit has a fixed date, so the entry without a Date field gets a predictable
# git-blame date (20261102-0915) in the migration plan.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
GIT_AUTHOR_DATE="2026-11-02T09:15:00+0000" GIT_COMMITTER_DATE="2026-11-02T09:15:00+0000" \
  git commit -q -m "Initial commit" --allow-empty
