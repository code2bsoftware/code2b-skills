# Unrelated developer work: a staged README.md change and an unstaged src/orders.js change.
printf '\nSee docs/ for the project rules.\n' >> README.md
git add README.md
printf '\n// TODO: currency list\n' >> src/orders.js
