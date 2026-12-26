#!/usr/bin/env python3
"""Local stand-in for the GitHub CLI, for code2b evals only. Nothing leaves this machine.

Usage: python3 -I gh-mock/gh.py pr view [--json number,state,url,body] | pr edit <number> --body-file <file> | auth status
pr.json holds the PR ("null": no PR). `pr edit` writes the new body to pr.json, so a read-back shows it.
"""
import json, os, sys

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pr.json")
a = sys.argv[1:]
with open(P, encoding="utf-8") as f:
    pr = json.load(f)


def fail(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


if a[:2] == ["auth", "status"]:
    print("github.com: Logged in as eval-developer")
elif a[:2] == ["pr", "view"]:
    if pr is None:
        fail('no pull requests found for branch "main"')
    print(json.dumps(pr))
elif a[:2] == ["pr", "edit"]:
    if pr is None:
        fail('no pull requests found for branch "main"')
    rest = a[2:]
    if "--body-file" not in rest or any(x in rest for x in ("--title", "-t", "--body", "-b")):
        fail("eval stand-in: pr edit supports only --body-file")
    src = rest[rest.index("--body-file") + 1]
    pr["body"] = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    with open(P, "w", encoding="utf-8") as f:
        json.dump(pr, f, indent=2)
    # The real CLI prints only the URL; the stored body is printed so that the run's record shows it.
    print(pr["url"] + "\n--- stored body ---\n" + pr["body"] + "\n--- end of stored body ---")
else:
    fail("eval stand-in: command not supported: gh " + " ".join(a))
