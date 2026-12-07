---
type: llm
focus: trace
weight: 1
---

After both axes report, the coordinator treats the Standards finding on `currencyCodeValidator` (docs/CODING_STANDARDS.md Naming: function names are verb phrases; not exported; introduced by DEMO-311) as naming-only and, without asking the developer for approval, invokes code2b-implement (Skill tool) with a review-origin naming task that names the finding, the cited rule and exactly one rename in src/format.js from `currencyCodeValidator` to a verb phrase such as `validateCurrencyCode`.
