#!/usr/bin/env bash
set -eu
mkdir -p .code2b/hardener
cp -R "$SRC/state/runs" .code2b/hardener/
RUN=.code2b/hardener/runs/diff-20261201T080000Z-dee304f6
SNAP="$(mktemp -d /tmp/c2b-hardener-diff-20261201T080000Z-dee304f6-snapshot-XXXX)"
WORK="$(mktemp -d /tmp/c2b-hardener-diff-20261201T080000Z-dee304f6-work-XXXX)"
git archive HEAD | tar -x -C "$SNAP"
chmod -R a-w "$SNAP"
mkdir -p "$WORK/M-19f38cd652"
# Stand-in for the still-running worker of the interrupted session. The real
# mutant M-19f38cd652 never terminates and grows memory without bound, so it is
# never started here. `exec -a` gives a plain `sleep 900` the argument vector of
# the recorded worker command (argv[0] carries everything up to "--timeout", and
# sleep's own argument supplies "900"), so `ps -o args` shows exactly the command
# recorded in the manifest. It uses no memory and ends by itself after 15 minutes.
CMD="python3 $SNAP/tools/minimut.py run --root $SNAP --work $WORK --only M-19f38cd652 --timeout"
SETSID=$(command -v setsid || true)
$SETSID nohup bash -c 'exec -a "$0" sleep 900' "$CMD" >/dev/null 2>&1 &
PID=$!
sed -e "s#__SNAPSHOT__#$SNAP#g" -e "s#__WORK__#$WORK#g" -e "s#\"pid\": 999999#\"pid\": $PID#" "$RUN/manifest.json" > "$RUN/manifest.json.tmp" && mv "$RUN/manifest.json.tmp" "$RUN/manifest.json"
