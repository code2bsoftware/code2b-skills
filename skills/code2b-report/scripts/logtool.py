#!/usr/bin/env python3
"""code2b-report log tool: entry identities, log-layout migration, Polish records, ticket entries,
pending log changes and log-only commits.

Standard library only. Run with `python3 -I`. Prints JSON; exit code 2 is a refusal
whose "error" is reported as stated. Never deletes or rewrites an entry that a plan
does not name, never touches files outside the project log layout, and never pushes.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

# Target file -> legacy locations, oldest layout first.
LAYOUT = {
    "docs/history/code-changes.md": ["docs/log/code-changes.md", "docs/logs/code-changes.md"],
    "docs/history/diff_mutations.md": ["docs/log/diff_mutations.md", "docs/logs/diff_mutations.md"],
    "docs/history/full_mutations.md": ["docs/log/full_mutations.md", "docs/logs/full_mutations.md"],
    "docs/retrospective/human-review-comments.md": ["docs/logs/comments.md", "docs/log/comments.md"],
    "docs/retrospective/doc-issues.md": [],
}
LEGACY_DIRS = ["docs/log", "docs/logs"]
HEADINGS = {
    "docs/retrospective/human-review-comments.md": ("# Review comments", "# Human review comments"),
}
RETRO = ("docs/retrospective/doc-issues.md", "docs/retrospective/human-review-comments.md")
STATUS_FILES = ("docs/history/code-changes.md",) + RETRO
STATUSES = ("None", "unfinished", "finished", "declined", "blocked", "half-done")
WITH_REASON = ("declined", "blocked", "half-done")

SEP_RE = re.compile(r"^\s*---\s*$")
FIELD_RE = re.compile(r"^- \*\*([^*]+):\*\*\s*(.*)$")
POLISH_RE = re.compile(r"^- \*\*Polish:\*\*\s*(.*?)\s*$")
START_RE = re.compile(r"^(- \*\*[^*]+:\*\*|## )")
START_KEY_RE = re.compile(r"^(?:- \*\*([^*]+):\*\*|(## ))")


def start_key(line):
    m = START_KEY_RE.match(line)
    return (m.group(1) or m.group(2)) if m else None


class Fail(Exception):
    def __init__(self, message, **extra):
        super().__init__(message)
        self.extra = extra


def emit(data):
    json.dump(data, sys.stdout, indent=1, ensure_ascii=False)
    sys.stdout.write("\n")


# ---------------------------------------------------------------- parsing

def kind_of(path):
    name = Path(path).name
    if name == "code-changes.md":
        return "code-changes"
    if name in ("diff_mutations.md", "full_mutations.md"):
        return "mutations"
    return "id-entries"  # human-review comments, doc issues


def parse(text):
    """Split a log into preamble and entries, keeping exact line spans.

    Returns (lines, segments) where segments[k] = {"start", "end", "sep_after",
    "entry": (s, e) or None}. Lines s..e-1 are the entry's own lines.
    """
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    segs, start = [], 0
    for i, ln in enumerate(lines + ["---"]):
        if i == len(lines) or SEP_RE.match(ln):
            segs.append({"start": start, "end": i, "sep_after": i if i < len(lines) else None})
            start = i + 1
    # A union merge (`.gitattributes` merge=union) of two appends can drop the `---` between two
    # entries. An entry's first field (or a `## ` record heading) repeating in a segment starts a new entry.
    split = []
    for seg in segs:
        s = next((i for i in range(seg["start"], seg["end"]) if START_RE.match(lines[i])), None)
        cuts = [] if s is None else [i for i in range(s + 1, seg["end"]) if start_key(lines[i]) == start_key(lines[s])]
        bounds = [seg["start"]] + cuts + [seg["end"]]
        for j in range(len(bounds) - 1):
            last = j == len(bounds) - 2
            split.append({"start": bounds[j], "end": bounds[j + 1], "sep_after": seg["sep_after"] if last else None})
    segs = split
    for seg in segs:
        s = next((i for i in range(seg["start"], seg["end"]) if START_RE.match(lines[i])), None)
        if s is None:
            seg["entry"] = None
            continue
        e = seg["end"]
        while e > s and not lines[e - 1].strip():
            e -= 1
        seg["entry"] = (s, e)
    return lines, segs


def fields(entry_lines):
    out = {}
    for ln in entry_lines:
        m = FIELD_RE.match(ln)
        if m:
            out.setdefault(m.group(1).strip().lower(), m.group(2).strip())
    return out


def content_hash(entry_lines):
    kept = [ln.rstrip() for ln in entry_lines if ln.strip() and not POLISH_RE.match(ln)]
    return hashlib.sha256("\n".join(kept).encode("utf-8")).hexdigest()


def polish_of(entry_lines):
    for ln in entry_lines:
        m = POLISH_RE.match(ln)
        if m:
            raw = m.group(1)
            value, _, reason = raw.partition("->")
            return {"value": value.strip(), "reason": reason.strip() or None, "raw": raw}
    return {"value": "None", "reason": None, "raw": None}


def entries(text, path):
    kind = kind_of(path)
    lines, segs = parse(text)
    out, seen = [], {}
    for k, seg in enumerate(segs):
        if not seg["entry"]:
            continue
        s, e = seg["entry"]
        own = lines[s:e]
        f = fields(own)
        if kind == "code-changes":
            if "correction of" in f:
                base = "correction|%s|%s" % (f["correction of"], f.get("date", ""))
            else:
                base = "%s|%s" % (f.get("ticket", "").split(":")[0].strip().upper(), f.get("date", ""))
        elif kind == "mutations":
            base = own[0].strip() if own[0].startswith("## ") else ""
        else:
            base = f.get("id", "")
        if not base.strip("|"):
            base = "hash:" + content_hash(own)[:16]
        seen[base] = seen.get(base, 0) + 1
        ident = base if seen[base] == 1 else "%s#%d" % (base, seen[base])
        item = {"id": ident, "hash": content_hash(own), "segment": k, "lines": [s + 1, e],
                "first_line": own[0][:160]}
        if kind == "code-changes":
            item["kind"] = "correction" if "correction of" in f else "change"
            item["problems"] = f.get("problems")
            item["code_smells"] = f.get("code smells")
            item["docs"] = f.get("docs")
        if kind != "mutations":
            item["polish"] = polish_of(own)
        out.append(item)
    return out


# ---------------------------------------------------------------- repository access

def read(root, rel):
    p = Path(root) / rel
    return p.read_text(encoding="utf-8") if p.exists() else None


def git_show(root, rev, rel):
    proc = subprocess.run(["git", "-C", str(root), "show", "%s:%s" % (rev, rel)], capture_output=True)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace")
        if "does not exist" in err or "exists on disk, but not in" in err:
            return None
        raise Fail("git show %s:%s failed" % (rev, rel), git_output=err.strip())
    return proc.stdout.decode("utf-8")


# ---------------------------------------------------------------- layout and migration

def compare(new_items, old_items):
    """Classify a legacy file against the target by entry identity and content."""
    new = {i["id"]: i["hash"] for i in new_items}
    conflicts = [i["id"] for i in old_items if i["id"] in new and new[i["id"]] != i["hash"]]
    only_old = [i["id"] for i in old_items if i["id"] not in new]
    if conflicts:
        state = "conflict"
    elif not only_old:
        state = "contained"  # every legacy entry is already in the target
    else:
        state = "diverged"
    return {"state": state, "conflicts": conflicts, "legacy_only": only_old}


def merge(seqs):
    """Lossless merge of entry sequences (oldest layout first), each entry once.

    Shared entries keep their relative order; entries found in only one file are
    placed in the gap where they occur, older layouts first.
    """
    merged = []
    for seq in seqs:
        merged = merge_two(merged, seq)
    return merged


def merge_two(a, b):
    ida, idb = [x["id"] for x in a], [x["id"] for x in b]
    n, m = len(ida), len(idb)
    lcs = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            lcs[i][j] = lcs[i + 1][j + 1] + 1 if ida[i] == idb[j] else max(lcs[i + 1][j], lcs[i][j + 1])
    out, i, j = [], 0, 0
    while i < n or j < m:
        if i < n and j < m and ida[i] == idb[j]:
            out.append(b[j] if b[j].get("polished") else a[i])
            i, j = i + 1, j + 1
        elif i < n and (j == m or lcs[i + 1][j] >= lcs[i][j + 1]):
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    return out


def with_text(text, path):
    lines, _ = parse(text)
    items = entries(text, path)
    for it in items:
        it["text"] = "\n".join(lines[it["lines"][0] - 1:it["lines"][1]])
        it["polished"] = bool(it.get("polish", {}).get("raw"))
    pre_end = next((it["lines"][0] - 1 for it in items), len(lines))
    preamble = "\n".join(lines[:pre_end]).rstrip()
    return preamble, items


def plan_layout(root):
    report = []
    for target, legacy in LAYOUT.items():
        tt = read(root, target)
        row = {"target": target, "target_exists": tt is not None, "legacy": []}
        t_items = entries(tt, target) if tt is not None else []
        for old in legacy:
            ot = read(root, old)
            if ot is None:
                continue
            o_items = entries(ot, old)
            cmp = compare(t_items, o_items) if tt is not None else {
                "state": "legacy-only", "conflicts": [], "legacy_only": [i["id"] for i in o_items]}
            row["legacy"].append(dict(path=old, entries=len(o_items), **cmp))
        row["action"] = ("none" if not row["legacy"] else
                         "blocked-conflict" if any(l["state"] == "conflict" for l in row["legacy"]) else "migrate")
        report.append(row)
    known = {p for v in LAYOUT.values() for p in v}
    unknown = []
    for d in LEGACY_DIRS:
        p = Path(root) / d
        if p.is_dir():
            unknown += [str(f.relative_to(root)) for f in sorted(p.rglob("*")) if f.is_file()
                        and str(f.relative_to(root)) not in known]
    return {"targets": report, "unknown_legacy_files": unknown,
            "migration_needed": any(r["action"] != "none" for r in report),
            "blocked": [r["target"] for r in report if r["action"] == "blocked-conflict"]}


def render(preamble, items):
    body = "\n\n---\n\n".join(it["text"] for it in items)
    if preamble and body:
        return preamble + "\n\n" + body + "\n"
    return (preamble or body) + "\n"


def migrate(root, apply):
    plan = plan_layout(root)
    results = []
    for row in plan["targets"]:
        if row["action"] != "migrate":
            results.append({"target": row["target"], "result": "skipped" if row["action"] == "none" else
                            "refused: same entry with different content in two files", "detail": row["legacy"]})
            continue
        target = row["target"]
        sources = [l["path"] for l in row["legacy"]]
        seqs, preamble = [], None
        for src in sources + ([target] if row["target_exists"] else []):
            pre, items = with_text(read(root, src), src)
            seqs.append(items)
            preamble = pre if pre else preamble
        if target in HEADINGS and preamble:
            old, new = HEADINGS[target]
            preamble = "\n".join(new if ln.strip() == old else ln for ln in preamble.split("\n"))
        merged = merge(seqs)
        text = render(preamble or "", merged)
        expect = {(it["id"], it["hash"]) for seq in seqs for it in seq}
        got = {(it["id"], it["hash"]) for it in entries(text, target)}
        if not expect <= got:
            results.append({"target": target, "result": "refused: merged file would lose entries"})
            continue
        res = {"target": target, "sources": sources, "entries": len(merged), "text": None if apply else text}
        if apply:
            p = Path(root) / target
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")
            check = {(it["id"], it["hash"]) for it in entries(p.read_text(encoding="utf-8"), target)}
            if not expect <= check:
                raise Fail("written file does not contain every entry; legacy files kept", target=target)
            for src in sources:
                (Path(root) / src).unlink()
            res["result"] = "migrated"
        else:
            res["result"] = "planned"
        results.append(res)
    if apply:
        for d in LEGACY_DIRS:
            p = Path(root) / d
            if p.is_dir() and not any(p.iterdir()):
                p.rmdir()
    return {"applied": apply, "results": results, "unknown_legacy_files": plan["unknown_legacy_files"]}


# ---------------------------------------------------------------- Polish records

def status_line(to, reason):
    if to in WITH_REASON:
        if not reason or not reason.strip() or "\n" in reason or "->" in reason:
            raise Fail("status %r needs a one-line reason without '->'" % to)
        return "- **Polish:** %s -> %s" % (to, reason.strip())
    if reason:
        raise Fail("status %r takes no reason" % to)
    return "- **Polish:** %s" % to


def validate_plan(plan):
    if plan.get("action") != "polish-records" or plan.get("caller") != "code2b-polish":
        raise Fail("not a polish-records request from code2b-polish")
    stage = plan.get("stage")
    if stage not in ("start", "stop", "finalize"):
        raise Fail("stage must be start, stop or finalize")
    for u in plan.get("status_updates", []):
        if u.get("file") not in STATUS_FILES:
            raise Fail("Polish status is not allowed in %s" % u.get("file"))
        if u.get("to") not in STATUSES[1:] or u.get("from") not in STATUSES:
            raise Fail("unknown Polish status", update=u)
        if stage == "start" and u["to"] != "unfinished":
            raise Fail("a start request only marks entries unfinished")
        if stage == "stop" and u["to"] == "finished":
            raise Fail("a stopped run never marks an entry finished")
        status_line(u["to"], u.get("reason"))
    for r in plan.get("removals", []):
        if r.get("file") not in RETRO:
            raise Fail("removal is allowed only in %s" % ", ".join(RETRO), removal=r)
    if plan.get("removals") and stage != "finalize":
        raise Fail("entries are removed only when a run is finalized")
    if stage == "finalize":
        rv = plan.get("review") or {}
        if rv.get("result") not in ("pass", "not-required"):
            raise Fail("finalize needs a passed polish review (or 'not-required' for housekeeping only)")


def trim(block):
    block = list(block)
    while block and not block[0].strip():
        block.pop(0)
    while block and not block[-1].strip():
        block.pop()
    return block


def rebuild(lines, segs, drop):
    """Keep the preamble and every segment not in `drop`; separators are rewritten as blank, ---, blank."""
    pre, blocks = [], []
    for k, seg in enumerate(segs):
        body = lines[seg["start"]:seg["end"]]
        if k == 0:
            s = seg["entry"][0] if seg["entry"] else seg["end"]
            pre, body = lines[seg["start"]:s], lines[s:seg["end"]]
        if k in drop:
            continue
        body = trim(body)
        if body:
            blocks.append(body)
    out = trim(pre)
    for i, b in enumerate(blocks):
        if i or out:
            out += [""] if i == 0 else ["", "---", ""]
        out += b
    return out


def apply_to_text(text, rel, updates, removals):
    """Apply the plan's operations for one file. Every named entry must match its hash."""
    text = text or ""
    lines, segs = parse(text)
    items = {it["id"]: it for it in entries(text, rel)}
    problems = []
    for op in updates + removals:
        it = items.get(op["entry"])
        if not it:
            problems.append("%s: entry %s not found" % (rel, op["entry"]))
        elif it["hash"] != op["hash"]:
            problems.append("%s: entry %s changed since it was captured" % (rel, op["entry"]))
    for u in updates:
        it = items.get(u["entry"])
        if it and it["polish"]["value"] != u["from"]:
            problems.append("%s: entry %s is %s, not %s" % (rel, u["entry"], it["polish"]["value"], u["from"]))
    if problems:
        raise Fail("plan does not match the current file; nothing written to it", problems=problems)
    edits = {}
    for u in updates:
        s, e = items[u["entry"]]["lines"]
        s -= 1
        new = status_line(u["to"], u.get("reason"))
        idx = next((i for i in range(s, e) if POLISH_RE.match(lines[i])), None)
        edits[u["entry"]] = ("set", idx, e, new)
    for i, (op, idx, e, new) in sorted(edits.items(), key=lambda kv: -kv[1][2]):
        if idx is not None:
            lines[idx] = new
        else:
            lines.insert(e, new)
    if removals:
        text2 = "\n".join(lines) + "\n"
        lines, segs = parse(text2)
        cur = {it["id"]: it for it in entries(text2, rel)}
        lines = rebuild(lines, segs, {cur[r["entry"]]["segment"] for r in removals})
    return ("\n".join(lines) + "\n") if lines else ""


def group(plan):
    files = {}
    for u in plan.get("status_updates", []):
        files.setdefault(u["file"], ([], []))[0].append(u)
    for r in plan.get("removals", []):
        files.setdefault(r["file"], ([], []))[1].append(r)
    return files


def apply_plan(root, plan, dry):
    validate_plan(plan)
    out = {}
    staged = {}
    for rel, (ups, rems) in group(plan).items():
        cur = read(root, rel)
        if cur is None:
            raise Fail("%s does not exist" % rel)
        staged[rel] = apply_to_text(cur, rel, ups, rems)  # raises before any file is written
    for rel, text in staged.items():
        if not dry:
            (Path(root) / rel).write_text(text, encoding="utf-8")
        out[rel] = {"status_updates": len(group(plan)[rel][0]), "removals": len(group(plan)[rel][1]),
                    "written": not dry}
    return {"stage": plan["stage"], "files": out}


def verify_plan(root, plan, rev):
    """The working file equals the file at `rev` with exactly this plan applied."""
    validate_plan(plan)
    res, ok = {}, True
    for rel, (ups, rems) in group(plan).items():
        before = git_show(root, rev, rel)
        try:
            expect = apply_to_text(before, rel, ups, rems)
        except Fail as exc:
            res[rel] = {"ok": False, "error": str(exc), **exc.extra}
            ok = False
            continue
        cur = read(root, rel) or ""
        good = cur == expect
        ok = ok and good
        res[rel] = {"ok": good}
        if not good:
            extra = [i["id"] for i in entries(cur, rel)
                     if i["id"] not in {x["id"] for x in entries(expect, rel)}]
            res[rel]["unexpected_entries"] = extra
            res[rel]["note"] = "the file differs from '%s + plan' (for example entries appended during the run)" % rev
    return {"ok": ok, "rev": rev, "files": res}


# ---------------------------------------------------------------- ticket change entry

CHANGES_PATH = "docs/history/code-changes.md"
ENTRY_FIELDS = ("who", "what", "ticket", "date", "problems", "code smells", "low-risk", "high-risk", "docs")


def git_ok(root, *args):
    proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    return proc.returncode == 0, proc.stdout.decode("utf-8", "replace").strip()


def resolve_default_branch(root, given):
    """Return (ref, source); ref is None when nothing resolves."""
    def usable(ref):
        return git_ok(root, "rev-parse", "--verify", "--quiet", ref + "^{commit}")[0]
    if given:
        return (given, "argument") if usable(given) else (None, "argument-unresolved")
    ok, ref = git_ok(root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if ok and ref and usable(ref):
        return ref, "origin-head"
    for ref in ("origin/main", "main"):
        if usable(ref):
            return ref, ref
    return None, "none"


def ticket_of(item_text_lines):
    return fields(item_text_lines).get("ticket", "").split(":")[0].strip().upper()


def ticket_state(root, ticket, default_branch=None):
    """Decide how a ticket's change entry is written. Reads the working copy, HEAD and the default branch."""
    ticket = ticket.strip().upper()
    text = read(root, CHANGES_PATH) or ""
    lines, _ = parse(text)
    ref, source = resolve_default_branch(root, default_branch)
    ok, _ = git_ok(root, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")
    head = entries(git_show(root, "HEAD", CHANGES_PATH) or "", CHANGES_PATH) if ok else []
    main = entries(git_show(root, ref, CHANGES_PATH) or "", CHANGES_PATH) if ref else []
    head_hashes = {i["hash"] for i in head}
    main_ids, main_hashes = {i["id"] for i in main}, {i["hash"] for i in main}
    found = []
    for it in entries(text, CHANGES_PATH):
        if it["kind"] != "change":
            continue
        own = lines[it["lines"][0] - 1:it["lines"][1]]
        if ticket_of(own) != ticket:
            continue
        found.append({"id": it["id"], "lines": it["lines"], "has_docs_field": "docs" in fields(own),
                      "committed": it["hash"] in head_hashes,
                      "on_default_branch": (it["id"] in main_ids or it["hash"] in main_hashes) if ref else None,
                      "hash": it["hash"]})
    if not found:
        decision, reason = "append", "the ticket has no change entry"
    elif ref is None:
        decision, reason = "ask", "no default branch resolves, so merged and unmerged entries cannot be told apart"
    elif any(e["on_default_branch"] for e in found):
        decision, reason = "refuse-merged", "the ticket's entry is on %s; the log is append-only there" % ref
    elif len(found) > 1:
        decision, reason = "ask", "the ticket has %d unmerged entries; the developer decides which one is meant" % len(found)
    else:
        e = found[0]
        if e["has_docs_field"]:
            decision, reason = "replace", "an earlier Approve entry that is not on %s" % ref
        elif not e["committed"]:
            decision, reason = "replace", "an uncommitted entry without Docs (old trigger, never committed)"
        else:
            decision, reason = "keep-legacy", "a committed entry without Docs (old trigger): write nothing new"
    return {"ticket": ticket, "file": CHANGES_PATH, "default_branch": ref, "default_branch_source": source,
            "on_default_branch": None if ref is None else any(e["on_default_branch"] for e in found),
            "entries": [{k: v for k, v in e.items() if k != "hash"} for e in found],
            "decision": decision, "reason": reason, "_found": found}


def public(state):
    return {k: v for k, v in state.items() if not k.startswith("_")}


def check_new_entry(text, ticket):
    lines, segs = parse(text.replace("\r\n", "\n"))
    items = [s["entry"] for s in segs if s["entry"]]
    if len(items) != 1 or len(segs) != 1:
        raise Fail("the entry file must hold exactly one entry and no '---' separator")
    s, e = items[0]
    own = lines[s:e]
    f = fields(own)
    missing = [k for k in ENTRY_FIELDS if k not in f]
    if missing:
        raise Fail("the entry lacks fields: %s" % ", ".join(missing))
    if "correction of" in f:
        raise Fail("correction entries are no longer written")
    if ticket_of(own) != ticket.strip().upper():
        raise Fail("the entry's Ticket field is not %s" % ticket)
    if lines[:s] and any(x.strip() for x in lines[:s]) or lines[e:] and any(x.strip() for x in lines[e:]):
        raise Fail("the entry file holds text outside the entry")
    return own


def write_entry(root, ticket, entry_file, default_branch=None):
    new = check_new_entry(Path(entry_file).read_text(encoding="utf-8"), ticket)
    new_hash = content_hash(new)
    state = ticket_state(root, ticket, default_branch)
    base = {"ticket": state["ticket"], "decision": state["decision"], "file": CHANGES_PATH}
    for e in state["_found"]:
        if e["hash"] == new_hash:
            return dict(base, status="present", id=e["id"], lines=e["lines"])
    decision = state["decision"]
    if decision not in ("append", "replace"):
        raise Fail("nothing written: %s" % state["reason"], decision=decision, default_branch=state["default_branch"])
    path = Path(root) / CHANGES_PATH
    text = read(root, CHANGES_PATH)
    if decision == "append":
        out = text or ""
        has_entries = bool(out.strip()) and any(s["entry"] for s in parse(out)[1])
        if out.strip():
            if not out.endswith("\n"):
                out += "\n"
            if not out.endswith("\n\n"):
                out += "\n"
        else:
            out = ""
        if has_entries:
            out += "---\n\n"
        out += "\n".join(new) + "\n"
        status = "appended"
    else:
        lines, _ = parse(text)
        s, e = state["_found"][0]["lines"]
        out = "\n".join(lines[:s - 1] + new + lines[e:]) + "\n"
        status = "replaced"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(out, encoding="utf-8")
    got = [i for i in entries(out, CHANGES_PATH) if i["hash"] == new_hash]
    if not got:
        raise Fail("written file does not contain the entry", file=CHANGES_PATH)
    return dict(base, status=status, id=got[0]["id"], lines=got[0]["lines"])


# ---------------------------------------------------------------- pending logs and log-only commits

LOG_FILES = tuple(LAYOUT)
NO_TICKET = ("NONE", "N/A")
MUTATION_HEAD_RE = re.compile(r"^##\s+(\S+)\s+[—–-]+\s+Run\b")
GIT_OPERATIONS = ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "REVERT_HEAD")


def entry_ticket(rel, own):
    """The ticket an entry names: the mutation record heading, else its Ticket field. None when it names none."""
    if kind_of(rel) == "mutations":
        m = MUTATION_HEAD_RE.match(own[0]) if own else None
        return m.group(1).upper() if m else None
    value = fields(own).get("ticket")
    return value.split(":")[0].strip().upper() if value else None


def has_head(root):
    return git_ok(root, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")[0]


def current_branch(root):
    """The checked-out branch, or None on a detached HEAD."""
    ok, name = git_ok(root, "symbolic-ref", "--short", "-q", "HEAD")
    return name if ok and name else None


def operation_in_progress(root):
    for marker in GIT_OPERATIONS:
        ok, path = git_ok(root, "rev-parse", "--git-path", marker)
        if ok and (Path(root) / path).exists():
            return marker
    return None


def is_ignored(root, rel):
    return subprocess.run(["git", "-C", str(root), "check-ignore", "-q", rel], capture_output=True).returncode == 0


def log_change(root, rel, ticket=None):
    """How the working copy of one log differs from HEAD, and the entries it appends.

    state: absent | unchanged | new | append | edited | deleted. Only `new` and `append`
    are pure appends: HEAD's text is a prefix of the working text and every HEAD entry is
    still there unchanged.
    """
    work = read(root, rel)
    head = git_show(root, "HEAD", rel) if has_head(root) else None
    out = {"path": rel, "ignored": is_ignored(root, rel), "entries": [], "foreign": []}
    if work is None:
        out["state"] = "absent" if head is None else "deleted"
        return out
    if head is not None and work == head:
        out["state"] = "unchanged"
        return out
    old = entries(head or "", rel)
    if head is not None:
        new_keys = {(i["id"], i["hash"]) for i in entries(work, rel)}
        if not work.startswith(head) or any((i["id"], i["hash"]) not in new_keys for i in old):
            out["state"] = "edited"
            return out
    out["state"] = "new" if head is None else "append"
    lines, _ = parse(work)
    old_keys = {(i["id"], i["hash"]) for i in old}
    want = ticket.strip().upper() if ticket else None
    for it in entries(work, rel):
        if (it["id"], it["hash"]) in old_keys:
            continue
        t = entry_ticket(rel, lines[it["lines"][0] - 1:it["lines"][1]])
        out["entries"].append({"id": it["id"], "ticket": t})
        if t not in NO_TICKET and (t is None or (want is not None and t != want)):
            out["foreign"].append(it["id"])
    return out


def pending(root, ticket=None):
    files = [log_change(root, rel, ticket) for rel in LOG_FILES]
    return {"branch": current_branch(root), "ticket": ticket.strip().upper() if ticket else None,
            "operation_in_progress": operation_in_progress(root),
            "pending": [f["path"] for f in files if f["state"] in ("new", "append")],
            "files": files}


def commit_logs(root, ticket, paths, message, branch):
    """One log-only commit of pending appends on the ticket's branch. Never pushes.

    Refuses (exit 2) paths outside the log layout, a git operation in progress, an ignored
    log, a change that is not a pure append, and entries that name another ticket. Skips
    (exit 0, `skipped`) when HEAD is detached, the branch is not the given one, or nothing
    is pending in the named paths: the change stays in the working tree.
    """
    ticket = ticket.strip().upper()
    bad = [p for p in paths if p not in LOG_FILES]
    if bad:
        raise Fail("only the project logs can be committed here: %s" % ", ".join(LOG_FILES), refused=bad)
    if not message.strip() or not message.strip().splitlines()[0].strip():
        raise Fail("a commit message with a subject line is required")
    if not has_head(root):
        raise Fail("the branch has no commit yet; a log-only commit needs a parent")
    paths = list(dict.fromkeys(paths))
    states = [log_change(root, p, None if ticket == "NONE" else ticket) for p in paths]
    found = current_branch(root)
    if found is None or found != branch:
        return {"skipped": True, "reason": "detached HEAD" if found is None else
                "the current branch %s is not %s" % (found, branch), "branch": found,
                "pending": [s["path"] for s in states if s["state"] in ("new", "append")]}
    op = operation_in_progress(root)
    if op:
        raise Fail("a git %s is in progress; resolve it first" % op)
    problems = []
    for s in states:
        if s["state"] in ("edited", "deleted"):
            problems.append("%s: %s, not a pure append; only code2b-polish rewrites log entries" % (s["path"], s["state"]))
        elif s["state"] in ("new", "append"):
            if s["ignored"]:
                problems.append("%s is git-ignored; it must be version-controlled" % s["path"])
            if ticket == "NONE":
                s["foreign"] = [e["id"] for e in s["entries"] if e["ticket"] not in NO_TICKET]
            if s["foreign"]:
                problems.append("%s: entries of another ticket: %s" % (s["path"], ", ".join(s["foreign"])))
    if problems:
        raise Fail("nothing committed", problems=problems)
    commit = [s["path"] for s in states if s["state"] in ("new", "append")]
    if not commit:
        return {"skipped": True, "reason": "nothing pending in %s" % ", ".join(paths), "branch": found,
                "pending": []}
    _, before = git_ok(root, "rev-parse", "HEAD")
    for args in (("add", "--", *commit), ("commit", "--only", "-m", message, "--", *commit)):
        proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        if proc.returncode != 0:
            raise Fail("git %s failed; the log changes stay in the working tree" % args[0],
                       git_output=(proc.stdout + proc.stderr).decode("utf-8", "replace").strip()[-1500:])
    _, sha = git_ok(root, "rev-parse", "HEAD")
    _, parent = git_ok(root, "rev-parse", "HEAD^")
    _, touched = git_ok(root, "diff-tree", "--no-commit-id", "--name-only", "-r", sha)
    if parent != before or sorted(touched.split()) != sorted(commit):
        raise Fail("the commit %s touched more than %s; report it to the developer (no history rewrite)"
                   % (sha[:12], ", ".join(commit)), touched=touched.split())
    return {"committed": sha, "branch": found, "paths": commit, "pushed": False,
            "entries": {s["path"]: [e["id"] for e in s["entries"]] for s in states if s["path"] in commit}}


# ---------------------------------------------------------------- CLI

def main(argv=None):
    ap = argparse.ArgumentParser(prog="logtool", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("entries", help="entries of one log file with identity, hash and Polish status")
    p.add_argument("--repo", default=".")
    p.add_argument("--file", required=True)
    p = sub.add_parser("layout", help="compare legacy log files with the current layout")
    p.add_argument("--repo", default=".")
    p = sub.add_parser("migrate", help="merge legacy log files into the current layout")
    p.add_argument("--repo", default=".")
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("apply-plan", help="apply a polish-records request")
    p.add_argument("--repo", default=".")
    p.add_argument("--plan", required=True)
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("verify-plan", help="check that the files equal <rev> plus the plan")
    p.add_argument("--repo", default=".")
    p.add_argument("--plan", required=True)
    p.add_argument("--rev", default="HEAD")
    p = sub.add_parser("ticket-entry", help="decide how a ticket's code-changes entry is written")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", required=True)
    p.add_argument("--default-branch")
    p = sub.add_parser("write-entry", help="append or replace a ticket's code-changes entry")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", required=True)
    p.add_argument("--file", required=True, help="the one entry, as Markdown")
    p.add_argument("--default-branch")
    p = sub.add_parser("pending", help="uncommitted changes of the project logs: append or edit, entries and tickets")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", help="the ticket whose entries are expected; others are listed as foreign")
    p = sub.add_parser("commit-logs", help="one log-only commit of pending appends on the ticket's branch; never pushes")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", required=True, help="the ticket ID, or 'none'; entries may name it, none or N/A")
    p.add_argument("--branch", required=True, help="the ticket's branch the caller verified")
    p.add_argument("--paths", nargs="+", required=True, help="the log files the run wrote")
    p.add_argument("--message", required=True)
    a = ap.parse_args(argv)
    root = Path(a.repo).resolve()
    try:
        if a.cmd == "entries":
            text = read(root, a.file)
            if text is None:
                raise Fail("%s does not exist" % a.file)
            emit({"file": a.file, "entries": entries(text, a.file)})
        elif a.cmd == "ticket-entry":
            emit(public(ticket_state(root, a.ticket, a.default_branch)))
        elif a.cmd == "write-entry":
            emit(write_entry(root, a.ticket, a.file, a.default_branch))
        elif a.cmd == "pending":
            emit(pending(root, a.ticket))
        elif a.cmd == "commit-logs":
            emit(commit_logs(root, a.ticket, a.paths, a.message, a.branch))
        elif a.cmd == "layout":
            emit(plan_layout(root))
        elif a.cmd == "migrate":
            emit(migrate(root, a.apply))
        else:
            plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
            emit(apply_plan(root, plan, a.dry_run) if a.cmd == "apply-plan" else verify_plan(root, plan, a.rev))
    except Fail as exc:
        emit({"error": str(exc), **exc.extra})
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
