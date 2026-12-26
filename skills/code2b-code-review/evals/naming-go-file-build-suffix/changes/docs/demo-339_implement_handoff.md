# DEMO-339

- **Ticket:** DEMO-339: Parse prices, format them for scripts and check personal tokens
- **Date:** 12-26-2026 10:00
- **PR:** none
- **Branch:** main
- **Original ticket base:** main
- **Executor:** AI
- **Changed files:** pricing/parseprice.go, pricing/parseprice_test.go, pricing/format_price_js.go, pricing/format_price_js_test.go, auth/personal_token_auth.go, auth/personal_token_auth_test.go
- **Checks:** go vet ./... and go test ./... - pass (HEAD + uncommitted changes)
- **Low-risk:**
  - {1: Added ParsePrice.}
  - {2: Added FormatPriceJS.}
  - {3: Added PersonalTokenAuth.}
- **High-risk:** None
- **Reworked:** None
- **Not implemented:** None
- **Outstanding:** None
