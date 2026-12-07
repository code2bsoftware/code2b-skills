// Drives the review page in headless Chromium over the DevTools protocol.
// Usage: node page_e2e.mjs <chromium-binary> <page-url> <phase: review|result|ready> [<json args>]
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const [chrome, url, phase, rawArgs] = process.argv.slice(2);
const args = JSON.parse(rawArgs || "{}");
const dir = fs.mkdtempSync(path.join(os.tmpdir(), "c2b-e2e-"));
const proc = spawn(chrome, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${dir}`, "--no-first-run",
  "--no-default-browser-check", "--window-size=1300,900", "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let port;
for (let i = 0; i < 100 && !port; i++) {
  await sleep(100);
  try { port = fs.readFileSync(path.join(dir, "DevToolsActivePort"), "utf8").split("\n")[0]; } catch { /* not yet */ }
}
const page = (await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find((t) => t.type === "page");
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r));
let seq = 0;
const waiting = new Map();
ws.addEventListener("message", (m) => { const d = JSON.parse(m.data); if (waiting.has(d.id)) { waiting.get(d.id)(d); waiting.delete(d.id); } });
const send = (method, params = {}) => new Promise((r) => { const id = ++seq; waiting.set(id, r); ws.send(JSON.stringify({ id, method, params })); });
const ev = async (expr) => {
  const r = await send("Runtime.evaluate", { expression: `(async () => { ${expr} })()`, awaitPromise: true, returnByValue: true });
  if (r.result.exceptionDetails) throw new Error((r.result.exceptionDetails.exception?.description || "eval failed") + " in: " + expr.slice(0, 160));
  return r.result.result.value;
};
// Retries until true; an error while the page is still loading counts as not yet.
const until = async (expr, ms = 8000) => {
  let last = "";
  for (let t = 0; t < ms; t += 100) {
    try { if (await ev(expr)) return true; } catch (e) { last = " (" + e.message + ")"; }
    await sleep(100);
  }
  throw new Error("timeout: " + expr + last);
};
const load = async () => { await send("Page.navigate", { url }); await until(`return document.getElementById("title").textContent !== "Loading review…" && !!document.getElementById("gate").textContent`); };
// Clicks a diagram node; side 0 is the Before diagram, 1 the After diagram.
const clickNode = (side, label) => ev(`const g = Array.from(document.querySelectorAll("figure")[${side}].querySelectorAll(".n:not(.ghost)"))
  .find((n) => n.querySelector("title").textContent.startsWith(${JSON.stringify(label)} + " —"));
  g.dispatchEvent(new MouseEvent("click", { bubbles: true }));`);
const inView = (sel) => `const r = document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight;`;
const result = () => ev(`return { visible: !document.getElementById("result").hidden, mainHidden: document.getElementById("main").hidden,
  state: document.getElementById("result").dataset.state, heading: document.getElementById("result-heading").textContent,
  detail: document.getElementById("result-detail").textContent, step: document.getElementById("result-step").textContent }`);
const out = {};
await send("Page.enable");
await send("Runtime.enable");

if (phase === "review") {
  await load();
  out.gateInitial = await ev(`return document.getElementById("gate").textContent`);
  out.approveDisabledInitially = await ev(`return document.getElementById("approve").disabled`);
  // Approve sits in one large button after the list of all changes, not in the header.
  out.approveInHeader = await ev(`return !!document.querySelector("header #approve")`);
  out.approveAfterFiles = await ev(`return !!(document.getElementById("main").compareDocumentPosition(document.getElementById("approve")) & Node.DOCUMENT_POSITION_FOLLOWING)`);
  out.reasonsInitial = await ev(`return Array.from(document.querySelectorAll("#reasons li")).map((li) => li.textContent)`);
  out.goApproveText = await ev(`return document.getElementById("go-approve").textContent`);
  out.diagramNodes = await ev(`return Array.from(document.querySelectorAll("figure svg .n:not(.ghost) .st")).map(e => e.textContent)`);
  out.injectedElements = await ev(`return document.querySelectorAll("main .diff b, main .diff img, main .diff script").length`);
  out.markupShownAsText = await ev(`return Array.from(document.querySelectorAll(".row .code")).some(e => e.textContent.includes("<b>bold</b>"))`);
  out.commentButtonsOnDeletedOrContext = await ev(`return document.querySelectorAll(".row.del .cbtn, .row.ctx .cbtn").length`);
  // Click-to-code. The discount file starts collapsed and never filled.
  const disc = `[data-anchor="file:${args.discount}"]`, leg = `[data-anchor="file:${args.legacy}"]`;
  out.discountClosedInitially = await ev(`const d = document.querySelector('${disc}'); return !d.open && d.querySelectorAll(".row").length === 0`);
  await clickNode(1, "discount.apply_discount");
  await until(`return document.querySelectorAll('${disc} .row.fr').length > 0`);
  await sleep(200);
  out.changedOpened = await ev(`return document.querySelector('${disc}').open`);
  out.changedFramedNew = await ev(`return Array.from(document.querySelectorAll(".row.fr")).filter((r) => r.dataset.n).map((r) => Number(r.dataset.n))`);
  out.changedFramedOutside = await ev(`return document.querySelectorAll(".row.fr").length - document.querySelectorAll('${disc} .row.fr').length`);
  out.changedInView = await ev(inView(".row.fr"));
  await clickNode(0, "discount.apply_discount");
  await until(`return document.querySelectorAll('${disc} .row.fr.del').length > 0`);
  out.beforeFramedOld = await ev(`return Array.from(document.querySelectorAll(".row.fr")).filter((r) => r.dataset.o).map((r) => Number(r.dataset.o))`);
  await clickNode(0, "legacy.old_rounding");
  await until(`return document.querySelectorAll('${leg} .row.fr').length > 0`);
  out.removedFramedDel = await ev(`return document.querySelectorAll('${leg} .row.fr.del').length`);
  await ev(`document.querySelector('${leg} .row .code').click()`); // a click in the diff list removes the frame
  out.frameAfterDiffClick = await ev(`return document.querySelectorAll(".row.fr").length`);
  await clickNode(1, "discount.describe");
  await sleep(400);
  out.neighborFrames = await ev(`return document.querySelectorAll(".row.fr").length`);
  out.neighborFileInView = await ev(`const r = document.querySelector('${disc}').getBoundingClientRect(); return r.top >= 0 && r.top < innerHeight`);
  out.neighborNote = await ev(`return document.getElementById("nav-note").textContent`);
  await clickNode(1, "README");
  await sleep(200);
  out.outsideNote = await ev(`return document.getElementById("nav-note").textContent`);
  out.outsideNoteLive = await ev(`return document.getElementById("nav-note").getAttribute("aria-live")`);
  out.outsideFrames = await ev(`return document.querySelectorAll(".row.fr").length`);
  // Open H1: its changed code is displayed, and the gate counts it.
  await ev(`document.querySelector('[data-anchor="blk:H1"] > summary').click()`);
  await until(`return document.querySelector('[data-open-tag="H1"]').textContent === "opened"`);
  out.h1CodeRows = await ev(`return document.querySelectorAll('[data-anchor="blk:H1"] .row').length`);
  out.gateAfterH1 = await ev(`return document.getElementById("gate").textContent`);
  out.approveDisabledAfterH1 = await ev(`return document.getElementById("approve").disabled`);
  out.reasonsAfterH1 = await ev(`return Array.from(document.querySelectorAll("#reasons li")).map((li) => li.textContent)`);
  // Comment on a two-line range of added lines inside the elevated block.
  await ev(`window.__pair = Array.from(document.querySelectorAll('[data-anchor="blk:H1"] .row.add')).find((r) => {
    const nx = r.nextElementSibling && r.nextElementSibling.nextElementSibling; // a comment slot sits between rows
    return nx && nx.classList.contains("add") && Number(nx.dataset.n) === Number(r.dataset.n) + 1; });
    window.__pair.querySelector(".cbtn").click()`);
  await until(`return !!document.querySelector(".comment textarea")`);
  await ev(`window.__pair.nextElementSibling.nextElementSibling.querySelector(".cbtn").dispatchEvent(new MouseEvent("click", { bubbles: true, shiftKey: true }))`);
  await ev(`const ta = document.querySelector(".comment textarea"); ta.value = "<img src=x onerror=alert(1)> Check the cap"; ta.dispatchEvent(new Event("input", { bubbles: true }))`);
  out.selectedRows = await ev(`return document.querySelectorAll(".row.sel").length`);
  await ev(`window.scrollTo(0, 700)`);
  await sleep(1500);
  // Reopen: everything comes back from the server, not from the old DOM.
  await send("Page.reload", { ignoreCache: true });
  await until(`return document.getElementById("title").textContent.includes("DEMO-401")`);
  await until(`return document.querySelectorAll(".comment .text").length > 0`);
  out.restoredComment = await ev(`return document.querySelector(".comment .text").textContent`);
  out.restoredRef = await ev(`return document.querySelector(".comment .ref").textContent`);
  out.restoredOpened = await ev(`return document.querySelector('[data-open-tag="H1"]').textContent`);
  out.restoredBlockOpen = await ev(`return document.querySelector('[data-anchor="blk:H1"]').open`);
  await sleep(300);
  out.restoredScrollY = await ev(`return Math.round(scrollY)`);
  out.commentInjected = await ev(`return document.querySelectorAll(".comment img").length`);
  // Open H2; "Go to Approve" scrolls to the button and focuses it.
  await ev(`document.querySelector('[data-anchor="blk:H2"] > summary').click()`);
  await until(`return !document.getElementById("approve").disabled`);
  out.h2OldSideRows = await ev(`return document.querySelectorAll('[data-anchor="blk:H2"] .row.del').length`);
  out.reasonsWhenEnabled = await ev(`return document.querySelectorAll("#reasons li").length`);
  await ev(`window.scrollTo(0, 0); document.getElementById("go-approve").click()`);
  await sleep(300);
  out.goApproveFocus = await ev(`return document.activeElement && document.activeElement.id`);
  out.approveInView = await ev(inView("#approve"));
  // Approve twice (double click): the result screen replaces the review.
  await ev(`const b = document.getElementById("approve"); b.click(); b.click();`);
  await until(`return !document.getElementById("result").hidden`);
  out.resultAfterApprove = await result();
  out.showResultHiddenOnResult = await ev(`return document.getElementById("show-result").hidden`);
  // Back to the review (read-only), then "Show result" again.
  await ev(`document.getElementById("back-to-review").click()`);
  await sleep(100);
  out.backToReview = await ev(`return { mainVisible: !document.getElementById("main").hidden, resultHidden: document.getElementById("result").hidden,
    showResult: !document.getElementById("show-result").hidden, goApprove: !document.getElementById("go-approve").hidden }`);
  out.commentButtonsVisibleAfterSubmit = await ev(`return Array.from(document.querySelectorAll(".cbtn")).filter(b => b.offsetParent).length`);
  await sleep(3500); // a poll does not take the reviewer away from the read-only review
  out.stillOnReviewAfterPoll = await ev(`return document.getElementById("result").hidden`);
  // Narrow display: diagrams stack in one column.
  await send("Emulation.setDeviceMetricsOverride", { width: 600, height: 900, deviceScaleFactor: 1, mobile: false });
  await sleep(200);
  out.narrowColumns = await ev(`return getComputedStyle(document.querySelector(".diagrams")).gridTemplateColumns.split(" ").length`);
  out.wideOverflow = await ev(`return document.documentElement.scrollWidth <= 620`);
  await ev(`document.getElementById("show-result").click()`);
  await sleep(100);
  out.showResultAgain = await result();
} else if (phase === "result") {
  await load();
  await until(`return !document.getElementById("result").hidden && !!document.getElementById("result").dataset.state`);
  out.result = await result();
} else {
  await load();
  await until(`return document.getElementById("result-heading").textContent === "Ready to merge"`, 10000);
  out.status = await ev(`return document.getElementById("result-heading").textContent`);
}
console.log(JSON.stringify(out));
ws.close();
const exited = new Promise((r) => proc.once("exit", r));
proc.kill();
await exited;
// Chromium helper processes can still write to the profile after the browser exits; cleanup is best effort.
try { fs.rmSync(dir, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 }); } catch { /* temporary profile */ }
