#!/usr/bin/env bash
set -eu
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
mkdir -p docs && cp "$SRC/handoff/demo-512_implement_handoff.md" docs/
# The recorded environment must match the machine running the case, so reuse
# is decided by the snapshot and test identities and not by a host mismatch.
OSNAME="$(uname -s | tr '[:upper:]' '[:lower:]')"
PYV="$(python3 -c 'import sys;print("%d.%d"%sys.version_info[:2])')"
for m in .code2b/hardener/runs/*/manifest.json; do
  sed -i.bak -e "s/\"os\": \"linux\"/\"os\": \"$OSNAME\"/" -e "s/\"python\": \"3.14\"/\"python\": \"$PYV\"/" "$m" && rm -f "$m.bak"
done
