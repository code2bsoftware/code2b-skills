#!/usr/bin/env bash
# Builds the case repository: files/ committed on main, then each commits/NN-*/
# directory applied as one commit on the branch named in branch.txt (tree/ is
# overlaid, delete.txt lists paths to remove, message.txt is the commit message),
# then changes/ is overlaid as uncommitted work and post.sh (if any) runs.
# Dates are fixed so tree and commit IDs are reproducible.
set -eu
SRC="$(cd "$(dirname "$0")" && pwd)"
export GIT_AUTHOR_NAME="Eval Runner" GIT_AUTHOR_EMAIL="eval-runner@example.invalid"
export GIT_COMMITTER_NAME="Eval Runner" GIT_COMMITTER_EMAIL="eval-runner@example.invalid"
export GIT_AUTHOR_DATE="2026-11-20T09:00:00+00:00" GIT_COMMITTER_DATE="2026-11-20T09:00:00+00:00"
cp -R "$SRC/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
git config commit.gpgsign false
git add -A
git commit -q -m "Initial demo-shop"
if [ -d "$SRC/commits" ]; then
  git checkout -q -b "$(cat "$SRC/branch.txt")"
  n=0
  for c in "$SRC"/commits/*/; do
    n=$((n+1))
    export GIT_AUTHOR_DATE="2026-11-2${n}T10:00:00+00:00" GIT_COMMITTER_DATE="2026-11-2${n}T10:00:00+00:00"
    if [ -f "$c/delete.txt" ]; then while read -r p; do [ -n "$p" ] && git rm -q -r -- "$p"; done < "$c/delete.txt"; fi
    if [ -d "$c/tree" ]; then cp -R "$c/tree/." .; fi
    git add -A
    git commit -q -m "$(cat "$c/message.txt")"
  done
fi
if [ -d "$SRC/changes" ]; then cp -R "$SRC/changes/." .; fi
if [ -f "$SRC/post.sh" ]; then SRC="$SRC" bash "$SRC/post.sh"; fi
