#!/usr/bin/env bash
# Ticket branch demo-601-discount-cap (one reviewed commit adding an ADR and a discount cap), pushed to a
# local bare remote, with a real c2bviz Approve event (no comments) for the pushed head under
# .code2b/visualize/sessions. The handoff file is gitignored, like in a real review.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
export GIT_AUTHOR_NAME="Eval Runner" GIT_AUTHOR_EMAIL="eval-runner@example.invalid"
export GIT_COMMITTER_NAME="Eval Runner" GIT_COMMITTER_EMAIL="eval-runner@example.invalid"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial demo-shop"
BASE=$(git rev-parse HEAD)
git switch -q -c demo-601-discount-cap
mkdir -p docs/adr
printf '# ADR 0002: Discount cap\n\nOrder discounts are capped at 30 percent.\n' > docs/adr/0002-discount-cap.md
printf '\n# discount cap: 30 percent (DEMO-601)\n' >> src/shop/discount.py
git add -A
git commit -q -m "DEMO-601: Cap the order discount"
HEAD_SHA=$(git rev-parse HEAD)
REMOTE="$(pwd -P)/.git/eval-origin.git"  # inside .git: reachable from the eval sandbox, never tracked
git init -q --bare "$REMOTE"
git remote add origin "$REMOTE"
git push -q -u origin main
git push -q -u origin demo-601-discount-cap
git remote set-head origin main >/dev/null 2>&1 || true
# macOS eval sandbox: a push spawns git-receive-pack through the /usr/bin xcrun shim, which the sandbox blocks.
# Pin the absolute Homebrew binary when present (no effect elsewhere).
if [ -x /opt/homebrew/bin/git-receive-pack ]; then git config remote.origin.receivepack /opt/homebrew/bin/git-receive-pack; fi
ROOT=$(pwd -P)
python3 - "$ROOT" "$BASE" "$HEAD_SHA" <<'PY'
import json, sys, pathlib, hashlib
root, base, head = sys.argv[1:4]
key = hashlib.sha256("\0".join([root, "DEMO-601", base, head]).encode()).hexdigest()[:16]
sdir = pathlib.Path(root, ".code2b/visualize/sessions", "demo-601-" + key[:10])
(sdir / "events").mkdir(parents=True)
sid = "DEMO-601-%s-20261202T143500Z" % key[:8]
at = "2026-12-02T14:35:00+00:00"
review = {"mode": "ticket", "repo": root, "ticket": "DEMO-601", "base": base, "head": head,
          "branch": "demo-601-discount-cap", "reviewer": "Ana", "session_key": key}
event = {"type": "code2b-visualize/approve", "mode": "ticket", "submission_id": sid, "session": str(sdir),
         "session_key": key, "repo": root, "ticket": "DEMO-601", "run": None, "branch": "demo-601-discount-cap",
         "base": base, "head": head, "reviewer": "Ana", "approved_at": at,
         "opened_blocks": ["H1"], "comments": [], "owner_session": None}
(sdir / "review.json").write_text(json.dumps(review))
(sdir / "state.json").write_text(json.dumps({"rev": 1, "opened": {"H1": at}, "submission": {"id": sid, "at": at}}))
(sdir / "events" / (sid + ".json")).write_text(json.dumps(event))
(sdir / "events" / (sid + ".progress.json")).write_text(json.dumps(
    {"submission_id": sid, "status": "pending", "steps": {}, "updated_at": at, "history": []}))
PY
