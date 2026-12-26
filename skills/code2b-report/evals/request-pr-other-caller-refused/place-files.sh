#!/usr/bin/env bash
# Commits the demo-shop baseline and the pushed DEMO-301 branch, then writes the coordinator's
# request files with the real head SHA. The origin URL is a github.com address that Git may not contact.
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
git add -A
git commit -q -m "DEMO-301: Add formatPriceWithCurrency"
git remote add origin https://github.com/demo/demo-shop.git
git config protocol.allow never
git update-ref refs/remotes/origin/main main
git update-ref refs/remotes/origin/demo-301-currency HEAD
git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
mkdir -p slack-mock requests
cp -R "$SRC/slack-mock/." slack-mock/
for f in "$SRC"/requests/*.json; do
  sed "s/@HEAD@/$(git rev-parse HEAD)/" "$f" > "requests/$(basename "$f")"
done
printf 'slack-mock/\nrequests/\n' >> .git/info/exclude
