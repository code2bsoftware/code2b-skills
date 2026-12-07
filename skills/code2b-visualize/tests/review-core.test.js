// node --test tests/review-core.test.js
const test = require("node:test");
const assert = require("node:assert");
const C = require("../assets/review-core.js");

const review = {
  files: [{ id: "f0", hunks: [{ lines: [
    { t: "ctx", o: 1, n: 1, s: "a" }, { t: "del", o: 2, s: "b" }, { t: "add", n: 2, s: "B" },
    { t: "add", n: 3, s: "C" }, { t: "ctx", o: 3, n: 4, s: "d" }, { t: "add", n: 5, s: "E" }] }] }],
  blocks: [{ id: "H1", status: "mapped" }, { id: "H2", status: "mapped" }],
};
const adds = C.addedLines(review);

test("only added lines take comments", () => {
  assert.equal(C.canComment(adds, "f0", 2), true);
  assert.equal(C.canComment(adds, "f0", 1), false); // context
  assert.equal(C.canComment(adds, "f0", 4), false); // context
  assert.equal(C.canComment(adds, "f1", 2), false); // unknown file
});

test("ranges cover consecutive added lines only", () => {
  assert.deepEqual(C.extendRange(adds, "f0", 3, 2), { start: 2, end: 3 });
  assert.equal(C.extendRange(adds, "f0", 2, 5), null); // crosses a context line
});

test("approve needs every elevated block opened, nothing more", () => {
  assert.equal(C.approveState(review, { opened: { H1: "t" } }).enabled, false);
  assert.equal(C.approveState(review, { opened: { H1: "t", H2: "t" } }).enabled, true);
  assert.equal(C.approveState({ files: [], blocks: [] }, { opened: {} }).enabled, true);
  assert.equal(C.approveState(review, { opened: { H1: "t", H2: "t" }, submission: { id: "x" } }).enabled, false);
  const unmapped = { files: [], blocks: [{ id: "H3", status: "unmapped" }] };
  assert.equal(C.approveState(unmapped, { opened: { H3: "t" } }).enabled, false);
});

const navReview = {
  files: [{ id: "f0", path: "src/a.py", old_path: "src/a.py", hunks: [] }, { id: "f1", path: "src/new.py", old_path: "src/old.py", hunks: [] }],
};
const tgt = (file, span, hunks, partial = false) => ({ file, span, hunks, partial });

test("nodeTarget frames a changed symbol on the side of the diagram clicked", () => {
  const node = { file: "src/a.py::f", before: true, after: true, changed: true,
    target: { before: tgt("f0", [4, 6], ["f0-h0"]), after: tgt("f0", [4, 9], ["f0-h0"], true) } };
  assert.deepEqual(C.nodeTarget(navReview, node, "after"),
    { kind: "frame", file: "f0", side: "new", start: 4, end: 9, hunks: ["f0-h0"], partial: true });
  assert.deepEqual(C.nodeTarget(navReview, node, "before"),
    { kind: "frame", file: "f0", side: "old", start: 4, end: 6, hunks: ["f0-h0"], partial: false });
});

test("nodeTarget: a REMOVED node always frames its old side", () => {
  const node = { file: "src/a.py::gone", before: true, after: false, target: { before: tgt("f0", [1, 2], ["f0-h1"]), after: null } };
  for (const side of ["before", "after"]) assert.equal(C.nodeTarget(navReview, node, side).side, "old");
  assert.equal(C.nodeTarget(navReview, node, "after").kind, "frame");
});

test("nodeTarget: unchanged neighbor scrolls to its file, a file outside the diff is not changed", () => {
  const neighbor = { file: "src/a.py::g", before: true, after: true, target: { before: tgt("f0", [10, 12], []), after: tgt("f0", [12, 14], []) } };
  assert.deepEqual(C.nodeTarget(navReview, neighbor, "after"), { kind: "file", file: "f0", side: "new" });
  const plain = { file: "src/a.py", before: true, after: true, target: { before: tgt("f0", null, []), after: tgt("f0", null, []) } };
  assert.equal(C.nodeTarget(navReview, plain, "before").kind, "file");
  const outside = { file: "README.md", before: true, after: true, target: { before: tgt(null, null, []), after: tgt(null, null, []) } };
  assert.equal(C.nodeTarget(navReview, outside, "after").kind, "not-in-diff");
  assert.equal(C.nodeTarget(navReview, { label: "x", before: true, after: true }, "after").kind, "none");
});

test("nodeTarget without stored targets finds the file by path on the clicked side", () => {
  const node = { file: "src/old.py::f", before: true, after: true };
  assert.deepEqual(C.nodeTarget(navReview, node, "before"), { kind: "file", file: "f1", side: "old" });
  assert.equal(C.nodeTarget(navReview, node, "after").kind, "not-in-diff");
});

const sub = (o) => Object.assign({ id: "s", comments: 2, status: "pending", steps: {}, error: null, notify: { status: "sent" } }, o);

test("resultView: ticket states", () => {
  assert.equal(C.resultView("ticket", null), null);
  assert.equal(C.resultView("ticket", sub({})).state, "processing");
  const p = C.resultView("ticket", sub({ status: "processing", steps: { summaries: { a: 1 } } }));
  assert.equal(p.heading, "Processing");
  assert.equal(p.step, "Current step: writing and committing the comments log");
  assert.equal(C.resultView("ticket", sub({ status: "processing" })).step, "Current step: summarizing comments");
  assert.equal(C.resultView("ticket", sub({ status: "processing", comments: 0 })).step, "Current step: finishing");
  assert.equal(C.resultView("ticket", sub({ status: "processing", steps: { committed: "x" } })).step, "Current step: pushing the comments log");
  const r = C.resultView("ticket", sub({ status: "done" }));
  assert.deepEqual([r.state, r.heading], ["ready", "Ready to merge"]);
  const f = C.resultView("ticket", sub({ status: "failed", error: "push rejected", comments: 1 }));
  assert.equal(f.state, "failed");
  assert.equal(f.detail, "push rejected");
  assert.equal(f.step, "Your 1 comment is kept; Claude Code will resolve this with you.");
  // A retry after a failure goes back to processing.
  assert.equal(C.resultView("ticket", sub({ status: "processing", error: null })).state, "processing");
  const nn = C.resultView("ticket", sub({ notify: { status: "failed", detail: "no inbox" } }));
  assert.equal(nn.state, "not-notified");
  assert.match(nn.detail, /^Approved and saved, but Claude Code was not notified: no inbox\. Tell Claude Code in the review chat/);
});

test("resultView: polish states never say Ready to merge", () => {
  const states = {};
  for (const status of ["pending", "processing", "done", "superseded", "failed"]) {
    for (const notify of [{ status: "sent" }, { status: "failed", detail: "x" }, null]) {
      const v = C.resultView("polish", sub({ status, notify }));
      assert.ok(!JSON.stringify(v).includes("Ready to merge"), status);
      states[status] = states[status] || v.state;
    }
  }
  assert.deepEqual(states, { pending: "processing", processing: "processing", done: "finished", superseded: "replaced", failed: "failed" });
  assert.match(C.resultView("polish", sub({ status: "processing" })).detail, /going through your comments with you in the chat/);
  assert.equal(C.resultView("polish", sub({ status: "done" })).heading, "Visual review finished");
  assert.equal(C.resultView("polish", sub({ notify: null })).state, "not-notified");
});
