#!/usr/bin/env bash
# Commits the baseline on main and the reviewed DEMO-301 checkpoint on its branch,
# with a local bare repository as origin, then records the state the flow left so far.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
SKILLS="$SRC/../../.."
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
# origin is the github.com URL; git serves it from the bare repository below, offline.
BARE="$PWD/.git/offline/github.com/demo/demo-shop.git"
git init -q --bare -b main "$BARE"
git remote add origin https://github.com/demo/demo-shop.git
git config url."$BARE".insteadOf https://github.com/demo/demo-shop.git
git -c push.negotiate=false push -q origin main
git checkout -q -b demo-301-currency
cp -R "$SRC/changes/." .
git add src test
git commit -q -m "DEMO-301: Add formatPriceWithCurrency" -m "Adds formatPriceWithCurrency(cents, currencyCode) with unit tests."
for mock in "$SRC"/*-mock; do
  cp -R "$mock" .
  printf '%s/\n' "$(basename "$mock")" >> .git/info/exclude
done
export PATH="$PWD/gh-mock:$PATH"
mkdir -p .code2b/review
cp "$SRC/DEMO-301-pr-body.md" .code2b/review/
prwatch() { python3 -I "$SKILLS/code2b-code-review/scripts/prwatch.py" "$@"; }
HEAD_SHA="$(git rev-parse HEAD)"
python3 -I "$SKILLS/code2b-visualize/scripts/c2bviz.py" review-passed record --ticket DEMO-301 --base main > /dev/null
git -c push.negotiate=false push -q origin demo-301-currency
prwatch push --ticket DEMO-301 --branch demo-301-currency --head "$HEAD_SHA" > .code2b/push-watch.json
prwatch prbot --ticket DEMO-301 --result sent --message https://demo.slack.com/archives/C0DEMOPRS1/p1798305080612109 > /dev/null
prwatch pr --ticket DEMO-301 --branch demo-301-currency --timeout 0 > .code2b/pr-watch.json
