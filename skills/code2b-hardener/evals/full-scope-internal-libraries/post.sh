#!/usr/bin/env bash
set -eu
git tag v1.4.0
cp -R "$SRC/release/." .
git add -A
GIT_AUTHOR_DATE="2026-11-25T10:00:00+00:00" GIT_COMMITTER_DATE="2026-11-25T10:00:00+00:00" git commit -q -m "Add free-shipping threshold"
