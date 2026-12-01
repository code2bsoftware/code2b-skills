#!/usr/bin/env bash
set -eu
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
GIT_COMMITTER_DATE="2026-11-30T11:00:00+00:00" git commit -q --amend --only -m "DEMO-517: Add shipping fees"
cp "$SRC/wip/budget.py" src/shop/limits.py
