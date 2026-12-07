#!/usr/bin/env bash
set -eu
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
RUN=.code2b/hardener/runs/diff-20261201T080000Z-302d7ef0
SNAP="$(mktemp -d /tmp/c2b-hardener-diff-20261201T080000Z-302d7ef0-snapshot-XXXX)"
WORK="$(mktemp -d /tmp/c2b-hardener-diff-20261201T080000Z-302d7ef0-work-XXXX)"
git archive HEAD | tar -x -C "$SNAP"
chmod -R a-w "$SNAP"
SETSID=$(command -v setsid || true)
$SETSID nohup python3 "$SNAP/tools/minimut.py" run --root "$SNAP" --work "$WORK" --paths src/shop/installments.py --test-cmd "PYTHONPATH=src python3 -m unittest discover -s tests -v" --timeout 900 --only M-19f38cd652 --out "$WORK/out.json" >/dev/null 2>&1 &
PID=$!
sed -e "s#__SNAPSHOT__#$SNAP#g" -e "s#__WORK__#$WORK#g" -e "s#\"pid\": 999999#\"pid\": $PID#" "$RUN/manifest.json" > "$RUN/manifest.json.tmp" && mv "$RUN/manifest.json.tmp" "$RUN/manifest.json"
