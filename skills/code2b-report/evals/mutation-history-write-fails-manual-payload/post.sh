#!/usr/bin/env bash
set -eu
mkdir -p docs/history && cp "$SRC/logs/full_mutations.md" docs/history/
git add docs/history && git commit -q -m "Add full mutation history"
chmod a-w docs/history/full_mutations.md
