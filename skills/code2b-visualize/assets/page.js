// Review page: renders review data with DOM text nodes only (code and comments are data),
// saves every change to the local page server, and submits Approve once.
(() => {
  "use strict";
  const C = window.ReviewCore;
  const $ = (id) => document.getElementById(id);
  const hashToken = new URLSearchParams(location.hash.slice(1)).get("t");
  if (hashToken) sessionStorage.setItem("c2b-token", hashToken);
  const token = hashToken || sessionStorage.getItem("c2b-token");
  const now = () => new Date().toISOString();

  let review, state, adds, cacheKey;
  let dirty = false, saveTimer = null, saving = null, editing = null, lastRev = -1;
  const slots = new Map(); // "fileId:line" -> [slot elements in every place the line is shown]
  const fileSections = new Map(); // file id -> its <details> in the list of all changes
  let view = "review", lastStatus = null, chosenReview = false;

  function h(tag, attrs, ...kids) {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs || {})) {
      if (v == null || v === false) continue;
      if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else if (k === "class") e.className = v;
      else e.setAttribute(k, v === true ? "" : v);
    }
    for (const kid of kids.flat()) if (kid != null && kid !== false) e.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
    return e;
  }
  function s(tag, attrs, ...kids) {
    const e = document.createElementNS("http://www.w3.org/2000/svg", tag);
    for (const [k, v] of Object.entries(attrs || {})) if (v != null) e.setAttribute(k, v);
    for (const kid of kids.flat()) if (kid != null) e.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
    return e;
  }

  async function api(path, opts = {}) {
    const r = await fetch(path, Object.assign({}, opts, { headers: { "X-C2B-Token": token || "", "Content-Type": "application/json" } }));
    const body = await r.json().catch(() => ({}));
    if (!r.ok) throw Object.assign(new Error(body.error || "HTTP " + r.status), { body, code: r.status });
    return body;
  }

  // ---------- persistence: every change is cached locally and sent to the server
  function changed() {
    dirty = true;
    try { localStorage.setItem(cacheKey, JSON.stringify({ dirty: true, state })); } catch (_) { /* cache is optional */ }
    clearTimeout(saveTimer);
    saveTimer = setTimeout(save, 250);
  }
  async function save() {
    if (saving) return saving;
    clearTimeout(saveTimer);
    if (!dirty) return;
    dirty = false;
    saving = api("/api/state", { method: "PUT", body: JSON.stringify(state) })
      .then((merged) => {
        lastRev = merged.rev;
        mergeIn(merged);
        try { localStorage.setItem(cacheKey, JSON.stringify({ dirty, state })); } catch (_) { /* optional */ }
      })
      .catch((e) => { dirty = true; showStatus("Could not save to the page server (" + e.message + "). Your changes are kept in this page and will be saved when it is reachable.", "err"); })
      .finally(() => { saving = null; });
    return saving;
  }
  function mergeIn(remote) {
    const mine = editing && state.comments[editing.id];
    state = remote;
    if (mine && !state.submission) state.comments[editing.id] = mine.updated >= ((state.comments[editing.id] || {}).updated || "") ? mine : state.comments[editing.id];
  }

  // ---------- header and status
  function showStatus(text, kind) {
    const el = $("status");
    el.textContent = text;
    el.className = "status" + (kind ? " " + kind : "");
  }
  const isPolish = () => review && review.mode === "polish";
  function renderGate() {
    const g = C.approveState(review, state);
    const btn = $("approve");
    btn.disabled = !g.enabled;
    btn.textContent = isPolish() ? "Finish visual review" : "Approve";
    $("finish-title").textContent = isPolish() ? "Finish the visual review" : "Approve";
    $("go-approve").textContent = isPolish() ? "Go to Finish" : "Go to Approve";
    $("go-approve").hidden = g.submitted;
    if (isPolish()) $("gate").textContent = "Optional: comment on new or modified lines to request a change";
    else $("gate").textContent = g.total ? "Elevated sections opened: " + g.opened + " of " + g.total : "No elevated sections";
    btn.title = g.reasons.join("\n");
    $("reasons").replaceChildren(...(g.submitted ? [h("li", {}, isPolish() ? "Finished. This page is read-only now." : "Approved. This page is read-only now.")]
      : g.reasons.map((r) => h("li", {}, r))));
    document.body.classList.toggle("submitted", g.submitted);
    for (const b of review.blocks) {
      const tag = document.querySelector('[data-open-tag="' + b.id + '"]');
      if (tag) tag.textContent = state.opened[b.id] ? "opened" : "not opened";
    }
  }
  function renderDrift(st) {
    const d = st.drift || {};
    const moved = (d.committed || []).concat(d.upstream || []);
    const banner = $("drift");
    if (moved.length) {
      banner.hidden = false;
      banner.textContent = isPolish()
        ? "The repository now differs from the reviewed polish snapshot " + review.head.slice(0, 12) + " in: " + Array.from(new Set(moved)).join(", ") +
          ". This page shows the reviewed snapshot only. Claude Code re-reviews the complete polish diff before anything is committed."
        : "The branch now differs from the reviewed snapshot " + review.head.slice(0, 12) + " in: " + Array.from(new Set(moved)).join(", ") +
          ". This page shows the reviewed snapshot only. Claude Code will not report Ready to merge for different code.";
    } else if ((d.uncommitted || []).length) {
      banner.hidden = false;
      banner.textContent = "Uncommitted local changes (not part of this review): " + d.uncommitted.join(", ");
    } else banner.hidden = true;
  }
  // The result screen replaces the review once a submission exists; the review stays reachable read-only.
  function renderResult(st) {
    lastStatus = st;
    const r = C.resultView(review.mode, st.submission);
    if (!r) { setView("review"); return; }
    const sec = $("result");
    sec.dataset.state = r.state;
    sec.className = "result" + (r.kind ? " " + r.kind : "");
    $("result-label").textContent = isPolish() ? "Polish " + review.run + " · visual review" : review.ticket + " · final human review";
    $("result-heading").textContent = r.heading;
    $("result-detail").textContent = r.detail;
    $("result-step").textContent = r.step;
    setView(chosenReview ? "review" : "result");
  }
  function setView(v) {
    view = v;
    const hasResult = !!(lastStatus && lastStatus.submission);
    $("result").hidden = v !== "result";
    $("main").hidden = v === "result";
    $("finish").hidden = v === "result";
    $("show-result").hidden = !(hasResult && v === "review");
    document.body.classList.toggle("view-result", v === "result");
  }
  function renderStatus(st) {
    renderDrift(st);
    renderResult(st);
  }

  // ---------- diagrams
  function diagram(side) {
    const D = review.diagram, L = D.layout;
    const mk = (cls) => side + "-mk-" + cls;
    const defs = s("defs", {}, ["plain", "added", "removed"].map((cls) =>
      s("marker", { id: mk(cls), viewBox: "0 0 10 10", refX: "10", refY: "5", markerWidth: "7", markerHeight: "7", orient: "auto-start-reverse", class: "mk-" + cls },
        s("path", { d: "M0 0L10 5L0 10z", fill: cls === "added" ? "var(--add-fg)" : cls === "removed" ? "var(--del-fg)" : "var(--dim)" }))));
    const svg = s("svg", { viewBox: "0 0 " + L.width + " " + L.height, role: "img", "aria-label": (side === "before" ? "Before" : "After") + " dependency diagram" }, defs);
    const present = (o) => !!o[side];
    const pair = new Map();
    for (const e of D.edges) {
      if (!present(e)) continue;
      const a = L.nodes[e.from], b = L.nodes[e.to];
      const k = e.from + ">" + e.to, i = pair.get(k) || 0;
      pair.set(k, i + 1);
      const cls = side === "before" && !e.after ? "removed" : side === "after" && !e.before ? "added" : "plain";
      const x1 = a.x + a.w, y1 = a.y + a.h / 2, x2 = b.x, y2 = b.y + b.h / 2;
      const back = x2 <= x1;
      const d = back ? "M" + (a.x + a.w / 2) + " " + (a.y + a.h) + " C" + (a.x + a.w / 2) + " " + (Math.max(a.y, b.y) + a.h + 40) + " " + (b.x + b.w / 2) + " " + (Math.max(a.y, b.y) + b.h + 40) + " " + (b.x + b.w / 2) + " " + (b.y + b.h)
        : "M" + x1 + " " + y1 + " C" + (x1 + 35) + " " + y1 + " " + (x2 - 35) + " " + y2 + " " + x2 + " " + y2;
      const prefix = cls === "added" ? "+ " : cls === "removed" ? "− " : "";
      const label = prefix + e.label + (e.certainty === "uncertain" ? " (uncertain)" : "");
      const lx = back ? (a.x + b.x + a.w) / 2 : (x1 + x2) / 2, ly = back ? Math.max(a.y, b.y) + a.h + 34 : (y1 + y2) / 2 - 4 - i * 13;
      svg.append(s("g", { class: "e " + cls + (e.certainty === "uncertain" ? " uncertain" : "") },
        s("title", {}, label + (e.evidence && e.evidence.length ? " — evidence: " + e.evidence.join(", ") : "")),
        s("path", { d, "marker-end": "url(#" + mk(cls) + ")" }),
        s("text", { x: lx, y: ly, "text-anchor": "middle" }, label)));
    }
    for (const n of D.nodes) {
      const p = L.nodes[n.id];
      if (!present(n)) { svg.append(s("g", { class: "n ghost" }, s("rect", { x: p.x, y: p.y, width: p.w, height: p.h, rx: 4 }))); continue; }
      const st = side === "before" && !n.after ? "removed" : side === "after" && !n.before ? "added" : n.changed ? "changed" : "";
      const label = n.label.length > 26 ? n.label.slice(0, 25) + "…" : n.label;
      const g = s("g", { class: "n " + st, tabindex: n.file ? "0" : null },
        s("title", {}, n.label + (n.file ? " — " + n.file : "") + (n.note ? " — " + n.note : "")),
        s("rect", { x: p.x, y: p.y, width: p.w, height: p.h, rx: 4 }),
        s("text", { x: p.x + 8, y: p.y + 19 }, label),
        s("text", { x: p.x + 8, y: p.y + 36, class: "st" }, st ? st.toUpperCase() : (n.kind || "")));
      if (n.file) {
        const go = () => goToCode(n, side);
        g.addEventListener("click", go);
        g.addEventListener("keydown", (ev) => { if (ev.key === "Enter") go(); });
      }
      svg.append(g);
    }
    return h("figure", {}, h("figcaption", {}, side === "before" ? "Before: original ticket base " + review.base.slice(0, 8) : "After: reviewed head " + review.head.slice(0, 8)), svg);
  }

  // ---------- click a diagram node to see its code
  function navNote(text) { const el = $("nav-note"); if (el) el.textContent = text; }
  function clearFrame() {
    document.querySelectorAll(".row.fr").forEach((r) => r.classList.remove("fr", "fr-first", "fr-last"));
    document.querySelectorAll(".frame-note").forEach((e) => e.remove());
  }
  function openSection(d) {
    if (!d.open) d.open = true; // the toggle event saves the expanded state
    d.fill(); // hunks are rendered lazily; render them now so rows exist
  }
  // Frames the visible rows of the span: per hunk box, every row from the first to the last row in the span.
  function frameRows(d, t) {
    const key = t.side === "old" ? "o" : "n";
    const framed = [];
    for (const box of d.querySelectorAll(".diff")) {
      const rows = Array.from(box.querySelectorAll('.row[data-file="' + t.file + '"]'));
      const inSpan = rows.map((r) => { const v = r.dataset[key]; return v != null && v !== "" && Number(v) >= t.start && Number(v) <= t.end; });
      const a = inSpan.indexOf(true), b = inSpan.lastIndexOf(true);
      if (a < 0) continue;
      for (let i = a; i <= b; i++) { rows[i].classList.add("fr"); framed.push(rows[i]); }
      rows[a].classList.add("fr-first");
      rows[b].classList.add("fr-last");
    }
    if (framed.length && t.partial) framed[0].before(h("div", { class: "frame-note" }, "Partly outside the diff: only the changed part of this code is shown."));
    return framed;
  }
  function goToCode(n, side) {
    clearFrame();
    const t = C.nodeTarget(review, n, side);
    if (t.kind === "none") return;
    const d = t.kind === "not-in-diff" ? null : fileSections.get(t.file);
    if (!d) { navNote(n.label + ": not changed in this ticket."); return; }
    navNote("");
    openSection(d);
    requestAnimationFrame(() => {
      const rows = t.kind === "frame" ? frameRows(d, t) : [];
      (rows[0] || d).scrollIntoView({ block: rows.length ? "center" : "start" });
    });
  }

  // ---------- diffs and comments
  function lineRow(f, ln, place) {
    const sign = ln.t === "add" ? "+" : ln.t === "del" ? "−" : " ";
    let btn = "";
    if (ln.t === "add") btn = h("button", { type: "button", class: "cbtn", "aria-label": "Comment on " + f.path + " line " + ln.n, title: "Comment (Shift+click to extend a range)", onclick: (ev) => startComment(f, ln.n, place, ev.shiftKey) }, "+");
    return h("div", { class: "row " + ln.t, "data-file": f.id, "data-n": ln.t === "del" ? null : ln.n, "data-o": ln.t === "add" ? null : ln.o },
      h("span", { class: "no" }, ln.o != null ? ln.o : ""), h("span", { class: "no" }, ln.n != null && ln.t !== "del" ? ln.n : ""),
      h("span", {}, btn), h("span", { class: "sg" }, sign), h("span", { class: "code" }, ln.s));
  }
  function renderHunks(f, hunkIds, place) {
    if (f.binary) return h("p", { class: "note" }, "Binary file; no text diff.");
    const hunks = f.hunks.filter((x) => !hunkIds || hunkIds.includes(x.id));
    if (!hunks.length) return h("p", { class: "note" }, f.status === "R" ? "Renamed without content changes." : "No text changes (mode or rename only).");
    return hunks.map((hk) => {
      const box = h("div", { class: "diff" }, h("div", { class: "hh" }, hk.header));
      for (const ln of hk.lines) {
        box.append(lineRow(f, ln, place));
        if (ln.t === "add") {
          const slot = h("div", { class: "slot", "data-key": f.id + ":" + ln.n, "data-place": place });
          const k = f.id + ":" + ln.n;
          if (!slots.has(k)) slots.set(k, []);
          slots.get(k).push(slot);
          box.append(slot);
        }
      }
      return box;
    });
  }
  function startComment(f, n, place, extend) {
    if (state.submission) return;
    if (extend && editing && editing.file === f.id && editing.place === place) {
      const r = C.extendRange(adds, f.id, editing.anchor, n);
      if (!r) { showStatus("A comment range can only cover consecutive new or modified lines.", "err"); return; }
      Object.assign(state.comments[editing.id], r, { updated: now() });
      changed();
      return renderComments();
    }
    if (!C.canComment(adds, f.id, n)) return;
    const id = "c" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
    const t = now();
    state.comments[id] = { file: f.id, start: n, end: n, text: "", created: t, updated: t, deleted: false };
    editing = { id, file: f.id, anchor: n, place };
    changed();
    renderComments();
  }
  function closeEditor() {
    if (!editing) return;
    const c = state.comments[editing.id];
    if (c && !c.text.trim()) { c.deleted = true; c.updated = now(); changed(); }
    editing = null;
    renderComments();
  }
  function commentBox(id, c, slot, f) {
    const ref = f.path + ":" + c.start + (c.end !== c.start ? "–" + c.end : "");
    if (editing && editing.id === id && slot.dataset.place === editing.place) {
      const ta = h("textarea", { "aria-label": "Comment on " + ref, placeholder: "Comment on the new code (optional)…" });
      ta.value = c.text;
      ta.addEventListener("input", () => { c.text = ta.value; c.updated = now(); changed(); });
      ta.addEventListener("keydown", (ev) => { if (ev.key === "Escape") closeEditor(); });
      setTimeout(() => ta.focus({ preventScroll: true }), 0);
      return h("div", { class: "comment" }, h("div", { class: "ref" }, ref + "  ·  Shift+click another + to extend the range"), ta,
        h("div", { class: "acts" }, h("button", { type: "button", onclick: () => { c.deleted = true; c.updated = now(); editing = null; changed(); renderComments(); } }, "Delete"),
          h("button", { type: "button", onclick: closeEditor }, "Done")));
    }
    return h("div", { class: "comment" }, h("div", { class: "ref" }, ref), h("p", { class: "text" }, c.text),
      state.submission ? null : h("div", { class: "acts" },
        h("button", { type: "button", onclick: () => { c.deleted = true; c.updated = now(); changed(); renderComments(); } }, "Delete"),
        h("button", { type: "button", onclick: () => { editing = { id, file: c.file, anchor: c.start, place: slot.dataset.place }; renderComments(); } }, "Edit")));
  }
  function renderComments() {
    for (const list of slots.values()) for (const el of list) el.replaceChildren();
    document.querySelectorAll(".row.sel").forEach((r) => r.classList.remove("sel"));
    const files = new Map(review.files.map((f) => [f.id, f]));
    for (const [id, c] of Object.entries(state.comments)) {
      if (c.deleted || !files.has(c.file)) continue;
      if (!c.text.trim() && !(editing && editing.id === id)) continue;
      for (const slot of slots.get(c.file + ":" + c.end) || []) slot.append(commentBox(id, c, slot, files.get(c.file)));
      if (editing && editing.id === id) {
        document.querySelectorAll('[data-place="' + editing.place + '"] .row[data-file="' + c.file + '"]').forEach((r) => {
          const n = Number(r.dataset.n);
          if (r.classList.contains("add") && n >= c.start && n <= c.end) r.classList.add("sel");
        });
      }
    }
  }

  // ---------- collapsible sections with persisted state
  function details(key, cls, defaultOpen, summary, body, onOpen) {
    const ex = state.expanded[key];
    const d = h("details", { class: cls, "data-anchor": key, "data-place": key, open: ex ? ex.v : defaultOpen }, h("summary", {}, summary));
    let filled = false;
    const fill = () => { if (!filled) { filled = true; d.append(h("div", { class: "inner" }, body())); renderComments(); } };
    d.fill = fill;
    if (d.open) fill();
    d.addEventListener("toggle", () => {
      if (d.open) { fill(); if (onOpen) onOpen(); }
      state.expanded[key] = { v: d.open, ts: now() };
      changed();
    });
    return d;
  }

  function render() {
    const main = $("main");
    main.replaceChildren();
    if (isPolish()) {
      document.title = "Polish " + review.run + " visual review";
      $("title").textContent = "Polish " + review.run + ": " + review.title;
      $("snapshot").textContent = "Reviewed polish snapshot " + review.base.slice(0, 8) + " → " + review.head.slice(0, 8) + " on " + review.branch + " · " +
        review.files.length + " files · local polish review passed · optional review, no merge gates";
    } else {
      document.title = review.ticket + " review";
      $("title").textContent = review.ticket + ": " + review.title;
      const cl = review.clearance || {};
      $("snapshot").textContent = "Reviewed snapshot " + review.base.slice(0, 8) + " → " + review.head.slice(0, 8) + " on " + review.branch + " · " +
        review.commits.length + " commits · " + review.files.length + " files · CodeRabbit: completed, 0 findings (" + cl.source + ")";
    }
    if (review.summary) main.append(h("p", {}, review.summary));
    if (isPolish() && (review.changes || []).length) {
      main.append(h("h2", { "data-anchor": "approved" }, "Approved changes in this polish run"));
      main.append(h("ul", { class: "facts" }, review.changes.map((c) => h("li", {}, (c.id ? c.id + ": " : "") + c.text))));
    }

    const hasDiagram = (review.diagram.nodes || []).length > 0;
    if (hasDiagram || !isPolish()) {
    main.append(h("h2", { "data-anchor": "deps" }, "Dependencies before and after"));
    main.append(h("div", { class: "diagrams" }, diagram("before"), diagram("after")));
    main.append(h("p", { class: "legend" }, h("span", { class: "tag t-added" }, "ADDED"), h("span", { class: "tag t-removed" }, "REMOVED"),
      h("span", { class: "tag t-changed" }, "CHANGED"), h("span", {}, "Dotted line or “(uncertain)”: relation not verified in the code. Empty dotted box: not present on that side. Click a box to see its code: Before shows the old side, After the new side.")));
    main.append(h("p", { id: "nav-note", class: "nav-note", "aria-live": "polite" }));
    }
    const cons = review.diagram.consequences || [];
    if (cons.length) {
      main.append(h("h2", { "data-anchor": "effects" }, "What the change does"));
      main.append(h("ul", { class: "facts" }, cons.map((c) => h("li", {}, c.certainty === "uncertain" ? h("span", { class: "tag t-plain" }, "UNCERTAIN") : null, c.text, " ",
        h("span", { class: "ev" }, (c.evidence || []).join(", "))))));
    }

    const fileById = new Map(review.files.map((f) => [f.id, f]));
    if (!isPolish()) {
      main.append(h("h2", { "data-anchor": "elevated" }, review.blocks.length ? "Elevated changes: open each section to enable Approve" : "Elevated changes"));
      if (!review.blocks.length) main.append(h("p", { class: "note" }, "None. Approve is available; reading the changes below is up to you."));
    }
    for (const b of review.blocks) {
      const origin = b.origin ? h("span", { class: "tag t-changed" }, b.origin.toUpperCase()) : null;
      const sum = [h("span", { class: "tag t-plain", "data-open-tag": b.id }, state.opened[b.id] ? "opened" : "not opened"), origin,
        h("span", { class: "desc" }, "High-risk " + b.index + ": " + b.description)];
      const body = () => {
        const out = [];
        if (b.status !== "mapped") {
          out.push(h("p", { class: "problem" }, b.status === "missing-reference" ? "This elevated item has no code reference yet. Approve stays blocked until Claude Code locates the code with you."
            : "The reference could not be mapped: " + b.problems.join("; ") + ". Approve stays blocked until Claude Code locates the code with you."));
        }
        if (b.reference) out.push(h("p", { class: "path" }, "Reference: " + b.reference));
        for (const fr of b.fragments) {
          const f = fileById.get(fr.file);
          const key = "frag:" + b.id + ":" + fr.file + ":" + fr.symbol;
          out.push(details(key, "file", true, [h("span", { class: "tag " + (fr.change === "added" ? "t-added" : fr.change === "deleted" ? "t-removed" : "t-changed") }, fr.change.toUpperCase()),
            h("span", { class: "path" }, fr.path + " · " + fr.symbol + (fr.side === "old" ? " (shown on the old side)" : ""))], () => renderHunks(f, fr.hunks, key)));
        }
        return out;
      };
      const d = details("blk:" + b.id, "block", false, sum, body, () => {
        if (!state.opened[b.id]) { state.opened[b.id] = now(); changed(); renderGate(); }
      });
      if (d.open && !state.opened[b.id]) { state.opened[b.id] = now(); changed(); }
      main.append(d);
    }

    main.append(h("h2", { "data-anchor": "files" }, isPolish()
      ? "All changes (" + review.files.length + " files from the polish base)"
      : "All changes (" + review.files.length + " files, " + review.commits.length + " commits from the original ticket base)"));
    const many = review.files.length > 12;
    for (const f of review.files) {
      const st = { A: ["ADDED", "t-added"], D: ["DELETED", "t-removed"], R: ["RENAMED", "t-changed"], C: ["COPIED", "t-changed"] }[f.status] || ["MODIFIED", "t-changed"];
      const name = f.status === "R" ? f.old_path + " → " + f.path : f.path;
      const key = "file:" + f.id;
      const d = details(key, "file", !many, [h("span", { class: "tag " + st[1] }, st[0]), h("span", { class: "path" }, name), h("span", { class: "dim" }, "  +" + f.added + " −" + f.removed)],
        () => renderHunks(f, null, key));
      fileSections.set(f.id, d);
      main.append(d);
    }
    renderComments();
    renderGate();
  }

  // ---------- scroll position
  function trackScroll() {
    let t = null;
    addEventListener("scroll", () => {
      clearTimeout(t);
      t = setTimeout(() => {
        if (view !== "review") return; // the result screen has no review position to keep
        const top = document.querySelector(".bar").offsetHeight;
        const anchors = Array.from(document.querySelectorAll("[data-anchor]"));
        const a = anchors.find((el) => el.getBoundingClientRect().bottom > top + 4);
        state.ui.scroll = { y: scrollY, anchor: a ? a.dataset.anchor : null, offset: a ? Math.round(a.getBoundingClientRect().top - top) : 0, ts: now() };
        changed();
      }, 300);
    }, { passive: true });
  }
  function restoreScroll() {
    const sc = state.ui.scroll;
    if (!sc) return;
    const el = sc.anchor && document.querySelector('[data-anchor="' + CSS.escape(sc.anchor) + '"]');
    const top = document.querySelector(".bar").offsetHeight;
    scrollTo(0, el ? el.getBoundingClientRect().top + scrollY - top - sc.offset : sc.y);
  }

  // ---------- approve and polling
  $("approve").addEventListener("click", async () => {
    const btn = $("approve");
    if (btn.disabled) return;
    btn.disabled = true;
    closeEditor();
    showStatus(isPolish() ? "Finishing the visual review…" : "Submitting approval…");
    try {
      await save();
      if (dirty) await save();
      const res = await api("/api/approve", { method: "POST", body: JSON.stringify({ rev: state.rev }) });
      state.submission = { id: res.submission_id };
      showStatus("");
      chosenReview = false;
      renderGate();
      renderStatus(res.status);
      scrollTo(0, 0);
      $("result-heading").focus({ preventScroll: true });
    } catch (e) {
      const reasons = (e.body && (e.body.reasons || (e.body.comments || []).map((c) => c.reason))) || [];
      showStatus((isPolish() ? "Finishing was not accepted: " : "Approve was not accepted: ") + e.message + (reasons.length ? " — " + reasons.join("; ") : ""), "err");
      renderGate();
    }
  });

  $("go-approve").addEventListener("click", (ev) => {
    ev.preventDefault();
    $("finish").scrollIntoView({ block: "center" });
    const btn = $("approve");
    (btn.disabled ? $("finish-title") : btn).focus({ preventScroll: true });
  });
  $("show-result").addEventListener("click", (ev) => {
    ev.preventDefault();
    chosenReview = false;
    setView("result");
    scrollTo(0, 0);
    $("result-heading").focus({ preventScroll: true });
  });
  $("back-to-review").addEventListener("click", (ev) => {
    ev.preventDefault();
    chosenReview = true;
    setView("review");
    requestAnimationFrame(restoreScroll);
  });
  // A click anywhere in the diff list removes the frame drawn by a node click.
  $("main").addEventListener("click", (ev) => {
    if (ev.target.closest && ev.target.closest("details.file, details.block")) clearFrame();
  });

  async function poll() {
    try {
      const st = await api("/api/status");
      if (!dirty && !saving && !editing) {
        const remote = await api("/api/state");
        if (remote.rev !== lastRev) { lastRev = remote.rev; state = remote; renderComments(); renderGate(); }
      }
      if ($("status").classList.contains("err") && !st.submission) showStatus("");
      renderStatus(st);
      if (dirty) save();
    } catch (e) {
      if (e.code === 403) showStatus("This page is not authorized. Open it through the link Claude Code printed.", "err");
      else showStatus("The page server is not reachable. Your changes are kept in this page; ask Claude Code to restart the review page.", "err");
    }
  }

  async function start() {
    if (!token) { showStatus("Missing access token. Open this page through the link Claude Code printed.", "err"); return; }
    try {
      review = await api("/api/review");
      state = await api("/api/state");
    } catch (e) {
      showStatus("Could not load the review: " + e.message, "err");
      return;
    }
    lastRev = state.rev;
    cacheKey = "c2bviz:" + review.session_key;
    adds = C.addedLines(review);
    try {
      const cached = JSON.parse(localStorage.getItem(cacheKey) || "null");
      if (cached && cached.dirty && cached.state && cached.state.session_key === review.session_key) { state = Object.assign({}, cached.state, { submission: state.submission }); dirty = true; await save(); }
    } catch (_) { /* cache is optional */ }
    render();
    requestAnimationFrame(restoreScroll);
    trackScroll();
    await poll();
    setInterval(poll, 3000);
  }
  start();
})();
