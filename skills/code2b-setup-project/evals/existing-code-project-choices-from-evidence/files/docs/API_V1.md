# Public API v1

`GET /v1/health` returns `{"status": "ok"}`.
`POST /v1/documents/classify` returns `{"label": "<label>"}`; labels are lowercase and fixed for v1 clients: `invoice`, `receipt`, `contract`, `other`.
