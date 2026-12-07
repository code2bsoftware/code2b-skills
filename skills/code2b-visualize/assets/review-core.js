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

  // What a click on a diagram node shows. The Before diagram frames the old side, the After diagram
  // the new side; a node that exists before only (REMOVED) always frames its old side.
  // kind: "frame" (rows to frame), "file" (scroll to the file only), "not-in-diff", or "none" (no file).
  function nodeTarget(review, node, side) {
    if (!node || !node.file) return { kind: "none" };
    const from = node.before && !node.after ? "before" : side;
    const rowSide = from === "before" ? "old" : "new";
    let t = node.target && node.target[from];
    if (!node.target) {
      // Pages built before targets existed: find the file by path, never frame.
      const path = node.file.split("::")[0];
      const f = review.files.find((x) => (rowSide === "old" ? x.old_path : x.path) === path);
      t = { file: f ? f.id : null, span: null, hunks: [], partial: false };
    }
    if (!t || !t.file) return { kind: "not-in-diff", side: rowSide };
    if (t.span && t.hunks && t.hunks.length) {
      return { kind: "frame", file: t.file, side: rowSide, start: t.span[0], end: t.span[1], hunks: t.hunks.slice(), partial: !!t.partial };
    }
    return { kind: "file", file: t.file, side: rowSide };
  }

  function plural(n, one, many) { return n === 1 ? "1 " + one : n + " " + many; }

  // What the result screen shows for a submission. Polish mode never shows "Ready to merge".
  // state: processing | not-notified | ready | finished | replaced | failed.
  function resultView(mode, sub) {
    if (!sub) return null;
    const polish = mode === "polish";
    const n = sub.comments || 0;
    const nc = plural(n, "comment", "comments");
    const done = (polish ? "Finished" : "Approved") + " (" + nc + ")";
    if (sub.status === "done") {
      return polish
        ? { state: "finished", kind: "ok", heading: "Visual review finished", detail: "Claude Code continues with the polish commit; you push it yourself.", step: "" }
        : { state: "ready", kind: "ok", heading: "Ready to merge", detail: done + ". Claude Code finished processing this review.", step: "" };
    }
    if (sub.status === "superseded") {
      return { state: "replaced", kind: "warn", heading: "Replaced", detail: "This snapshot was replaced by a newer reviewed snapshot. Open the page Claude Code shows next.", step: "" };
    }
    if (sub.status === "failed") {
      return { state: "failed", kind: "err", heading: "Failed", detail: (sub.error || "unknown error"),
        step: "Your " + nc + (n === 1 ? " is" : " are") + " kept; Claude Code will resolve this with you." };
    }
    if (sub.status === "processing") {
      if (polish) return { state: "processing", kind: "", heading: "Processing", detail: done + ". Claude Code is going through your comments with you in the chat.", step: "" };
      const s = sub.steps || {};
      const step = s.pushed ? "finishing" : s.committed ? "pushing the comments log" : s.summaries ? "writing and committing the comments log" : n ? "summarizing comments" : "finishing";
      return { state: "processing", kind: "", heading: "Processing", detail: done + ". Claude Code is processing this review.", step: "Current step: " + step };
    }
    const nt = sub.notify || {};
    if (nt.status === "sent") {
      return { state: "processing", kind: "", heading: "Processing", step: "",
        detail: done + ". Sent to the Claude Code session that opened this " + (polish ? "page" : "review") + "; waiting for it to start processing." };
    }
    return { state: "not-notified", kind: "warn", heading: "Not notified", step: "",
      detail: (polish ? "Finished" : "Approved") + " and saved, but Claude Code was not notified: " + (nt.detail || "notification pending") + ". " +
        (polish ? "Tell Claude Code in the chat that you finished the visual review." : "Tell Claude Code in the review chat to process the pending visualize approval.") };
  }

  return { addedLines, canComment, extendRange, liveComments, approveState, nodeTarget, resultView };
});
