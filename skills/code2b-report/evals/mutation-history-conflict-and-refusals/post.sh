#!/usr/bin/env bash
set -eu
mkdir -p docs/history && cp -R "$SRC/logs/full_mutations" docs/history/
git add docs/history && git commit -q -m "Add full mutation history"
