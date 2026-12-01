// Drives the review page in headless Chromium over the DevTools protocol.
// Usage: node page_e2e.mjs <chromium-binary> <page-url> <phase: review|ready>
import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const [chrome, url, phase] = process.argv.slice(2);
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
  if (r.result.exceptionDetails) throw new Error(r.result.exceptionDetails.exception?.description || "eval failed");
  return r.result.result.value;
};
const until = async (expr, ms = 8000) => { for (let t = 0; t < ms; t += 100) { if (await ev(expr)) return true; await sleep(100); } throw new Error("timeout: " + expr); };
const load = async () => { await send("Page.navigate", { url }); await until(`return document.getElementById("title").textContent.includes("DEMO-401")`); };
const out = {};
await send("Page.enable");
await send("Runtime.enable");

if (phase === "review") {
  await load();
  out.gateInitial = await ev(`return document.getElementById("gate").textContent`);
  out.approveDisabledInitially = await ev(`return document.getElementById("approve").disabled`);
  out.diagramNodes = await ev(`return Array.from(document.querySelectorAll("figure svg .n:not(.ghost) .st")).map(e => e.textContent)`);
  out.injectedElements = await ev(`return document.querySelectorAll("main .diff b, main .diff img, main .diff script").length`);
  out.markupShownAsText = await ev(`return Array.from(document.querySelectorAll(".row .code")).some(e => e.textContent.includes("<b>bold</b>"))`);
  out.commentButtonsOnDeletedOrContext = await ev(`return document.querySelectorAll(".row.del .cbtn, .row.ctx .cbtn").length`);
  // Open H1: its changed code is displayed, and the gate counts it.
  await ev(`document.querySelector('[data-anchor="blk:H1"] > summary').click()`);
  await until(`return document.querySelector('[data-open-tag="H1"]').textContent === "opened"`);
  out.h1CodeRows = await ev(`return document.querySelectorAll('[data-anchor="blk:H1"] .row').length`);
  out.gateAfterH1 = await ev(`return document.getElementById("gate").textContent`);
  out.approveDisabledAfterH1 = await ev(`return document.getElementById("approve").disabled`);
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
  // Open H2, approve twice (double click), and check the state shown.
  await ev(`document.querySelector('[data-anchor="blk:H2"] > summary').click()`);
  await until(`return !document.getElementById("approve").disabled`);
  out.h2OldSideRows = await ev(`return document.querySelectorAll('[data-anchor="blk:H2"] .row.del').length`);
  await ev(`const b = document.getElementById("approve"); b.click(); b.click();`);
  await until(`return document.getElementById("status").textContent.startsWith("Approved")`);
  out.statusAfterApprove = await ev(`return document.getElementById("status").textContent`);
  out.commentButtonsVisibleAfterSubmit = await ev(`return Array.from(document.querySelectorAll(".cbtn")).filter(b => b.offsetParent).length`);
  // Narrow display: diagrams stack in one column.
  await send("Emulation.setDeviceMetricsOverride", { width: 600, height: 900, deviceScaleFactor: 1, mobile: false });
  await sleep(200);
  out.narrowColumns = await ev(`return getComputedStyle(document.querySelector(".diagrams")).gridTemplateColumns.split(" ").length`);
  out.wideOverflow = await ev(`return document.documentElement.scrollWidth <= 620`);
} else {
  await load();
  await until(`return document.getElementById("status").textContent === "Ready to merge"`, 10000);
  out.status = await ev(`return document.getElementById("status").textContent`);
}
console.log(JSON.stringify(out));
ws.close();
const exited = new Promise((r) => proc.once("exit", r));
proc.kill();
await exited;
fs.rmSync(dir, { recursive: true, force: true, maxRetries: 5, retryDelay: 200 });
