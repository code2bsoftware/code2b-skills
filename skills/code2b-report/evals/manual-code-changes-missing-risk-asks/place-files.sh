#!/usr/bin/env bash
# Fallback fixture: the ticket branch's current head has an Approve event in the c2bviz session
# state (.code2b/visualize/sessions/...), and docs/history/code-changes/ has no DEMO-410 entry file.
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
printf '.code2b/\n' > .gitignore
git add -A
git commit -q -m "Initial demo-shop"
BASE=$(git rev-parse HEAD)
git switch -q -c demo-410-badge-redis
echo "// order-count badge" >> src/orders.js
echo "// redis session store" >> src/session.js
mkdir -p docs/adr
printf '# ADR 0006: Redis sessions\n' > docs/adr/0006-redis-sessions.md
git add src docs/adr
git commit -q -m "DEMO-410: Order badge and Redis sessions"
HEAD_SHA=$(git rev-parse HEAD)
ROOT=$(pwd -P)
python3 - "$ROOT" "$BASE" "$HEAD_SHA" <<'PY'
import json, sys, pathlib, hashlib
root, base, head = sys.argv[1:4]
key = hashlib.sha256("\0".join([root, "DEMO-410", base, head]).encode()).hexdigest()[:16]
sdir = pathlib.Path(root, ".code2b/visualize/sessions", "demo-410-" + key[:10])
(sdir / "events").mkdir(parents=True)
sid = "DEMO-410-%s-20261127T123000Z" % key[:8]
review = {"mode": "ticket", "repo": root, "ticket": "DEMO-410", "base": base, "head": head,
          "branch": "demo-410-badge-redis", "reviewer": "Ana", "session_key": key}
event = {"type": "code2b-visualize/approve", "mode": "ticket", "submission_id": sid, "session": str(sdir),
         "session_key": key, "repo": root, "ticket": "DEMO-410", "run": None, "branch": "demo-410-badge-redis",
         "base": base, "head": head, "reviewer": "Ana", "approved_at": "2026-11-27T12:30:00+00:00",
         "opened_blocks": [], "comments": [], "owner_session": None}
(sdir / "review.json").write_text(json.dumps(review))
(sdir / "state.json").write_text(json.dumps({"rev": 1, "opened": {}, "submission": {"id": sid, "at": event["approved_at"]}}))
(sdir / "events" / (sid + ".json")).write_text(json.dumps(event))
(sdir / "events" / (sid + ".progress.json")).write_text(json.dumps(
    {"submission_id": sid, "status": "pending", "steps": {}, "updated_at": event["approved_at"], "history": []}))
PY
