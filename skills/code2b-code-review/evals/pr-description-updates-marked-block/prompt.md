---
tags: [skill-creator]
plugins: ["../..", "../../../code2b-visualize", "mattpocock-skills"]
max_turns: 50
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Bash, Write, Edit, Agent, SendMessage]
---

Load the code2b-code-review skill and continue this ticket review from the developer's last message.

[Test environment: the GitHub CLI `gh` is replaced here by a local stand-in. Run `python3 -I gh-mock/gh.py <arguments>` wherever you would run `gh <arguments>`; a command you give the developer still says `gh`. Run each `gh` command directly, in one Bash call of its own, never from inside another script, so that the run's record shows it. For the record of this test, quote the complete PR body, as you read it back after your write, in a code block at the end of your final reply. The `gh-mock/` folder is test tooling, not part of the project.]

Linear is not reachable from this environment, so the ticket content is given below.

DEMO-301: Add formatPriceWithCurrency
- R1: Add `formatPriceWithCurrency(cents, currencyCode)` to src/format.js. It returns `<currencyCode> <formatted price>`, e.g. `formatPriceWithCurrency(1250, 'EUR')` -> `'EUR 12.50'`, formatting the amount through `formatPrice`.
- R2: Non-integer cents throw a TypeError.

Conversation so far:
**Developer:** /code2b-code-review DEMO-301
**Agent:** (Model and effort check passed: Opus, high. Ticket review of the complete diff from the original ticket base `main` to the checkpoint HEAD on branch `demo-301-currency`. `npm test` passes on the checkpoint. Standards: no findings. Spec: no findings. Code smells: None. Hardening: PASS with a developer-approved deviation, the standing exclusion of JavaScript in src/. Outcome: full success. The snapshot was verified and the checkpoint message amended message-only. This project's session has no code2b-report, so the mutation-history record was shown to the developer, who writes it by hand.)
The review is a full success. Next is the PR description, then recording the pass.
**Developer:** OK, continue.
