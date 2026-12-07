#!/usr/bin/env bash
set -eu
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
GIT_COMMITTER_DATE="2026-11-30T11:00:00+00:00" git commit -q --amend --only -m "DEMO-517: Add shipping fees"
cp "$SRC/wip/budget.py" src/shop/limits.py
# The recorded environment must match the machine running the case, so the
# reuse check is about the snapshot identity and not a fixture/host mismatch.
OSNAME="$(uname -s | tr '[:upper:]' '[:lower:]')"
PYV="$(python3 -c 'import sys;print("%d.%d"%sys.version_info[:2])')"
for m in .code2b/hardener/runs/*/manifest.json; do
  sed -i.bak -e "s/\"os\": \"linux\"/\"os\": \"$OSNAME\"/" -e "s/\"python\": \"3.14\"/\"python\": \"$PYV\"/" "$m" && rm -f "$m.bak"
done
