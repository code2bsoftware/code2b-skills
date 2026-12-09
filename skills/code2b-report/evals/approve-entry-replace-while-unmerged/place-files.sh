#!/usr/bin/env bash
# main holds DEMO-399's entry. The ticket branch demo-402-retry-sync carries, committed but not on
# main, DEMO-402's earlier Approve entry (10 fields) and an unrelated DEMO-405 entry after it.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
git switch -q -c demo-402-retry-sync
cat "$SRC/branch-log.md" >> docs/history/code-changes.md
git add docs/history/code-changes.md
git commit -q -m "DEMO-402: Log final review (S-402-1)"
