#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q -b main
git config user.email "eval@example.invalid"
git config user.name "Eval"
git add -A
git commit -q -m "Initial commit"
