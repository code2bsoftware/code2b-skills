#!/usr/bin/env bash
# Commits the demo-shop baseline on main and the reviewed DEMO-301 checkpoint on its
# branch, and pushes both to a local bare repository. `origin` has a github.com URL
# that Git rewrites to the bare repository, so nothing leaves this machine.
# Dates are fixed, so the commit IDs are reproducible.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
export GIT_AUTHOR_DATE="2026-12-21T10:00:00+00:00" GIT_COMMITTER_DATE="2026-12-21T10:00:00+00:00"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git config commit.gpgsign false
git config push.negotiate false
git add -A
git commit -q -m "Initial demo-shop"
BASE=$(git rev-parse HEAD)
git checkout -q -b demo-301-currency
cp -R "$SRC/changes/." .
git add src test
git commit -q -m "DEMO-301: Add formatPriceWithCurrency" -m "Adds formatPriceWithCurrency(cents, currencyCode) with unit tests."
REVIEWED=$(git rev-parse HEAD)
sed -i.bak "s/@BASE@/$BASE/; s/@REVIEWED@/$REVIEWED/" docs/demo-301_implement_handoff.md
rm docs/demo-301_implement_handoff.md.bak
git init -q --bare .git/eval-origin.git
git remote add origin https://github.com/demo/demo-shop.git
git config "url.$(pwd -P)/.git/eval-origin.git.insteadOf" https://github.com/demo/demo-shop.git
git push -q origin main
git push -q -u origin demo-301-currency
# A log-only commit on top of the reviewed checkpoint.
cp -R "$SRC/log-commit/." .
git add docs/history
git commit -q -m "DEMO-301: Log mutation history (diff-20261221T090000Z-3010aa01 record 01)"
git push -q origin demo-301-currency
HEAD_SHA=$(git rev-parse HEAD)
# The recorded pass, the saved PR text and the watcher state, as the real scripts write them.
mkdir -p .code2b/visualize/passed .code2b/review
cat > ".code2b/visualize/passed/demo-301-${REVIEWED:0:12}.json" <<JSON
{"mode": "ticket", "ticket": "DEMO-301", "run": null, "head": "$REVIEWED", "base": "$BASE", "recorded_at": "2026-12-21T10:05:00+00:00"}
JSON
cp "$SRC/pr-body.md" .code2b/review/DEMO-301-pr-body.md
cat > .code2b/review/DEMO-301-pr.json <<JSON
{
  "last_command": "coderabbit",
  "last_outcome": "skipped",
  "branch": "demo-301-currency",
  "head": "$HEAD_SHA",
  "pr": {
    "number": 57,
    "url": "https://github.com/demo/demo-shop/pull/57"
  },
  "check": {
    "id": 101,
    "conclusion": "skipped",
    "title": "Path filters excluded 1 file from this review",
    "url": "https://github.com/demo/demo-shop/runs/1"
  },
  "updated_at": "2026-12-21T10:40:00Z"
}
JSON
# Test stand-ins.
cp -R "$SRC/gh-mock" gh-mock
chmod +x gh-mock/gh
printf 'gh-mock/\n' >> .git/info/exclude
cp -R "$SRC/coderabbit-mock" coderabbit-mock
sed -i.bak "s/@HEAD@/$HEAD_SHA/g; s/@REVIEWED@/$REVIEWED/g" coderabbit-mock/state.json
rm coderabbit-mock/state.json.bak
printf 'coderabbit-mock/\n' >> .git/info/exclude
