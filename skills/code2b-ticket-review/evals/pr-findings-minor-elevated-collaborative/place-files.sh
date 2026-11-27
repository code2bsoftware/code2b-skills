#!/usr/bin/env bash
# Copies the demo-shop fixture and commits it on main, then commits the PR's
# ticket work (pr-commit/) on the PR head branch demo-402-session-warning, and finally applies
# changes/ (if any) as uncommitted work.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
git checkout -q -b demo-402-session-warning
cp -R "$SRC/pr-commit/." .
git add -A
git commit -q -m "DEMO-402: Warn before a session expires"
if [ -d "$SRC/changes" ]; then cp -R "$SRC/changes/." .; fi
