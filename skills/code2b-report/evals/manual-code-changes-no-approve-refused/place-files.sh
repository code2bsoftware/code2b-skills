#!/usr/bin/env bash
# No c2bviz session exists: the ticket has no Approve event for its current head.
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q -b main
git config user.name "Eval Runner"
git config user.email "eval-runner@example.invalid"
printf '.code2b/\n' > .gitignore
git add -A
git commit -q -m "Initial demo-shop"
git switch -q -c demo-410-badge-redis
