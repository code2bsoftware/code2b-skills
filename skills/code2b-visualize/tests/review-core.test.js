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
