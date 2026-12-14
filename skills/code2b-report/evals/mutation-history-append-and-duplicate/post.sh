#!/usr/bin/env bash
set -eu
mkdir -p docs/history && cp -R "$SRC/logs/diff_mutations" docs/history/
git add docs/history && git commit -q -m "Add mutation history"
