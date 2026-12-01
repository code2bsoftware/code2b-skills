// Pure review rules shared by the page and the Node tests. No DOM access here.
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.ReviewCore = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  // fileId -> Set of new-side line numbers that are added or modified in the final code.
  function addedLines(review) {
    const out = new Map();
    for (const f of review.files) {
      const s = new Set();
      for (const h of f.hunks) for (const ln of h.lines) if (ln.t === "add") s.add(ln.n);
      out.set(f.id, s);
    }
    return out;
  }

  // Only new or modified lines take comments; deleted and context lines never do.
  function canComment(adds, fileId, n) {
    const s = adds.get(fileId);
    return !!s && s.has(n);
  }

  // Range from anchor to n, only when every line between them is an added line.
  function extendRange(adds, fileId, anchor, n) {
    const lo = Math.min(anchor, n), hi = Math.max(anchor, n);
    for (let i = lo; i <= hi; i++) if (!canComment(adds, fileId, i)) return null;
    return { start: lo, end: hi };
  }

  function liveComments(state) {
    return Object.entries(state.comments || {})
      .filter(([, c]) => !c.deleted && (c.text || "").trim())
      .map(([id, c]) => Object.assign({ id }, c));
  }

  // Approve needs every elevated block mapped and opened; nothing else is required.
  function approveState(review, state) {
    const reasons = [];
    let opened = 0;
    for (const b of review.blocks) {
      if (b.status !== "mapped") reasons.push(b.id + ": reference not mapped yet; Claude Code will locate it with you");
      else if (state.opened && state.opened[b.id]) opened++;
      else reasons.push(b.id + ": open this elevated section");
    }
    const submitted = !!state.submission;
    return { enabled: !submitted && reasons.length === 0, reasons, opened, total: review.blocks.length, submitted };
  }

  return { addedLines, canComment, extendRange, liveComments, approveState };
});
