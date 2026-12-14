#!/usr/bin/env bash
# Copies the fixture and makes it a git repo: `main` holds DEMO-399's entry file in docs/history/code-changes/, the
# ticket branch demo-401-currency-format has no DEMO-401 entry yet (logtool ticket-entry: append).
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
git switch -q -c demo-401-currency-format
