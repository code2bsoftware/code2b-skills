#!/usr/bin/env bash
set -eu
mkdir -p docs/history && cp "$SRC/logs/diff_mutations.md" docs/history/
git add docs/history && git commit -q -m "Add mutation history"
