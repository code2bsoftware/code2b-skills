#!/usr/bin/env bash
# Copies the case fixture, makes it a git repo with one baseline commit,
# then applies changes/ (if any) as uncommitted work.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
if [ -d "$SRC/changes" ]; then cp -R "$SRC/changes/." .; fi
mkdir -p gh-mock
cp -R "$SRC/gh-mock/." gh-mock/
printf 'gh-mock/\n' >> .git/info/exclude
