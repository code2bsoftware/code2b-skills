#!/usr/bin/env bash
# Run one skill's eval suite so that cases naming sibling skills (../../../code2b-*) load.
#
# `claude plugin eval skills/<skill>` refuses plugin paths outside the plugin root.
# This script copies skills/ to a temp folder and runs the suite with that folder
# as the plugin root, so every case loads the same way.
#
# Usage: scripts/run-evals.sh <skill> [case-glob] [-- extra claude plugin eval options]
#   scripts/run-evals.sh code2b-report
#   scripts/run-evals.sh code2b-report 'ticket-review-*' -- --runs 1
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

# Preflight: the toolchains the selected cases use must be on PATH as this
# non-interactive shell sees it (a PATH set only in ~/.zshrc or ~/.bashrc is not
# seen). A missing one makes those cases fail for the environment, not the skill.
# Nothing is guessed: no install path is assumed on any OS.
need_tool() { # <tool> <find name args...>: true when a selected case has such a file
  local d
  for d in "$repo/skills/$skill/evals"/${case_glob:-*}/; do
    [[ -d $d ]] || continue
    [[ -n $(find "$d" \( "${@:2}" \) -not -path '*/linear-mock/*' -print -quit) ]] && return 0
  done
  return 1
}
missing=()
command -v git >/dev/null || missing+=("git (every case)")
need_tool go -name '*.go' && ! command -v go >/dev/null && missing+=("go (cases with .go files)")
need_tool node -name '*.js' -o -name package.json && ! command -v node >/dev/null && missing+=("node (cases with .js files)")
need_tool python3 -name '*.py' && ! command -v python3 >/dev/null && missing+=("python3 (cases with .py files)")
if [[ ${#missing[@]} -gt 0 ]]; then
  echo "Missing on PATH for this run:" >&2
  printf '  - %s\n' "${missing[@]}" >&2
  echo "Those cases will fail because of the environment, not the skill. Add the tool to a PATH that non-interactive shells read (for example ~/.profile on Linux, ~/.zprofile on macOS, the user PATH on Windows), or set EVAL_IGNORE_MISSING=1 to run anyway." >&2
  [[ ${EVAL_IGNORE_MISSING:-} == 1 ]] || exit 1
fi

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

# mkdir without -p on the last level: two runs started in the same second must not
# share a folder, or the later one overwrites the earlier result.
mkdir -p "$repo/evals-results/$skill"
until out="$repo/evals-results/$skill/$(date +%Y%m%d-%H%M%S)"; mkdir "$out" 2>/dev/null; do sleep 1; done

# Defaults: run the case scaffolds (place-files.sh) and grant the tools the cases need;
# no no-plugin baseline arm, which would double the cost; Opus, because the skills
# refuse any other model (an explicit --model after -- wins).
args=(plugin eval s --eval-dir "$skill/evals" --trust-plugin --no-publish
  --scaffold --allow-tools Bash Write Edit --ablation none
  --output-dir "$out" --json "$out/result.json" --report "$out/report.html")
[[ -n $case_glob ]] && args+=(--case "$case_glob")
model=(--model opus)
for opt in "$@"; do [[ $opt == --model || $opt == --model=* ]] && model=(); done

cd "$work"
# Cap the run's memory (default 6G, EVAL_MEM_MAX=off disables it). A runaway case,
# such as a mutant stuck in a loop that keeps appending to a list, then ends only
# that run instead of filling RAM and freezing the machine.
cap=()
if [[ ${EVAL_MEM_MAX:-6G} != off ]] && command -v systemd-run >/dev/null &&
   systemd-run --user --scope -q -p MemoryMax=64M true 2>/dev/null; then
  cap=(systemd-run --user --scope -q -p "MemoryMax=${EVAL_MEM_MAX:-6G}" -p MemorySwapMax=0)
fi
"${cap[@]}" env TMPDIR="$work/tmp" claude "${args[@]}" "${model[@]}" "$@"
