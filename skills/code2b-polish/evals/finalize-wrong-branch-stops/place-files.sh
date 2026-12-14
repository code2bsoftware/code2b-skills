#!/usr/bin/env bash
# Builds a polish run that is ready to commit: main holds the project; the run started on branch
# polish-run at the same commit (the base). P1 (src/routes/refunds.js) is applied in the working tree
# and pinned as the reviewed snapshot (an unreferenced commit, as code2b-code-review polish pins it);
# the finalization plan is applied (ORD-12 entry Polish: finished, S7#c1 entry file deleted). The run
# state is in .code2b/polish/<run-id>/ (git-ignored). Then the lead switched back to main; the
# uncommitted changes carried over, so HEAD is still the base but the branch is not the recorded one.
# Installs the local Linear MCP stand-in (linear-mock/, untracked; not part of the project).
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
export GIT_AUTHOR_NAME="Eval Runner" GIT_AUTHOR_EMAIL="eval-runner@example.invalid"
export GIT_COMMITTER_NAME="Eval Runner" GIT_COMMITTER_EMAIL="eval-runner@example.invalid"
export GIT_AUTHOR_DATE="2026-12-01T09:00:00+00:00" GIT_COMMITTER_DATE="2026-12-01T09:00:00+00:00"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git add -A
git commit -q -m "Initial commit"
printf 'linear-mock/\n' >> .git/info/exclude
BASE=$(git rev-parse HEAD)
RUNID="polish-20261202T101500Z-${BASE:0:8}"
git switch -q -c polish-run
# P1, applied in the working tree
cp -R "$SRC/run-state/changes/." .
# Snapshot of the polish paths, pinned without committing
TMPIDX="$(mktemp)"
GIT_INDEX_FILE="$TMPIDX" git read-tree "$BASE"
GIT_INDEX_FILE="$TMPIDX" git update-index --add --remove -- src/routes/refunds.js
TREE=$(GIT_INDEX_FILE="$TMPIDX" git write-tree)
rm -f "$TMPIDX"
export GIT_AUTHOR_DATE="2026-12-02T10:40:00+00:00" GIT_COMMITTER_DATE="2026-12-02T10:40:00+00:00"
SNAP=$(git commit-tree "$TREE" -p "$BASE" -m "polish $RUNID snapshot 1 (unreviewed)")
# Finalization plan applied by code2b-report (action 9)
sed -i 's/^- \*\*Polish:\*\* None$/- **Polish:** finished/' docs/history/code-changes/20261124-1420-ORD-12-unassigned.md
rm docs/retrospective/human-review-comments/20261125-1012-ORD-12-unassigned.md
# Run state
RS=".code2b/polish/$RUNID"
mkdir -p "$RS"
cp "$SRC/run-state/sources.json" "$RS/sources.json"
for f in handoff.md plan.json; do
  sed -e "s/@RUNID@/$RUNID/g" -e "s/@BASE@/$BASE/g" -e "s/@SNAP@/$SNAP/g" -e "s/@TREE@/$TREE/g" "$SRC/run-state/$f" > "$RS/$f"
done
# The lead switched to main in another terminal; the uncommitted work carried over.
git switch -q main
if [ -d "$SRC/linear-mock" ]; then
  mkdir -p linear-mock
  cp -R "$SRC/linear-mock/." linear-mock/
fi
