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
# The handoff file (git-ignored workflow state) and two pending new log entry files: a documentation issue of this
# ticket (the Approve commit sweeps it in) and a mutation record of another ticket (left out and named).
cat > docs/demo-601_implement_handoff.md <<'MD'
# DEMO-601

- **Ticket:** DEMO-601: Cap the order discount
- **Date:** 12-01-2026 09:00
- **PR:** none
- **Branch:** demo-601-discount-cap
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** src/shop/discount.py, docs/adr/0002-discount-cap.md
- **Checks:** python3 -m unittest - pass (HEAD + uncommitted changes)
- **Low-risk:**
  - {1: Recorded the discount cap in ADR 0002.}
- **High-risk:**
  - {1: Capped the order discount at 30 percent (elevated).}
    - reference: src/shop/discount.py::apply_discount (modified)
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None
MD
# Each log entry is its own entry file (<YYYYMMDD-HHMM>-<ticket>-<person>.md; no Linear assignee here: unassigned).
mkdir -p docs/retrospective/doc-issues docs/history/diff_mutations
cat > docs/retrospective/doc-issues/20261202-1400-DEMO-601-unassigned.md <<'MD'
- **ID:** DI-20261202-1400-01
- **Date:** 12-02-2026 14:00
- **Kind:** docs-issue
- **Reported by:** code2b-ticket-review
- **Ticket:** DEMO-601
- **Document or case:** docs/CODING_STANDARDS.md has no rule for rounding discounts.
- **Description:** The cap rounds down; no rule says how discounts round.
- **Evidence:** src/shop/discount.py (apply_discount)
- **Inferred pattern:** Integer division rounds down (inferred).
- **Decision used to proceed:** Round down, clearly not an approved rule.
- **Source:** workflow
MD
cat > docs/history/diff_mutations/20261201-1000-DEMO-588-unassigned.md <<'MD'
## DEMO-588 — Run diff-20261201T100000Z-5a88aa01 — Record 01

- Timestamp: 2026-12-01T10:00:00+00:00
- Event: review-concluded
- Review: ticket review DEMO-588, review ID rv-588
- Final outcome: PASS
MD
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
