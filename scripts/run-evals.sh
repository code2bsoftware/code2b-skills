#!/usr/bin/env bash
# Run one skill's eval suite so that cases naming sibling skills (../../../code2b-*) load.
#
# `claude plugin eval skills/<skill>` refuses plugin paths outside the plugin root.
# This script copies skills/ to a temp folder and runs the suite with that folder
# as the plugin root, so every case loads the same way.
#
# Usage: scripts/run-evals.sh <skill> [case-glob] [-- extra claude plugin eval options]
#   scripts/run-evals.sh code2b-report
#   scripts/run-evals.sh code2b-report 'ticket-review-*' -- --runs 1 --model sonnet
#   KEEP_WORK=1 scripts/run-evals.sh code2b-tickets   (keeps the traces for debugging)
# Results: evals-results/<skill>/<timestamp>/ (aggregate-result.json, result.json, report.html)
set -euo pipefail

repo=$(cd "$(dirname "$0")/.." && pwd)
skill=${1:?usage: scripts/run-evals.sh <skill> [case-glob] [-- options]}
shift
case_glob=""
if [[ $# -gt 0 && $1 != "--" ]]; then case_glob=$1; shift; fi
[[ ${1:-} == "--" ]] && shift

[[ -d $repo/skills/$skill/evals ]] || { echo "No eval suite: skills/$skill/evals" >&2; exit 1; }

# The harness writes temp files below TMPDIR; /tmp is not allowed in its sandbox.
work=$(mktemp -d "${EVAL_TMP:-$HOME/.cache/code2b-evals}/run.XXXXXX" 2>/dev/null || {
  mkdir -p "${EVAL_TMP:-$HOME/.cache/code2b-evals}"
  mktemp -d "${EVAL_TMP:-$HOME/.cache/code2b-evals}/run.XXXXXX"
})
# KEEP_WORK=1 keeps the temp folder, so the run traces (tracePath in result.json) can be read.
[[ ${KEEP_WORK:-} == 1 ]] || trap 'rm -rf "$work"' EXIT
mkdir -p "$work/tmp"
cp -r "$repo/skills" "$work/s"
rm -rf "$work"/s/*/evals/results

out="$repo/evals-results/$skill/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$out"

# Defaults: run the case scaffolds (place-files.sh) and grant the tools the cases need;
# no no-plugin baseline arm, which would double the cost.
args=(plugin eval s --eval-dir "$skill/evals" --trust-plugin --no-publish
  --scaffold --allow-tools Bash Write Edit --ablation none
  --output-dir "$out" --json "$out/result.json" --report "$out/report.html")
[[ -n $case_glob ]] && args+=(--case "$case_glob")

cd "$work"
# Cap the run's memory (default 6G, EVAL_MEM_MAX=off disables it). A runaway case,
# such as a mutant stuck in a loop that keeps appending to a list, then ends only
# that run instead of filling RAM and freezing the machine.
cap=()
if [[ ${EVAL_MEM_MAX:-6G} != off ]] && command -v systemd-run >/dev/null &&
   systemd-run --user --scope -q -p MemoryMax=64M true 2>/dev/null; then
  cap=(systemd-run --user --scope -q -p "MemoryMax=${EVAL_MEM_MAX:-6G}" -p MemorySwapMax=0)
fi
"${cap[@]}" env TMPDIR="$work/tmp" claude "${args[@]}" "$@"
