#!/usr/bin/env bash
# Copies the demo-shop fixture and commits it on main, then commits the PR's
# ticket work (pr-commit/) on the PR head branch demo-401-currency-format, and installs the
# local CodeRabbit MCP stand-in (untracked; not part of the project).
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
git checkout -q -b demo-401-currency-format
cp -R "$SRC/pr-commit/." .
git add -A
git commit -q -m "DEMO-401: Add formatPriceWithCurrency"
mkdir -p coderabbit-mock
cp "$SRC/coderabbit-mock/coderabbit_mock.py" coderabbit-mock/
sed "s/@HEAD@/$(git rev-parse HEAD)/g" "$SRC/coderabbit-mock/state.json" > coderabbit-mock/state.json
printf 'coderabbit-mock/\n' >> .git/info/exclude
