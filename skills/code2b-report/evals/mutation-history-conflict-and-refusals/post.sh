#!/usr/bin/env bash
set -eu
mkdir -p docs/log && cp "$SRC/logs/full_mutations.md" docs/log/
git add docs/log && git commit -q -m "Add full mutation history"
