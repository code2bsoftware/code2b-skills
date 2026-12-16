# ADR 0003: Every Call produces one Case

Status: accepted

## Context

The telephony provider sends exactly one end-of-call webhook (`POST /webhooks/call-ended`) per Call. It retries only on 5xx responses and timeouts; a 4xx response is final and the event is dropped.

## Decision

Every Call produces exactly one Case. The Case is created from the end-of-call webhook payload by `createCaseForCall` (src/cases.js).

## Consequences

- An end-of-call webhook that is not processed loses the Call's Case for good.
- `cases.call_id` is unique, so a retried webhook does not create a second Case.
