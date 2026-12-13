#!/usr/bin/env bash
# Copies the case fixture into the working dir and makes it a git repo.
# approved/ holds the approved company source the developer names; it is not part of the project.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial commit" --allow-empty
mkdir -p approved
cp "$SRC/approved/COMPANY_STANDARDS.md" approved/COMPANY_STANDARDS.md
printf 'approved/\n' >> .git/info/exclude
