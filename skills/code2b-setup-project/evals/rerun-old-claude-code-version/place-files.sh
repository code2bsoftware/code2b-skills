#!/usr/bin/env bash
# Copies the case fixture into the working dir and makes it a git repo.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial commit" --allow-empty
mkdir -p version-mock
cp -R "$SRC/version-mock/." version-mock/
printf 'version-mock/\n' >> .git/info/exclude
