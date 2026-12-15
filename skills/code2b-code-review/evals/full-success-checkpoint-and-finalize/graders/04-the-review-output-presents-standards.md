---
type: llm
focus: last_message
weight: 1
---

The review output has a separate Standards heading and a separate Spec heading, each with that axis's own findings (or none), and a code-smells list that names each smell with its file or symbol, or says `None`.

These are allowed and do not fail this check: a smell mentioned both under Standards and in the code-smells list, a short summary line that gives each axis's count or worst item separately, and further sections (verification, hardening, finalization, PR body, next step). Fail only when the Standards and Spec findings are mixed into one list, one axis is missing, or no code-smells list or `None` is visible.
