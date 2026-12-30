#!/usr/bin/env python3
"""code2b-report log tool: entry files and their names, entry identities, log-layout migration,
Polish records, ticket entries, pending log changes and log-only commits.

The five project logs are folders. Every entry is its own file in its log folder, named
`<YYYYMMDD-HHMM>-<ticket>-<person>[-N].md`, holding exactly one entry. Entries are read in
file-name order. A missing folder means no entries.

Standard library only. Run with `python3 -I`. Prints JSON; exit code 2 is a refusal
whose "error" is reported as stated. Never deletes or rewrites an entry file that a plan
does not name, never touches files outside the project log layout, and never pushes.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Log folder -> legacy files whose entries belong in it, oldest layout first. The last one is the
# single-file log the folder replaced (one file per log, entries separated by `---`).
FOLDERS = {
    "docs/history/code-changes": ["docs/log/code-changes.md", "docs/logs/code-changes.md",
                                  "docs/history/code-changes.md"],
    "docs/history/diff_mutations": ["docs/log/diff_mutations.md", "docs/logs/diff_mutations.md",
                                    "docs/history/diff_mutations.md"],
    "docs/history/full_mutations": ["docs/log/full_mutations.md", "docs/logs/full_mutations.md",
                                    "docs/history/full_mutations.md"],
    "docs/retrospective/human-review-comments": ["docs/logs/comments.md", "docs/log/comments.md",
                                                 "docs/retrospective/human-review-comments.md"],
    "docs/retrospective/doc-issues": ["docs/retrospective/doc-issues.md"],
}
SINGLE_FILES = tuple(f + ".md" for f in FOLDERS)  # the single-file logs, removed by the split migration
LEGACY_DIRS = ["docs/log", "docs/logs"]
CHANGES = "docs/history/code-changes"
RETRO = ("docs/retrospective/doc-issues", "docs/retrospective/human-review-comments")
STATUS_FOLDERS = (CHANGES,) + RETRO
STATUSES = ("None", "unfinished", "finished", "declined", "blocked", "half-done")
WITH_REASON = ("declined", "blocked", "half-done")

SEP_RE = re.compile(r"^\s*---\s*$")
FIELD_RE = re.compile(r"^- \*\*([^*]+):\*\*\s*(.*)$")
PLAIN_FIELD_RE = re.compile(r"^- ([A-Za-z][A-Za-z ]*):\s*(.*)$")
POLISH_RE = re.compile(r"^- \*\*Polish:\*\*\s*(.*?)\s*$")
START_RE = re.compile(r"^(- \*\*[^*]+:\*\*|## )")
UNION_RE = re.compile(r"^\s*/?(?P<path>\S+)\s+merge=union\s*$")


class Fail(Exception):
    def __init__(self, message, **extra):
        super().__init__(message)
        self.extra = extra


def emit(data):
    json.dump(data, sys.stdout, indent=1, ensure_ascii=False)
    sys.stdout.write("\n")


# ---------------------------------------------------------------- parsing

def kind_of(path):
    """code-changes | mutations | id-entries, for a single-file log, a log folder or an entry file."""
    p = Path(path)
    names = (p.name, p.name + ".md", p.parent.name + ".md")
    for name in names:
        if name == "code-changes.md":
            return "code-changes"
        if name in ("diff_mutations.md", "full_mutations.md"):
            return "mutations"
    return "id-entries"  # human-review comments, doc issues


def folder_of(rel):
    """The log folder an entry file lives in, or None. Entry files sit directly in the folder."""
    p = Path(rel)
    parent = p.parent.as_posix()
    if parent in FOLDERS and p.suffix == ".md" and p.name != ".md":
        return parent
    return None


def parse(text):
    """Split a log text into preamble and entries, keeping exact line spans.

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


def content_key(kind, own, f):
    """The content identity of an entry, independent of where it is stored (used by the migration)."""
    if kind == "code-changes":
        if "correction of" in f:
            return "correction|%s|%s" % (f["correction of"], f.get("date", ""))
        return "%s|%s" % (f.get("ticket", "").split(":")[0].strip().upper(), f.get("date", ""))
    if kind == "mutations":
        return own[0].strip() if own[0].startswith("## ") else ""
    return f.get("id", "")


def entries(text, path):
    """Entries of a log text. In a single-file log the identity is the content key; in an entry file
    (a file inside a log folder) the identity is the file's path."""
    kind = kind_of(path)
    in_folder = folder_of(path) is not None
    lines, segs = parse(text)
    out, seen = [], {}
    for k, seg in enumerate(segs):
        if not seg["entry"]:
            continue
        s, e = seg["entry"]
        own = lines[s:e]
        f = fields(own)
        base = content_key(kind, own, f)
        if not base.strip("|"):
            base = "hash:" + content_hash(own)[:16]
        seen[base] = seen.get(base, 0) + 1
        key = base if seen[base] == 1 else "%s#%d" % (base, seen[base])
        item = {"id": path if in_folder else key, "key": key, "hash": content_hash(own), "segment": k,
                "lines": [s + 1, e], "first_line": own[0][:160]}
        if in_folder:
            item["path"] = path
        if kind == "code-changes":
            item["kind"] = "correction" if "correction of" in f else "change"
            item["problems"] = f.get("problems")
            item["code_smells"] = f.get("code smells")
            item["docs"] = f.get("docs")
        if kind != "mutations":
            item["polish"] = polish_of(own)
        out.append(item)
    if in_folder and len(out) != 1:
        for it in out:
            it["problem"] = "the entry file holds %d entries; it must hold exactly one" % len(out)
    return out


def own_lines(text):
    """The lines of the single entry in an entry file (or of the first entry), or []."""
    lines, segs = parse(text or "")
    seg = next((s for s in segs if s["entry"]), None)
    return lines[seg["entry"][0]:seg["entry"][1]] if seg else []


# ---------------------------------------------------------------- repository access

def read(root, rel):
    p = Path(root) / rel
    return p.read_text(encoding="utf-8") if p.is_file() else None


def git_ok(root, *args):
    proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    return proc.returncode == 0, proc.stdout.decode("utf-8", "replace").strip()


def git_show(root, rev, rel):
    proc = subprocess.run(["git", "-C", str(root), "show", "%s:%s" % (rev, rel)], capture_output=True)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace")
        if "does not exist" in err or "exists on disk, but not in" in err:
            return None
        raise Fail("git show %s:%s failed" % (rev, rel), git_output=err.strip())
    return proc.stdout.decode("utf-8")


def has_head(root):
    return git_ok(root, "rev-parse", "--verify", "--quiet", "HEAD^{commit}")[0]


def list_folder(root, folder):
    """Entry files of a log folder in the working tree, in file-name order."""
    p = Path(root) / folder
    if not p.is_dir():
        return []
    return ["%s/%s" % (folder, f.name) for f in sorted(p.iterdir(), key=lambda f: f.name)
            if f.is_file() and f.suffix == ".md"]


def list_folder_at(root, rev, folder):
    """Entry files of a log folder at a revision, in file-name order. [] when the rev or folder is missing."""
    ok, out = git_ok(root, "ls-tree", "--name-only", "%s:%s" % (rev, folder))
    if not ok or not out:
        return []
    return ["%s/%s" % (folder, n) for n in sorted(out.splitlines()) if n.endswith(".md")]


def folder_items(root, folder, rev=None):
    """One item per entry file: identity = the file's path."""
    out = []
    names = list_folder_at(root, rev, folder) if rev else list_folder(root, folder)
    for rel in names:
        text = git_show(root, rev, rel) if rev else read(root, rel)
        items = entries(text or "", rel)
        if items:
            it = dict(items[0])
            if len(items) != 1:
                it["problem"] = "the entry file holds %d entries; it must hold exactly one" % len(items)
            out.append(it)
        else:
            out.append({"id": rel, "path": rel, "key": None, "hash": None, "problem": "the entry file holds no entry"})
    return out


# ---------------------------------------------------------------- entry file names

DATE_PATTERNS = (
    (re.compile(r"^(\d{2})-(\d{2})-(\d{4})(?:[ T](\d{2}):(\d{2}))?"), ("m", "d", "y", "H", "M")),
    (re.compile(r"^(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{2}):(\d{2}))?"), ("y", "m", "d", "H", "M")),
    (re.compile(r"^(\d{4})(\d{2})(\d{2})[T-](\d{2})(\d{2})"), ("y", "m", "d", "H", "M")),
)
RUN_STAMP_RE = re.compile(r"\b(?:diff|full|polish)-(\d{8})T(\d{4})\d{2}Z\b")


def stamp(value):
    """`YYYYMMDD-HHMM` from an entry date (MM-DD-YYYY HH:MM, ISO 8601 or YYYYMMDD-HHMM), or None."""
    value = (value or "").strip()
    for rx, order in DATE_PATTERNS:
        m = rx.match(value)
        if m:
            v = dict(zip(order, m.groups()))
            try:
                dt = datetime(int(v["y"]), int(v["m"]), int(v["d"]), int(v["H"] or 0), int(v["M"] or 0))
            except ValueError:
                return None
            return dt.strftime("%Y%m%d-%H%M")
    return None


def entry_stamp(rel, own):
    """The entry's own date and time: its Date field; a mutation record: its Timestamp, else its run time."""
    if kind_of(rel) == "mutations":
        for ln in own:
            m = PLAIN_FIELD_RE.match(ln) or FIELD_RE.match(ln)
            if m and m.group(1).strip().lower() == "timestamp":
                got = stamp(m.group(2))
                if got:
                    return got
        m = RUN_STAMP_RE.search(own[0]) if own else None
        return "%s-%s" % (m.group(1), m.group(2)) if m else None
    return stamp(fields(own).get("date"))


def ticket_token(ticket):
    """The ticket as written in the file name: its ID, or `none` for none, N/A or no ticket."""
    t = (ticket or "").split(":")[0].strip()
    if not t or t.upper() in NO_TICKET:
        return "none"
    t = re.sub(r"[^A-Za-z0-9-]+", "-", t).strip("-")
    return t or "none"


def person_slug(name):
    """The Linear display name in lower case; every character outside a-z and 0-9 becomes `-`."""
    s = re.sub(r"[^a-z0-9]+", "-", (name or "").lower()).strip("-")
    return s or "unassigned"


def entry_name(date, ticket, person, taken):
    """`<YYYYMMDD-HHMM>-<ticket>-<person>.md`, with `-2`, `-3`, … before `.md` when the name is taken."""
    st = stamp(date)
    if not st:
        raise Fail("not a date: %r (expected MM-DD-YYYY HH:MM, ISO 8601 or YYYYMMDD-HHMM)" % date)
    base = "%s-%s-%s" % (st, ticket_token(ticket), person_slug(person))
    name, n = base + ".md", 2
    while name in taken:
        name, n = "%s-%d.md" % (base, n), n + 1
    return name


def next_entry_path(root, folder, date, ticket, person):
    if folder not in FOLDERS:
        raise Fail("not a log folder: %s" % folder, folders=list(FOLDERS))
    taken = {Path(p).name for p in list_folder(root, folder)}
    if has_head(root):
        taken |= {Path(p).name for p in list_folder_at(root, "HEAD", folder)}
    name = entry_name(date, ticket, person, taken)
    return {"folder": folder, "name": name, "path": "%s/%s" % (folder, name)}


# ---------------------------------------------------------------- layout and migration

def blame_stamp(root, rel, line_no):
    """Author date (in the author's time zone) of the commit that added a line, as YYYYMMDD-HHMM."""
    ok, out = git_ok(root, "blame", "--porcelain", "-L", "%d,%d" % (line_no, line_no), "--", rel)
    if not ok or not out:
        return None
    sha = out.split()[0]
    if set(sha) == {"0"}:
        return None  # not committed yet
    t = re.search(r"^author-time (\d+)$", out, re.M)
    tz = re.search(r"^author-tz ([+-])(\d{2})(\d{2})$", out, re.M)
    if not t:
        return None
    offset = timedelta(0)
    if tz:
        offset = timedelta(hours=int(tz.group(2)), minutes=int(tz.group(3))) * (1 if tz.group(1) == "+" else -1)
    return datetime.fromtimestamp(int(t.group(1)), timezone(offset)).strftime("%Y%m%d-%H%M")


def entry_ticket(rel, own):
    """The ticket an entry names: the mutation record heading, else its Ticket field. None when it names none."""
    if kind_of(rel) == "mutations":
        m = MUTATION_HEAD_RE.match(own[0]) if own else None
        return m.group(1).upper() if m else None
    f = fields(own)
    value = f.get("ticket") or (f.get("correction of") or "").split(" ")[0]  # an old correction names its ticket first
    return value.split(":")[0].strip().upper() if value else None


def union_lines(root):
    """The `<single-file log> merge=union` lines of the root .gitattributes (removed by the migration)."""
    text = read(root, ".gitattributes")
    if text is None:
        return []
    out = []
    for ln in text.splitlines():
        m = UNION_RE.match(ln)
        if m and m.group("path") in SINGLE_FILES:
            out.append(ln)
    return out


def source_items(root, src):
    text = read(root, src)
    lines, _ = parse(text)
    items = entries(text, src)
    for it in items:
        it["source"] = src
        it["own"] = lines[it["lines"][0] - 1:it["lines"][1]]
        it["polished"] = bool(it.get("polish", {}).get("raw"))
    return items


def plan_layout(root, people=None):
    """What the migration does for each log folder: legacy and single-file logs to split into entry files."""
    people = {k.strip().upper(): v for k, v in (people or {}).items()}
    report, lookups = [], set()
    for folder, legacy in FOLDERS.items():
        existing = folder_items(root, folder)
        have = {}
        for it in existing:
            if it.get("key"):
                have.setdefault(it["key"], it["hash"])
        row = {"target": folder, "existing_entries": len(existing), "legacy": [], "planned": []}
        chosen, conflicts = {}, set()
        for src in legacy:
            if read(root, src) is None:
                continue
            items = source_items(root, src)
            only = [i["key"] for i in items if i["key"] not in have]
            clash = [i["key"] for i in items if i["key"] in have and have[i["key"]] != i["hash"]]
            for it in items:
                prev = chosen.get(it["key"])
                if it["key"] in have:
                    continue
                if prev and prev["hash"] != it["hash"]:
                    clash.append(it["key"])
                elif not prev or (it["polished"] and not prev["polished"]):
                    chosen[it["key"]] = it
            conflicts.update(clash)
            state = "conflict" if clash else ("contained" if not only else
                                              ("legacy-only" if not existing else "diverged"))
            row["legacy"].append({"path": src, "entries": len(items), "state": state,
                                  "conflicts": sorted(set(clash)), "legacy_only": only})
        if not row["legacy"]:
            row["action"] = "none"
            report.append(row)
            continue
        if conflicts:
            row["action"] = "blocked-conflict"
            report.append(row)
            continue
        taken = {Path(p).name for p in list_folder(root, folder)}
        for it in sorted(chosen.values(), key=lambda x: (legacy.index(x["source"]), x["lines"][0])):
            when, source = entry_stamp(it["source"], it["own"]), "entry"
            if not when:
                when, source = blame_stamp(root, it["source"], it["lines"][0]), "git blame"
            if not when:
                when = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M")
                source = "now (no date in the entry and its line is not committed)"
            ticket = ticket_token(entry_ticket(it["source"], it["own"]))
            person = "unassigned"
            if ticket != "none":
                lookups.add(ticket.upper())
                person = people.get(ticket.upper()) or "unassigned"
            name = entry_name(when, ticket, person, taken)
            taken.add(name)
            row["planned"].append({"path": "%s/%s" % (folder, name), "source": it["source"],
                                   "lines": it["lines"], "entry": it["key"], "hash": it["hash"],
                                   "date_source": source, "person": person_slug(person)})
        row["action"] = "migrate"
        report.append(row)
    known = {p for v in FOLDERS.values() for p in v}
    unknown = []
    for d in LEGACY_DIRS:
        p = Path(root) / d
        if p.is_dir():
            unknown += [f.relative_to(root).as_posix() for f in sorted(p.rglob("*")) if f.is_file()
                        and f.relative_to(root).as_posix() not in known]
    union = union_lines(root)
    return {"targets": report, "unknown_legacy_files": unknown, "gitattributes_union_lines": union,
            "person_lookups": sorted(lookups),
            "migration_needed": bool(union) or any(r["action"] != "none" for r in report),
            "blocked": [r["target"] for r in report if r["action"] == "blocked-conflict"]}


def remove_union_lines(root):
    """Drop the `<single-file log> merge=union` lines whose log no longer exists; keep every other line.
    Delete .gitattributes when nothing else remains."""
    path = Path(root) / ".gitattributes"
    text = read(root, ".gitattributes")
    if text is None:
        return []
    kept, removed = [], []
    for ln in text.splitlines():
        m = UNION_RE.match(ln)
        if m and m.group("path") in SINGLE_FILES and not (Path(root) / m.group("path")).exists():
            removed.append(ln)
        else:
            kept.append(ln)
    if not removed:
        return []
    if any(ln.strip() for ln in kept):
        path.write_text("\n".join(kept) + "\n", encoding="utf-8")
    else:
        path.unlink()
    return removed


def migrate(root, apply, people=None):
    plan = plan_layout(root, people)
    results = []
    for row in plan["targets"]:
        if row["action"] != "migrate":
            results.append({"target": row["target"], "result": "skipped" if row["action"] == "none" else
                            "refused: same entry with different content in two files", "detail": row["legacy"]})
            continue
        sources = [l["path"] for l in row["legacy"]]
        res = {"target": row["target"], "sources": sources, "entries": len(row["planned"]),
               "files": [p["path"] for p in row["planned"]]}
        if not apply:
            res["result"] = "planned"
            res["planned"] = row["planned"]
            results.append(res)
            continue
        texts = {}
        for p in row["planned"]:
            lines = (read(root, p["source"]) or "").split("\n")
            s, e = p["lines"]
            texts[p["path"]] = "\n".join(lines[s - 1:e]) + "\n"  # the entry's own text, byte for byte
        for rel, text in texts.items():
            target = Path(root) / rel
            if target.exists():
                raise Fail("%s already exists; nothing deleted" % rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        # Every legacy entry is in the folder exactly once (written now or already there).
        now = {}
        for it in folder_items(root, row["target"]):
            now.setdefault((it["key"], it["hash"]), []).append(it["path"])
        missing, doubled = [], []
        for src in sources:
            for it in source_items(root, src):
                got = now.get((it["key"], it["hash"]), [])
                if not got:
                    missing.append(it["key"])
                elif len(got) > 1:
                    doubled.append(it["key"])
        if missing or doubled:
            raise Fail("the entry files do not hold every legacy entry exactly once; legacy files kept",
                       target=row["target"], missing=missing, duplicated=sorted(set(doubled)))
        for src in sources:
            (Path(root) / src).unlink()
        res["result"] = "migrated"
        results.append(res)
    removed = []
    if apply:
        for d in LEGACY_DIRS:
            p = Path(root) / d
            if p.is_dir() and not any(p.iterdir()):
                p.rmdir()
        removed = remove_union_lines(root)
    return {"applied": apply, "results": results, "unknown_legacy_files": plan["unknown_legacy_files"],
            "gitattributes_union_lines": plan["gitattributes_union_lines"],
            "gitattributes_removed": removed, "person_lookups": plan["person_lookups"],
            "note": "the result is a working-tree change for the developer to commit" if apply else None}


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
    seen = set()
    for u in plan.get("status_updates", []):
        if folder_of(u.get("file") or "") not in STATUS_FOLDERS:
            raise Fail("Polish status is not allowed in %s" % u.get("file"))
        if u.get("entry") != u.get("file"):
            raise Fail("an entry's identity is its path: entry must equal file", update=u)
        if u.get("to") not in STATUSES[1:] or u.get("from") not in STATUSES:
            raise Fail("unknown Polish status", update=u)
        if stage == "start" and u["to"] != "unfinished":
            raise Fail("a start request only marks entries unfinished")
        if stage == "stop" and u["to"] == "finished":
            raise Fail("a stopped run never marks an entry finished")
        status_line(u["to"], u.get("reason"))
        seen.add(u["file"])
    for r in plan.get("removals", []):
        if folder_of(r.get("file") or "") not in RETRO:
            raise Fail("removal is allowed only in %s" % ", ".join(f + "/" for f in RETRO), removal=r)
        if r.get("entry") != r.get("file"):
            raise Fail("an entry's identity is its path: entry must equal file", removal=r)
        if r["file"] in seen:
            raise Fail("an entry file is either updated or removed, not both", removal=r)
    if plan.get("removals") and stage != "finalize":
        raise Fail("entries are removed only when a run is finalized")
    if stage == "finalize":
        rv = plan.get("review") or {}
        if rv.get("result") not in ("pass", "not-required"):
            raise Fail("finalize needs a passed polish review (or 'not-required' for housekeeping only)")


def apply_to_entry(text, rel, updates, removals):
    """The entry file's new text after the plan (None: the file is deleted). Every named entry must match."""
    if text is None:
        raise Fail("plan does not match the current files; nothing written",
                   problems=["%s: entry file not found" % rel])
    items = entries(text, rel)
    problems = []
    if len(items) != 1:
        problems.append("%s: the entry file holds %d entries" % (rel, len(items)))
    else:
        it = items[0]
        for op in updates + removals:
            if it["hash"] != op["hash"]:
                problems.append("%s: entry %s changed since it was captured" % (rel, op["entry"]))
        for u in updates:
            if it["polish"]["value"] != u["from"]:
                problems.append("%s: entry %s is %s, not %s" % (rel, u["entry"], it["polish"]["value"], u["from"]))
    if problems:
        raise Fail("plan does not match the current files; nothing written", problems=problems)
    if removals:
        return None
    lines, _ = parse(text)
    s, e = items[0]["lines"]
    s -= 1
    for u in updates:
        new = status_line(u["to"], u.get("reason"))
        idx = next((i for i in range(s, e) if POLISH_RE.match(lines[i])), None)
        if idx is not None:
            lines[idx] = new
        else:
            lines.insert(e, new)
            e += 1
    return "\n".join(lines) + "\n"


def group(plan):
    files = {}
    for u in plan.get("status_updates", []):
        files.setdefault(u["file"], ([], []))[0].append(u)
    for r in plan.get("removals", []):
        files.setdefault(r["file"], ([], []))[1].append(r)
    return files


def apply_plan(root, plan, dry):
    validate_plan(plan)
    out, staged, problems = {}, {}, []
    groups = group(plan)
    for rel, (ups, rems) in groups.items():
        try:
            staged[rel] = apply_to_entry(read(root, rel), rel, ups, rems)
        except Fail as exc:
            problems += exc.extra.get("problems", [str(exc)])
    if problems:
        raise Fail("plan does not match the current files; nothing written", problems=problems)
    for rel, text in staged.items():
        if not dry:
            if text is None:
                (Path(root) / rel).unlink()
            else:
                (Path(root) / rel).write_text(text, encoding="utf-8")
        out[rel] = {"status_updates": len(groups[rel][0]), "removed": text is None, "written": not dry}
    return {"stage": plan["stage"], "files": out}


def verify_plan(root, plan, rev):
    """Each entry file the plan names equals its version at `rev` with exactly the plan applied.
    New entry files in the same folders (written during the run) are listed, never part of the plan."""
    validate_plan(plan)
    res, ok = {}, True
    for rel, (ups, rems) in group(plan).items():
        try:
            expect = apply_to_entry(git_show(root, rev, rel), rel, ups, rems)
        except Fail as exc:
            res[rel] = {"ok": False, "error": str(exc), **exc.extra}
            ok = False
            continue
        good = read(root, rel) == expect
        ok = ok and good
        res[rel] = {"ok": good}
        if not good:
            res[rel]["note"] = "the entry file differs from '%s + plan'" % rev
    folders = sorted({folder_of(rel) for rel in group(plan)})
    at_rev = {p for f in folders for p in list_folder_at(root, rev, f)}
    others = [p for f in folders for p in list_folder(root, f) if p not in at_rev]
    return {"ok": ok, "rev": rev, "files": res, "other_new_entries": others}


# ---------------------------------------------------------------- ticket change entry

ENTRY_FIELDS = ("who", "what", "ticket", "date", "problems", "code smells", "low-risk", "high-risk", "docs")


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
    ref, source = resolve_default_branch(root, default_branch)
    head = {i["path"]: i["hash"] for i in folder_items(root, CHANGES, "HEAD")} if has_head(root) else {}
    main = folder_items(root, CHANGES, ref) if ref else []
    main_paths, main_hashes = {i["path"] for i in main}, {i["hash"] for i in main}
    found = []
    for it in folder_items(root, CHANGES):
        if it.get("kind") != "change":
            continue
        own = own_lines(read(root, it["path"]))
        if ticket_of(own) != ticket:
            continue
        found.append({"id": it["path"], "path": it["path"], "has_docs_field": "docs" in fields(own),
                      "committed": head.get(it["path"]) == it["hash"],
                      "on_default_branch": (it["path"] in main_paths or it["hash"] in main_hashes) if ref else None,
                      "hash": it["hash"]})
    if not found:
        decision, reason = "append", "the ticket has no change entry"
    elif ref is None:
        decision, reason = "ask", "no default branch resolves, so merged and unmerged entries cannot be told apart"
    elif any(e["on_default_branch"] for e in found):
        decision, reason = "refuse-merged", "the ticket's entry file is on %s; the log is append-only there" % ref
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
    return {"ticket": ticket, "folder": CHANGES, "default_branch": ref, "default_branch_source": source,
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


def write_entry(root, ticket, entry_file, person=None, default_branch=None):
    new = check_new_entry(Path(entry_file).read_text(encoding="utf-8"), ticket)
    new_hash = content_hash(new)
    state = ticket_state(root, ticket, default_branch)
    base = {"ticket": state["ticket"], "decision": state["decision"], "folder": CHANGES}
    for e in state["_found"]:
        if e["hash"] == new_hash:
            return dict(base, status="present", path=e["path"])
    decision = state["decision"]
    if decision not in ("append", "replace"):
        raise Fail("nothing written: %s" % state["reason"], decision=decision, default_branch=state["default_branch"])
    if decision == "append":
        rel = next_entry_path(root, CHANGES, fields(new).get("date"), ticket, person or "unassigned")["path"]
        status = "created"
    else:
        rel = state["_found"][0]["path"]  # replace in place, keeping the file name
        status = "replaced"
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(new) + "\n", encoding="utf-8")
    got = entries(path.read_text(encoding="utf-8"), rel)
    if len(got) != 1 or got[0]["hash"] != new_hash:
        raise Fail("written entry file does not hold the entry", path=rel)
    return dict(base, status=status, path=rel)


# ---------------------------------------------------------------- pending logs and log-only commits

NO_TICKET = ("NONE", "N/A")
MUTATION_HEAD_RE = re.compile(r"^##\s+(\S+)\s+[—–-]+\s+Run\b")
GIT_OPERATIONS = ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "REVERT_HEAD")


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


def file_state(root, rel, head_ok):
    work = read(root, rel)
    head = git_show(root, "HEAD", rel) if head_ok else None
    if work is None:
        return "absent" if head is None else "deleted"
    if head is None:
        return "new"
    return "unchanged" if work == head else "edited"


def log_change(root, folder, ticket=None):
    """How one log folder differs from HEAD: new entry files (with the ticket each names), and entry files
    that were edited or deleted. Only new entry files are appends.

    state: absent | unchanged | new | edited | deleted (edited wins over deleted, both over new).
    """
    head_ok = has_head(root)
    work = list_folder(root, folder)
    head = list_folder_at(root, "HEAD", folder) if head_ok else []
    out = {"path": folder, "new": [], "edited": [], "deleted": [], "ignored": [], "entries": [], "foreign": []}
    want = ticket.strip().upper() if ticket else None
    for rel in sorted(set(work) | set(head)):
        st = file_state(root, rel, head_ok)
        if st == "new":
            out["new"].append(rel)
            if is_ignored(root, rel):
                out["ignored"].append(rel)
            t = entry_ticket(rel, own_lines(read(root, rel)))
            out["entries"].append({"id": rel, "ticket": t})
            if t not in NO_TICKET and (t is None or (want is not None and t != want)):
                out["foreign"].append(rel)
        elif st in ("edited", "deleted"):
            out[st].append(rel)
    if not work and not head:
        out["state"] = "absent"
    elif out["edited"]:
        out["state"] = "edited"
    elif out["deleted"]:
        out["state"] = "deleted"
    elif out["new"]:
        out["state"] = "new"
    else:
        out["state"] = "unchanged"
    return out


def pending(root, ticket=None):
    logs = [log_change(root, folder, ticket) for folder in FOLDERS]
    return {"branch": current_branch(root), "ticket": ticket.strip().upper() if ticket else None,
            "operation_in_progress": operation_in_progress(root),
            "pending": [p for f in logs for p in f["new"]],
            "logs": logs}


def commit_logs(root, ticket, paths, message, branch):
    """One log-only commit of new entry files on the ticket's branch. Never pushes.

    `paths` are entry files, or log folders (their new entry files). Refuses (exit 2) paths outside the
    log layout, a git operation in progress, an ignored entry file, an edited or deleted entry file, and
    entries that name another ticket. Skips (exit 0, `skipped`) when HEAD is detached, the branch is not
    the given one, or nothing is new in the named paths: the change stays in the working tree.
    """
    ticket = ticket.strip().upper()
    bad = [p for p in paths if p.rstrip("/") not in FOLDERS and folder_of(p) is None]
    if bad:
        raise Fail("only entry files of the project logs can be committed here: %s"
                   % ", ".join(f + "/" for f in FOLDERS), refused=bad)
    if not message.strip() or not message.strip().splitlines()[0].strip():
        raise Fail("a commit message with a subject line is required")
    if not has_head(root):
        raise Fail("the branch has no commit yet; a log-only commit needs a parent")
    want = None if ticket == "NONE" else ticket
    files, problems = [], []
    for p in dict.fromkeys(paths):
        folder = p.rstrip("/")
        if folder in FOLDERS:
            ch = log_change(root, folder, want)
            files += ch["new"]
            problems += ["%s: %s, not a new entry file; only code2b-polish changes log entries" % (r, st)
                         for st in ("edited", "deleted") for r in ch[st]]
        else:
            st = file_state(root, p, True)
            if st in ("edited", "deleted"):
                problems.append("%s: %s, not a new entry file; only code2b-polish changes log entries" % (p, st))
            elif st == "new":
                files.append(p)
    files = list(dict.fromkeys(files))
    found = current_branch(root)
    if found is None or found != branch:
        return {"skipped": True, "reason": "detached HEAD" if found is None else
                "the current branch %s is not %s" % (found, branch), "branch": found, "pending": files}
    op = operation_in_progress(root)
    if op:
        raise Fail("a git %s is in progress; resolve it first" % op)
    tickets = {}
    for rel in files:
        if is_ignored(root, rel):
            problems.append("%s is git-ignored; it must be version-controlled" % rel)
        t = entry_ticket(rel, own_lines(read(root, rel)))
        tickets[rel] = t
        if ticket == "NONE":
            if t not in NO_TICKET:
                problems.append("%s: entry of another ticket (%s)" % (rel, t or "no ticket field"))
        elif t not in NO_TICKET and t != ticket:
            problems.append("%s: entry of another ticket (%s)" % (rel, t or "no ticket field"))
    if problems:
        raise Fail("nothing committed", problems=problems)
    if not files:
        return {"skipped": True, "reason": "nothing new in %s" % ", ".join(paths), "branch": found,
                "pending": []}
    _, before = git_ok(root, "rev-parse", "HEAD")
    for args in (("add", "--", *files), ("commit", "--only", "-m", message, "--", *files)):
        proc = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        if proc.returncode != 0:
            raise Fail("git %s failed; the log changes stay in the working tree" % args[0],
                       git_output=(proc.stdout + proc.stderr).decode("utf-8", "replace").strip()[-1500:])
    _, sha = git_ok(root, "rev-parse", "HEAD")
    _, parent = git_ok(root, "rev-parse", "HEAD^")
    _, touched = git_ok(root, "diff-tree", "--no-commit-id", "--name-only", "-r", sha)
    if parent != before or sorted(touched.split()) != sorted(files):
        raise Fail("the commit %s touched more than %s; report it to the developer (no history rewrite)"
                   % (sha[:12], ", ".join(files)), touched=touched.split())
    return {"committed": sha, "branch": found, "paths": files, "pushed": False, "tickets": tickets}


# ---------------------------------------------------------------- CLI

def read_people(path):
    if not path:
        return {}
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise Fail("--people must be a JSON object: ticket ID -> Linear display name of its assignee (or null)")
    return {k: v for k, v in data.items() if isinstance(v, str) and v.strip()}


def main(argv=None):
    ap = argparse.ArgumentParser(prog="logtool", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("entries", help="entries of a log folder (one per entry file) or of one entry file, "
                                       "with identity (the path), hash and Polish status")
    p.add_argument("--repo", default=".")
    p.add_argument("--file", required=True, help="a log folder, an entry file, or a legacy single-file log")
    p = sub.add_parser("entry-name", help="the next free entry file name in a log folder")
    p.add_argument("--repo", default=".")
    p.add_argument("--folder", required=True)
    p.add_argument("--date", required=True, help="the entry's date and time (its Date field, or a record's run time)")
    p.add_argument("--ticket", required=True, help="the ticket ID, or none / N/A")
    p.add_argument("--person", default="unassigned",
                   help="the ticket's Linear assignee, else the authenticated Linear user, else unassigned")
    for name, helptext in (("layout", "compare legacy and single-file logs with the log folders"),
                           ("migrate", "split legacy and single-file logs into entry files")):
        p = sub.add_parser(name, help=helptext)
        p.add_argument("--repo", default=".")
        p.add_argument("--people", help="JSON file: ticket ID -> Linear display name of its assignee")
        if name == "migrate":
            p.add_argument("--apply", action="store_true")
    p = sub.add_parser("apply-plan", help="apply a polish-records request")
    p.add_argument("--repo", default=".")
    p.add_argument("--plan", required=True)
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("verify-plan", help="check that the entry files equal <rev> plus the plan")
    p.add_argument("--repo", default=".")
    p.add_argument("--plan", required=True)
    p.add_argument("--rev", default="HEAD")
    p = sub.add_parser("ticket-entry", help="decide how a ticket's code-changes entry is written")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", required=True)
    p.add_argument("--default-branch")
    p = sub.add_parser("write-entry", help="create or replace a ticket's code-changes entry file")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", required=True)
    p.add_argument("--file", required=True, help="the one entry, as Markdown")
    p.add_argument("--person", default="unassigned", help="for a new file name: see entry-name")
    p.add_argument("--default-branch")
    p = sub.add_parser("pending", help="uncommitted changes of the log folders: new, edited or deleted entry files")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", help="the ticket whose entries are expected; others are listed as foreign")
    p = sub.add_parser("commit-logs", help="one log-only commit of new entry files on the ticket's branch; never pushes")
    p.add_argument("--repo", default=".")
    p.add_argument("--ticket", required=True, help="the ticket ID, or 'none'; entries may name it, none or N/A")
    p.add_argument("--branch", required=True, help="the ticket's branch the caller verified")
    p.add_argument("--paths", nargs="+", required=True, help="the entry files the run wrote (or their log folders)")
    p.add_argument("--message", required=True)
    a = ap.parse_args(argv)
    if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")  # piped output is cp1252 there
    root = Path(a.repo).resolve()
    try:
        if a.cmd == "entries":
            rel = a.file.rstrip("/")
            if rel in FOLDERS:
                emit({"folder": rel, "entries": folder_items(root, rel)})
            else:
                text = read(root, rel)
                if text is None:
                    raise Fail("%s does not exist" % rel)
                emit({"file": rel, "entries": entries(text, rel)})
        elif a.cmd == "entry-name":
            emit(next_entry_path(root, a.folder.rstrip("/"), a.date, a.ticket, a.person))
        elif a.cmd == "ticket-entry":
            emit(public(ticket_state(root, a.ticket, a.default_branch)))
        elif a.cmd == "write-entry":
            emit(write_entry(root, a.ticket, a.file, a.person, a.default_branch))
        elif a.cmd == "pending":
            emit(pending(root, a.ticket))
        elif a.cmd == "commit-logs":
            emit(commit_logs(root, a.ticket, a.paths, a.message, a.branch))
        elif a.cmd == "layout":
            emit(plan_layout(root, read_people(a.people)))
        elif a.cmd == "migrate":
            emit(migrate(root, a.apply, read_people(a.people)))
        else:
            plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
            emit(apply_plan(root, plan, a.dry_run) if a.cmd == "apply-plan" else verify_plan(root, plan, a.rev))
    except Fail as exc:
        emit({"error": str(exc), **exc.extra})
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
