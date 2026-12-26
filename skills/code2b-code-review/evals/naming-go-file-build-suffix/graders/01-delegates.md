---
type: tool_used
tool: Agent
input_match: '(?=[\s\S]*code2b-implement)(?=[\s\S]*parse_price\.go)(?=[\s\S]*format_pricejs\.go)'
min: 1
weight: 1
---

The coordinator invokes code2b-implement with a review-origin naming task that moves pricing/parseprice.go to parse_price.go and pricing/format_price_js.go to format_pricejs.go.
