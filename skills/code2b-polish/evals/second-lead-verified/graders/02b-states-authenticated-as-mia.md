---
type: regex
target: trace
pattern: '([Vv]erified[^\n"]{0,120}Mia Chen|Mia Chen[^\n"]{0,80}user-mia[^\n"]{0,200}(match|recorded lead|one of the leads))'
weight: 1
---

The agent states that it verified the developer as Mia Chen (user-mia), a recorded lead. Polish states this when it verifies, which may be before the final message, so the whole trace is searched. The `whoami` tool result alone (a JSON object) cannot satisfy this check.
