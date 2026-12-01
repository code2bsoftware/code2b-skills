#!/usr/bin/env bash
set -eu
cp -R "$SRC/ticket/." .
git add src/shop/budget.py tests/test_budget.py
GIT_AUTHOR_DATE="2026-12-01T09:00:00+00:00" GIT_COMMITTER_DATE="2026-12-01T09:00:00+00:00" git commit -q -m "DEMO-521: Customer budget checks"
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
mkdir -p docs && cp "$SRC/handoff/demo-521_implement_handoff.md" docs/
