#!/usr/bin/env python3
"""prwatch - wait for the developer's push, the open PR and the end of CodeRabbit's review.

Usage (from the repository root):
  prwatch.py push --ticket T --branch B --head H [--timeout 1800]
  prwatch.py pr --ticket T --branch B [--timeout 120]
  prwatch.py coderabbit --ticket T --pr N --head H [--timeout 1800] [--after CHECK_ID]
  prwatch.py prbot --ticket T --result sent|unconfirmed [--message URL]
  prwatch.py status --ticket T

Read-only on Git history and GitHub; `git fetch origin <branch>` updates only the
remote-tracking branch. Prints one JSON object. Exit code 0 for every outcome,
2 for an error, with the reason. State: git-ignored `.code2b/review/`.
"""

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt

STATE_DIR = ".code2b/review"
CHECK_NAME = "CodeRabbit"
LOG_FOLDERS = ("docs/history/", "docs/retrospective/")
CALL_TIMEOUT = 60
SIGNED_OUT = re.compile(r"HTTP 401|gh auth login", re.I)


class Fatal(Exception):
    """An error that waiting cannot fix."""


class Temporary(Exception):
    """A failed call that is repeated until the timeout."""


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run(*args):
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GH_PROMPT_DISABLED": "1"}
    try:
        p = subprocess.run(args, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=CALL_TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        return 124, "", f"{args[0]} did not answer within {CALL_TIMEOUT} seconds"
    except OSError as e:
        raise Fatal(f"{args[0]} cannot be started: {e}")
    return p.returncode, p.stdout, p.stderr.strip()


def git(*args):
    code, out, err = run("git", *args)
    if code:
        raise Temporary(f"git {args[0]}: {err or f'exit code {code}'}")
    return out


def gh_json(*args):
    code, out, err = run("gh", *args)
    if code:
        if SIGNED_OUT.search(err):
            raise Fatal(f"gh is not signed in: {err}")
        raise Temporary(f"gh {args[0]}: {err or f'exit code {code}'}")
    try:
        return json.loads(out)
    except ValueError:
        raise Temporary(f"gh {args[0]} returned no valid JSON")


def preflight():
    if not shutil.which("git"):
        raise Fatal("git is not installed")
    if run("git", "remote", "get-url", "origin")[0]:
        raise Fatal("the repository has no remote named origin")
    if not shutil.which("gh"):
        raise Fatal("gh is not installed")
    if run("gh", "auth", "token")[0]:
        raise Fatal("gh is not signed in; run gh auth login")


# ---------------------------------------------------------------- state and lock

def try_lock(fh, shared=False):
    """Lock the open file without waiting; False when another process holds the lock."""
    try:
        if fcntl:
            fcntl.flock(fh, (fcntl.LOCK_SH if shared else fcntl.LOCK_EX) | fcntl.LOCK_NB)
        else:  # Windows has only exclusive locks here, on the byte at the file position
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
    except (BlockingIOError, PermissionError):
        return False
    return True


class State:
    def __init__(self, root, ticket):
        self.folder = root / STATE_DIR
        self.path = self.folder / f"{ticket}-pr.json"
        self.lock_path = self.folder / f"{ticket}-watch.lock"
        self.lock_file = None

    def read(self):
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return None
        except (OSError, ValueError) as e:
            raise Fatal(f"{self.path} cannot be read: {e}")

    def update(self, **values):
        """Set the given fields; a value of None removes the field."""
        data = {**(self.read() or {}), **values, "updated_at": now()}
        data = {k: v for k, v in data.items() if v is not None}
        self.folder.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_name(f"{self.path.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        for attempt in range(50):
            try:
                return os.replace(tmp, self.path)
            except PermissionError as e:  # Windows, while another process reads the state
                if fcntl or attempt == 49:
                    raise Fatal(f"{self.path} cannot be written: {e}")
                time.sleep(0.02)

    def lock(self):
        """Take the watcher lock. The system releases it when the process ends."""
        self.folder.mkdir(parents=True, exist_ok=True)
        self.lock_file = open(self.lock_path, "a+", encoding="utf-8")
        if not try_lock(self.lock_file):
            return False
        self.lock_file.truncate(0)
        self.lock_file.write(f"{os.getpid()}\n")
        self.lock_file.flush()
        return True

    def watcher_running(self):
        try:
            with open(self.lock_path, encoding="utf-8") as fh:
                return not try_lock(fh, shared=True)
        except FileNotFoundError:
            return False


# ---------------------------------------------------------------- polls
# A poll returns (outcome, details) when the wait is over, otherwise None.

def push_poll(branch, head):
    seen = []

    def poll():
        out = git("ls-remote", "origin", f"refs/heads/{branch}").split()
        remote = out[0] if out else None
        if not seen:
            seen.append(remote)
        if remote == head:
            return "pushed", {}
        if remote is None:
            return None
        git("fetch", "--quiet", "origin", branch)
        code, _, err = run("git", "merge-base", "--is-ancestor", head, remote)
        if code == 0:
            return "moved", {"remote_head": remote, "log_only": log_only(head, remote)}
        if code != 1:
            raise Temporary(f"git merge-base: {err}")
        if remote != seen[0]:
            return "diverged", {"remote_head": remote}
        return None

    return poll


def log_only(old, new):
    """True when every commit after `old` changes only the project logs."""
    names = git("log", "-m", "--no-renames", "--name-only", "--format=", "-z", f"{old}..{new}")
    return all(n.strip().startswith(LOG_FOLDERS) for n in names.split("\0") if n.strip())


def pr_poll(branch):
    def poll():
        found = gh_json("pr", "list", "--head", branch, "--state", "open",
                        "--json", "number,url,headRefOid,baseRefName")
        if not found:
            return None
        pr = found[0]
        return "open", {"head": pr["headRefOid"], "base": pr["baseRefName"],
                        "pr": {"number": pr["number"], "url": pr["url"]}}

    return poll


def coderabbit_poll(number, head, after):
    def poll():
        pr = gh_json("pr", "view", str(number), "--json", "headRefOid,headRefName,url")
        found = {"branch": pr["headRefName"], "pr": {"number": number, "url": pr["url"]}}
        if pr["headRefOid"] != head:
            # GitHub can show the previous head for a moment after a push.
            if run("git", "merge-base", "--is-ancestor", pr["headRefOid"], head)[0] == 0:
                return None
            return "head-changed", {**found, "pr_head": pr["headRefOid"]}
        result = check_result(head, after)
        return result and (result[0], {**found, "check": result[1]})

    return poll


def check_result(head, after):
    """The newest CodeRabbit check; the one with the ID `after` is an old result and does not count."""
    commit = f"repos/{{owner}}/{{repo}}/commits/{head}"
    runs = gh_json("api", f"{commit}/check-runs?check_name={CHECK_NAME}&per_page=100")["check_runs"]
    runs = [r for r in runs if r["name"] == CHECK_NAME]
    if runs:
        last = max(runs, key=lambda r: (r.get("started_at") or "", r.get("id") or 0))
        if last["status"] != "completed" or (after and last.get("id") == after):
            return None
        outcome = {"success": "finished", "skipped": "skipped"}.get(last["conclusion"], "not-reviewed")
        return outcome, {"id": last.get("id"), "conclusion": last["conclusion"], "title": (last.get("output") or {}).get("title"),
                         "url": last.get("html_url")}
    # GitHub lists the newest status of each context.
    statuses = gh_json("api", f"{commit}/status?per_page=100")["statuses"]
    status = next((s for s in statuses if s["context"] == CHECK_NAME), None)
    if not status or status["state"] == "pending" or (after and status.get("id") == after):
        return None
    outcome = "finished" if status["state"] == "success" else "not-reviewed"
    return outcome, {"id": status.get("id"), "conclusion": status["state"], "title": status.get("description"),
                     "url": status.get("target_url")}


def wait(poll, timeout, interval):
    """Poll until it ends or the time is over. Returns (outcome, details, last error)."""
    end = time.monotonic() + timeout
    error = None
    while True:
        try:
            result = poll()
            if result:
                return result[0], result[1], None
            error = None
        except Temporary as e:
            error = str(e)
        left = end - time.monotonic()
        if left <= 0:
            return "timeout", {}, error
        time.sleep(min(interval, left))


# ---------------------------------------------------------------- commands

def watch(state, ticket, command, known, make_poll, timeout, interval):
    """`known` holds the branch, head and PR given on the command line."""
    old = state.read() or {}
    if not state.lock():
        watching = {k: old[k] for k in ("last_command", "branch", "head", "pr") if k in old}
        return {"outcome": "already-running", "ticket": ticket, "watching": watching}
    out = {"outcome": "running", "ticket": ticket, **known}
    start = {"last_command": command, "last_outcome": "running", **known}
    if known.get("branch") not in (None, old.get("branch")):
        start = {"pr": None, "prbot": None, "head": None, **start}
    state.update(**start)
    try:
        preflight()
        outcome, found, error = wait(make_poll(), timeout, interval)
    except Fatal:
        state.update(last_outcome="error")
        raise
    result = {k: found[k] for k in ("branch", "pr") if k in found}
    if outcome == "open":
        result.update(head=found["head"], prbot=None)
    # A detail of an earlier outcome is removed: only this outcome's details stay.
    details = {k: found.get(k) for k in ("log_only", "remote_head", "pr_head", "check")}
    state.update(last_outcome=outcome, last_error=error, **details, **result)
    out.update(found, outcome=outcome)
    if error:
        out["last_error"] = error
    return out


def main(argv=None):
    args = parse(argv)
    code, top, _ = run("git", "rev-parse", "--show-toplevel")
    if code:
        raise Fatal("this folder is not in a Git repository")
    state = State(Path(top.strip()), args.ticket)
    if args.command == "status":
        stored = state.read()
        if stored is None:
            return {"outcome": "none", "ticket": args.ticket}
        return {"outcome": stored.get("last_outcome", "none"), "ticket": args.ticket, **stored,
                "watcher_running": state.watcher_running()}
    if args.command == "prbot":
        record = {"result": args.result, "message": args.message, "time": now()}
        state.update(prbot={k: v for k, v in record.items() if v})
        return {"outcome": "recorded", "ticket": args.ticket, "prbot": record}
    if args.command == "push":
        known = {"branch": args.branch, "head": args.head}
        poll, interval = (lambda: push_poll(args.branch, args.head)), 10
    elif args.command == "pr":
        known = {"branch": args.branch}
        poll, interval = (lambda: pr_poll(args.branch)), 5
    else:
        known = {"head": args.head, "pr": {"number": args.pr}}
        stored = (state.read() or {}).get("pr") or {}
        if stored.get("number") == args.pr:
            known["pr"] = stored
        poll, interval = (lambda: coderabbit_poll(args.pr, args.head, args.after)), 15
    return watch(state, args.ticket, args.command, known, poll, args.timeout, args.interval or interval)


def parse(argv):
    def ticket(value):
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*-[0-9]+", value):
            raise argparse.ArgumentTypeError("expected a ticket ID such as DEV-123")
        return value.upper()

    def sha(value):
        if not re.fullmatch(r"[0-9a-f]{40}", value):
            raise argparse.ArgumentTypeError("expected a full commit SHA (40 characters)")
        return value

    def branch(value):
        if not value or value.startswith("-"):
            raise argparse.ArgumentTypeError("expected a branch name")
        return value

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, timeout in (("push", 1800), ("pr", 120), ("coderabbit", 1800), ("prbot", None), ("status", None)):
        p = commands.add_parser(name)
        p.add_argument("--ticket", type=ticket, required=True)
        if name in ("push", "pr"):
            p.add_argument("--branch", type=branch, required=True)
        if name in ("push", "coderabbit"):
            p.add_argument("--head", type=sha, required=True)
        if name == "coderabbit":
            p.add_argument("--pr", type=int, required=True)
            p.add_argument("--after", type=int, metavar="CHECK_ID", help="ignore this finished check")
        if name == "prbot":
            p.add_argument("--result", choices=("sent", "unconfirmed"), required=True)
            p.add_argument("--message")
        if timeout:
            p.add_argument("--timeout", type=float, default=timeout, help="seconds")
            p.add_argument("--interval", type=float, help="seconds between two polls")
    return parser.parse_args(argv)


if __name__ == "__main__":
    try:
        print(json.dumps(main()))
    except Fatal as e:
        print(json.dumps({"outcome": "error", "reason": str(e)}))
        sys.exit(2)
