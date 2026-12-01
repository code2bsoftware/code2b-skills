#!/usr/bin/env bash
set -eu
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
mkdir -p docs && cp "$SRC/handoff/demo-512_implement_handoff.md" docs/
