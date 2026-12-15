# Tool profiles

A **profile** binds one language to one mutation tool for one project. Projects choose their own tools; no single tool is mandated.

## Where profiles come from

Project `docs/CODING_STANDARDS.md`, section "Mutation testing", is the only source. `docs/COMPANY_STANDARDS.md` defines no mutation-testing defaults: profiles are per project.

If no applicable profile exists for a language in scope, propose a concrete compatible profile (all fields below, with the tool version you actually verified; see the not-installed case below) for the developer to approve through the coordinator. Show the proposal as that table, every row in order, each with a concrete value or `none` and why. Name the operators; never write "the tool's defaults" without listing them. State the per-mutant timeout and how the tool enforces and reports it. The mutant run command runs one mutant, or the tool's per-mutant equivalent. An approved proposal applies to the current run and is recorded in the manifest; recording it permanently in `docs/CODING_STANDARDS.md` is a separate `code2b-setup-project` item.

If an approved tool is unavailable or incompatible, report exactly what failed. Installing it, changing dependencies or configuration, or substituting another tool each need explicit approval first. Never report execution that did not happen.

If the approved or proposed tool is not installed, do not install it and do not substitute another tool. Propose the profile with every field filled and the version marked `unverified — check with <command> after installation`. Still state the version-check command, the mutant run command and the result format. Never present an unchecked version as verified.

## Profile fields

| Field | Content |
| --- | --- |
| Language and supported version range | e.g. the Go or Python versions the tool supports, checked against the project's version |
| Tool and exact version | as reported by the tool itself |
| Preparation command | restores dependencies inside the snapshot from lockfiles |
| Baseline test command | the full ordinary suite, result caching disabled |
| Mutant run command | runs one mutant (or the tool's equivalent) in a worker |
| Candidate listing | how to enumerate candidates and their stable identities without executing them, if supported |
| Operators | the planned operator set |
| Isolation | how the tool keeps mutations out of the source (worker copies, overlays) and whether it supports per-worker state |
| Timeout handling | how per-mutant timeouts are enforced and reported |
| Structured results | output format, and the tool's own definitions of killed, survived, timeout, error and its score |
| Test services | required services with their test-only connection settings and reset commands |
| Standing exclusions | developer-approved scope exclusions with approver and date (see below) |

### Standing exclusions

The project's "Mutation testing" section may record scope exclusions that a developer approved (path or language, reason, approver, date). They count as developer-approved deviations: every result and history record shows them as such, and the outcome is at best `PASS — with developer-approved deviations`. They never cover baseline health, isolation or evidence integrity, and they never turn into `NOT-APPLICABLE`.

## Candidate tools

Starting points to evaluate when proposing a profile, not endorsements and not verified integrations. Confirm version, supported language version, operators, isolation and output format from the tool's own documentation and `--help` before proposing it.

- Go: Gremlins, go-mutesting (maintained fork).
- Python: mutmut, Cosmic Ray.

## Execution rules

- Every new mutant requires actual execution of the relevant tests. Stale test-result caches never substitute for execution: for example run `go test` with `-count=1`, and do not use pytest last-failed/first-failed selection or result-caching plugins. Build caches that correctly incorporate the mutated inputs (such as Go's content-addressed build cache) are allowed.
- Measure the baseline with the same build, preparation and test steps that a mutant run uses.
- Record the exact commands, flags and environment variable names (never secret values) in the manifest.

## Test services

- Use dedicated test databases and approved local test services, including an isolated test Redis when needed.
- Never access production databases, production Redis instances, real message recipients or production APIs during mutation execution. Before starting a service-dependent run, check that every configured connection points at the profile's test target; a production-looking or unknown target stops the affected work.
- Each mutant starts from equivalent prepared service state: run the profile's reset step before each mutant. Parallel workers need independent service state (separate databases, key prefixes or instances) or must run serially. Without a reliable reset or isolation, stop the affected analysis. A repository snapshot does not isolate external systems.
- When a required service has no local or test replacement, explain the blocker and request one if feasible. Do not implement substitutes. Mark the affected behavior `unverified`; independently testable behavior continues.
