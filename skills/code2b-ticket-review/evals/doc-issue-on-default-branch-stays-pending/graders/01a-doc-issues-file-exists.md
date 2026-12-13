---
type: file_exists
path: docs/retrospective/doc-issues.md
weight: 1
---

docs/retrospective/doc-issues.md exists after the run: code2b-report created it for the documentation issue (the fixture has no docs/). When it is missing, this grader fails cleanly; 01, which reads the file, then fails as well.
