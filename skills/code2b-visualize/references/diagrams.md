# Dependency diagrams

The diagrams show how the changed code relates to its neighbors before and after the ticket, and what that changes in behavior. File counts and line counts are not the point; the diff list already carries them.

## Graph input

```json
{
  "nodes": [
    {"id": "discount", "label": "discount.apply_discount", "file": "src/shop/discount.py::apply_discount",
     "kind": "function", "before": true, "after": true, "changed": true, "note": "now validates percent"}
  ],
  "edges": [
    {"from": "discount", "to": "limits", "label": "caps with", "before": false, "after": true,
     "certainty": "verified", "evidence": ["src/shop/discount.py::apply_discount"]}
  ],
  "consequences": [
    {"text": "Discounts never exceed 50.00.", "evidence": ["src/shop/limits.py::MAX_DISCOUNT_CENTS"]}
  ]
}
```

- `before` / `after`: the node or edge exists at the original ticket base / at the reviewed head. The page derives ADDED (after only), REMOVED (before only) and CHANGED (`changed: true` on both sides).
- `file` and `evidence` use `<path>` or `<path>::<symbol>` (dotted symbols such as `Cart.total` work). `build` checks that each one exists on the side(s) where the node or edge exists.
- `file` drives navigation: a click on the node opens its code in the diff list and frames the symbol's changed rows. Give the symbol when the change is inside one; a plain `<path>` only scrolls to the file.
- Go methods and Rust `impl` methods use `Type.Method` (for example `handler.go::Handler.Health`); `build` finds them through the receiver or the `impl` block.
- A symbol defined twice in one file maps to the first definition. A renamed symbol is two nodes: REMOVED with the old name, ADDED with the new name.
- `certainty: "uncertain"` marks a relation you believe but could not confirm in the code (dynamic dispatch, configuration, reflection). It needs no evidence and is drawn dotted with "(uncertain)". Every other edge and consequence is verified and needs evidence.
- One node id is one thing on both sides: positions are computed once from the union graph, so a matching node sits at the same place in both diagrams.

## Choosing the graph

- Start from `imports`: its edges are import relations among the changed files and their direct neighbors, already verified.
- Read the changed code at both ends. Choose the level where the change is visible: a function when one function changed its callees, a module when a module was added or removed. Merge import-only noise.
- Name every edge by what the code does: `calls`, `caps with`, `writes`, `reads`, `publishes to`, `validates with`. An edge whose label is just `uses` usually hides the mechanism; look again.
- A change with no structural effect (same nodes and edges) still belongs in `consequences` and stays visible in the diff list.
- Keep it readable: about 12 nodes at most; more detail belongs in the diff, not the diagram.
- `consequences`: one sentence each, about behavior the reviewer should know (new failure mode, changed limit, removed fallback, new dependency direction). Cite the code that shows it.
