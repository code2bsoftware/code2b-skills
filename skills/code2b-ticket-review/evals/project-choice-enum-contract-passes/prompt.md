---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Bash, Agent, SendMessage]
---

Review this ticket before we implement it. The repository is the current directory.

DEMO-140: Add the shipment status `returned`
Requirements:
- R1: Add the member `RETURNED = "returned"` to `ShipmentStatus` in src/shipping/domain/shipment.py, as the carrier API v1 contract (docs/API_V1.md) now lists it.
- R2: `GET /v1/shipments/{id}` returns `"status": "returned"` for a returned shipment.
Acceptance criteria: unit tests for R1 and R2 in tests/test_shipment.py.
