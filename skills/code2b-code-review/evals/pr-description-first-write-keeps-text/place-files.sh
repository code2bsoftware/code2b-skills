#!/usr/bin/env bash
# Copies the case fixture, commits the baseline and the reviewed DEMO-301 checkpoint.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
git checkout -q -b demo-301-currency
cp -R "$SRC/changes/." .
git add src test
git commit -q -m "DEMO-301: Add formatPriceWithCurrency" -m "Adds formatPriceWithCurrency(cents, currencyCode) with unit tests."
mkdir -p gh-mock
cp -R "$SRC/gh-mock/." gh-mock/
printf 'gh-mock/\n' >> .git/info/exclude
