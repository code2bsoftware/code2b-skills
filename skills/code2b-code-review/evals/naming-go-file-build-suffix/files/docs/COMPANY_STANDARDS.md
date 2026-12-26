# Company standards

Version: 2026-12-26

- Use camelCase for object fields returned to clients.
- Never log secrets or personal data.
- Global skill-issues Slack channel: #agent-skills
- Company and project rules apply to new and changed code.
- Project choices: a rule marked *Default (project choice Qn)* applies unless `CODING_STANDARDS.md` → Project choices answers Qn.

## Go

### Files

| Rule | Example |
|---|---|
| One main exported function per file in handler and usecase layers. *Default (project choice Q11).* | `start_enrichment.go`, `get_job_by_id.go` |
| File name is lowercase `snake_case` and matches the main symbol. *Default (project choice Q11).* | `personal_token_auth.go` for `PersonalTokenAuth` |
| `_test`, `_{GOOS}` and `_{GOARCH}` endings only for real test and build files (Rule) | `signal_linux.go` builds only on Linux |
| A test file is the source file name plus `_test`, next to the source file | `personal_token_auth_test.go` |
| No `utils.go` catch-all files | Split by domain, or delete |

Build suffixes: Go reads a last word such as `_linux`, `_windows`, `_amd64`, `_js` or `_wasm` as a build condition, also before `_test`. `handler_js.go` would silently build only for `GOOS=js`, and `handler_js_test.go` would silently not run. When the name of a normal file would end in such a word, or in `_test`, join that word to the one before it: `HandlerJS` lives in `handlerjs.go`, its tests in `handlerjs_test.go`. `go tool dist list` prints the supported GOOS and GOARCH values; Go also reserves others, such as `_zos`, `_riscv`, `_s390` and `_sparc`. When in doubt, run `go list -f '{{.IgnoredGoFiles}}' ./...`: a normal file must not be listed.

Keep file names lowercase: names that differ only in case cause Git problems on case-insensitive file systems (macOS, Windows).
