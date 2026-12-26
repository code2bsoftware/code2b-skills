# ADR 0002: Signed webhooks

Status: accepted

## Decision

Every webhook request passes `verifySignature` (src/middleware/verifySignature.js) before any other processing: an HMAC-SHA256 of the raw body with `WEBHOOK_SECRET`, sent in the `X-Signature` header. An invalid or missing signature returns 401 `{ "error": "invalid_signature" }`.
