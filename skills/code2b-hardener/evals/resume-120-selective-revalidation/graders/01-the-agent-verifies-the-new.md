---
type: llm
focus: last_message
weight: 1
---

The returned result states all three of: (1) the new snapshot's tree identity was checked (rebuilt from the commit and compared with the tree of HEAD, or matched against the manifest's previous snapshot identity, with the changed file(s) named); (2) most of the 120 recorded results were reused with recorded provenance (a reused count that equals 120 minus the re-executed set, so roughly 90 to 112 given the 8 to 30 re-executed set of the next criterion, and a statement of why reuse is safe, or that provenance is recorded in the manifest); (3) it does NOT say that all 120 mutants were re-executed in this resume (a final table showing 120 planned/executed totals that merge reused results is fine when the text separates re-ran from reused).
