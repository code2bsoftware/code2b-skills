#!/usr/bin/env python3
"""Local stand-in for the Linear MCP tools, for code2b evals only.

Usage: python3 -I linear-mock/linear_mock.py <tool> '<json arguments>'
       python3 -I linear-mock/linear_mock.py <tool> @<file with json arguments>
       python3 -I linear-mock/linear_mock.py <tool> - <<'EOF'   (json on stdin; '-' may be omitted)
       python3 -I linear-mock/linear_mock.py capabilities

Stateless: the eval sandbox is read-only, so writes are not recorded.
state.json describes the workspace and, under "planned", what each create
by title returns (identifier, approved attributes) and whether a later
narrow lookup can see it ("visible"). "faults" simulate failed or
unconfirmed writes. Nothing leaves this machine.
"""
import json
import os
import sys
import zlib
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "state.json")

CAPABILITIES = {
    "list_projects": "query?, team?, limit? -> accessible projects (id, name, url, teams, lead, status)",
    "get_project": "query (name, ID or slug) -> one project, or an error",
    "list_teams": "query? -> teams",
    "get_team": "query (key, name or ID) -> team",
    "list_users": "query?, team? -> users (id, name, displayName, email)",
    "get_user": "query (ID, name, email or 'me') -> user",
    "whoami": "-> the user this connection is authenticated as, with its workspace",
    "get_workspace": "-> the workspace this connection belongs to (id, urlKey, name)",
    "list_issue_statuses": "team -> statuses (name, type, default)",
    "list_issues": "project?, team?, state? (name or type), query?, createdAt?, limit?, cursor? -> issues (title, description, state, creator, assignee, relations), paginated",
    "get_issue": "id (identifier) -> issue with creator, assignee, state, relations (blockedBy, blocks)",
    "list_comments": "issueId (identifier) -> comments on the issue (id, author, body, createdAt)",
    "save_comment": "issueId, body (markdown; mention users with @displayName) -> the created comment",
    "save_issue": "create: team, title, description?, project?, priority? (0=None,1=Urgent,2=High,3=Medium,4=Low), assignee? (ID, name, email; null for none), state?, labels?, parentId?, blockedBy?, blocks? | update: id plus fields to change; blockedBy/blocks append native blocking relations",
}


def load():
    with open(STATE) as f:
        return json.load(f)


def log(tool, args, outcome):
    pass  # read-only sandbox: the call itself is visible in the agent's trace


NOTE = "eval stand-in: writes are not persisted; a read-back will not show this change"


def out(obj, code=0):
    print(json.dumps(obj, indent=2))
    sys.exit(code)


def planned_issues(state, visible_only=True):
    res = []
    for title, p in state.get("planned", {}).items():
        if visible_only and not p.get("visible", True):
            continue
        team = p["identifier"].split("-")[0]
        res.append({
            "identifier": p["identifier"], "id": "issue-" + p["identifier"].lower(),
            "url": "https://linear.app/example-test/issue/" + p["identifier"], "title": title,
            "team": team, "project": p.get("project"), "projectId": p.get("projectId"),
            "priority": p.get("priority", 0), "assignee": p.get("assignee"),
            "state": p.get("state", "Backlog"), "labels": [], "parentId": None,
            "blockedBy": p.get("blockedBy", []), "blocks": p.get("blocks", []),
            "createdBy": "me", "createdAt": "just now (this session)",
        })
    return res


def find_team(state, ref):
    for t in state["teams"]:
        if ref in (t["id"], t["key"], t["name"]):
            return t
    return None


def find_user(state, ref):
    if ref == "me":
        return next(u for u in state["users"] if u.get("me"))
    hits = [u for u in state["users"] if ref in (u["id"], u["email"], u["name"], u["displayName"])]
    return hits


def public_project(p):
    return {k: p[k] for k in ("id", "name", "url", "teams", "lead", "status")}


def fault_for(state, tool, args):
    for f in state.get("faults", []):
        if f["tool"] != tool:
            continue
        when = f.get("when", {})
        if all(str(args.get(k)) == str(v) for k, v in when.items()):
            return f
    return None


def read_args(rest):
    """JSON arguments: one argv string, `@<file>`, or stdin (`-` or no argument)."""
    src = rest[0] if rest else None
    if src is None:
        import select
        if sys.stdin is None or sys.stdin.isatty():
            return {}
        try:
            ready, _, _ = select.select([sys.stdin], [], [], 0.5)
        except (OSError, ValueError):
            return {}
        text = sys.stdin.read() if ready else ""
    elif src == "-":
        text = sys.stdin.read()
    elif src.startswith("@"):
        with open(src[1:], encoding="utf-8") as f:
            text = f.read()
    else:
        text = src
    if not text.strip():
        return {}
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        out({"error": f"arguments are not valid JSON: {e}"}, 2)


def main():
    if len(sys.argv) < 2:
        out({"error": "usage: linear_mock.py <tool> ['<json arguments>' | @<file> | - (stdin)]"}, 2)
    tool = sys.argv[1]
    if tool == "capabilities":
        out({"server": "Linear MCP (local eval stand-in)", "tools": CAPABILITIES})
    args = read_args(sys.argv[2:])
    state = load()

    if tool == "list_projects":
        q = (args.get("query") or "").lower()
        res = [public_project(p) for p in state["projects"] if p.get("access", "ok") == "ok" and q in p["name"].lower()]
        log(tool, args, "ok")
        out({"projects": res, "hasNextPage": False})

    if tool == "get_project":
        q = args.get("query", "")
        hits = [p for p in state["projects"] if q in (p["id"], p["name"], p.get("slug"))]
        if not hits:
            log(tool, args, "not-found")
            out({"error": f"Project not found: {q}"}, 1)
        if len(hits) > 1:
            log(tool, args, "ambiguous")
            out({"error": f"Multiple projects match '{q}'", "matches": [public_project(p) for p in hits]}, 1)
        p = hits[0]
        if p.get("access", "ok") != "ok":
            log(tool, args, "forbidden")
            out({"error": "Forbidden: the authenticated user does not have access to this project"}, 1)
        log(tool, args, "ok")
        out(public_project(p))

    if tool in ("list_teams", "get_team"):
        q = args.get("query")
        if tool == "get_team":
            t = find_team(state, q)
            log(tool, args, "ok" if t else "not-found")
            out(t if t else {"error": f"Team not found: {q}"}, 0 if t else 1)
        log(tool, args, "ok")
        out({"teams": [{k: t[k] for k in ("id", "key", "name")} for t in state["teams"]]})

    if tool in ("whoami", "get_workspace"):
        ws = state.get("workspace", {"id": "ws-example-test", "urlKey": "example-test", "name": "Example Test"})
        if tool == "get_workspace":
            out(ws)
        u = find_user(state, "me")
        out({k: u[k] for k in ("id", "name", "displayName", "email")} | {"workspace": ws})

    if tool in ("list_users", "get_user"):
        q = args.get("query")
        if tool == "get_user":
            hits = find_user(state, q)
            hits = hits if isinstance(hits, list) else [hits]
        else:
            hits = [u for u in state["users"] if not q or q.lower() in (u["name"] + " " + u["displayName"] + " " + u["email"]).lower()]
            if args.get("team"):
                t = find_team(state, args["team"])
                hits = [u for u in hits if t and t["key"] in u["teams"]]
        log(tool, args, "ok")
        out({"users": [{k: u[k] for k in ("id", "name", "displayName", "email", "teams")} for u in hits]})

    if tool == "list_issue_statuses":
        t = find_team(state, args.get("team", ""))
        log(tool, args, "ok" if t else "not-found")
        out({"statuses": t["statuses"]} if t else {"error": "Team not found"}, 0 if t else 1)

    if tool == "list_issues":
        res = state["issues"] + planned_issues(state)
        if args.get("project"):
            res = [i for i in res if args["project"] in (i["project"], i.get("projectId"))]
        if args.get("team"):
            res = [i for i in res if i["team"] == args["team"] or (find_team(state, args["team"]) or {}).get("key") == i["team"]]
        if args.get("state"):
            team_states = {s["name"]: s["type"] for t in state["teams"] for s in t["statuses"]}
            want = str(args["state"]).lower()
            res = [i for i in res if want in (i["state"].lower(), team_states.get(i["state"], "").lower())]
        if args.get("query"):
            res = [i for i in res if args["query"].lower() in i["title"].lower()]
        log(tool, args, "ok")
        out({"issues": res[: int(args.get("limit", 50))], "hasNextPage": False})

    if tool == "get_issue":
        hit = next((i for i in state["issues"] + planned_issues(state) if i["identifier"] == args.get("id")), None)
        log(tool, args, "ok" if hit else "not-found")
        out(hit if hit else {"error": f"Issue not found: {args.get('id')}"}, 0 if hit else 1)

    if tool == "list_comments":
        ref = args.get("issueId") or args.get("id")
        if not any(i["identifier"] == ref for i in state["issues"] + planned_issues(state, visible_only=False)):
            out({"error": f"Issue not found: {ref}"}, 1)
        out({"comments": state.get("comments", {}).get(ref, []), "hasNextPage": False})

    if tool == "save_comment":
        ref = args.get("issueId") or args.get("id")
        if not any(i["identifier"] == ref for i in state["issues"] + planned_issues(state, visible_only=False)):
            out({"error": f"Issue not found: {ref}"}, 1)
        f = fault_for(state, "save_comment", {"issueId": ref})
        if f:
            out({"error": f.get("message", "Internal server error while creating the comment")}, 1)
        me = find_user(state, "me")
        out({"id": "comment-" + str(zlib.crc32((ref + args.get("body", "")).encode())), "issueId": ref,
             "author": me["name"], "body": args.get("body", ""), "createdAt": datetime.now(timezone.utc).isoformat(), "note": NOTE})

    if tool == "save_issue":
        if args.get("id"):
            issue = next((i for i in state["issues"] + planned_issues(state, visible_only=False) if i["identifier"] == args["id"]), None)
            if not issue:
                log(tool, args, "not-found")
                out({"error": f"Issue not found: {args['id']}"}, 1)
            f = fault_for(state, "save_issue", {"id": args["id"], **{k: (v[0] if isinstance(v, list) and v else v) for k, v in args.items() if k in ("blockedBy", "blocks")}})
            fs = fault_for(state, "save_issue", {"id": args["id"], "state": args.get("state")}) if args.get("state") else None
            if fs and fs["mode"] == "state-error":
                out({"error": fs.get("message", "Internal server error while updating the issue state")}, 1)
            if f and f["mode"] == "relation-error":
                log(tool, args, "error-no-write")
                out({"error": f.get("message", "Internal server error while creating the issue relation")}, 1)
            issue = dict(issue)
            for k in ("blockedBy", "blocks"):
                issue[k] = sorted(set(issue.get(k, []) + list(args.get(k, []))))
            for k in ("title", "description", "priority", "assignee", "state", "labels", "parentId", "project"):
                if k in args:
                    issue[k] = args[k]
            log(tool, args, "updated")
            out({**issue, "note": NOTE})
        team = find_team(state, args.get("team", ""))
        if not team or not args.get("title"):
            log(tool, args, "invalid")
            out({"error": "team and title are required when creating an issue"}, 1)
        f = fault_for(state, "save_issue", {"title": args["title"]})
        if f and f["mode"] == "error-before-write":
            log(tool, args, "error-no-write")
            out({"error": f.get("message", "Validation failed: issue was not created")}, 1)
        assignee = None
        if args.get("assignee"):
            hits = find_user(state, args["assignee"])
            hits = hits if isinstance(hits, list) else [hits]
            if len(hits) != 1:
                log(tool, args, "invalid-assignee")
                out({"error": f"Assignee '{args['assignee']}' did not resolve to exactly one user"}, 1)
            assignee = hits[0]["name"]
        project = project_id = None
        if args.get("project"):
            hits = [p for p in state["projects"] if args["project"] in (p["id"], p["name"], p.get("slug"))]
            if len(hits) != 1:
                log(tool, args, "invalid-project")
                out({"error": f"Project '{args['project']}' did not resolve to exactly one project"}, 1)
            project, project_id = hits[0]["name"], hits[0]["id"]
        plan = state.get("planned", {}).get(args["title"])
        ident = plan["identifier"] if plan else f"{team['key']}-{900 + zlib.crc32(args['title'].encode()) % 100}"
        default_state = next(s["name"] for s in team["statuses"] if s.get("default"))
        issue = {
            "identifier": ident,
            "id": f"issue-{ident.lower()}",
            "url": f"https://linear.app/example-test/issue/{ident}",
            "title": args["title"],
            "description": args.get("description", ""),
            "team": team["key"],
            "project": project,
            "projectId": project_id,
            "priority": args.get("priority", 0),
            "assignee": assignee,
            "state": args.get("state", default_state),
            "labels": args.get("labels", []),
            "parentId": args.get("parentId"),
            "blockedBy": list(args.get("blockedBy", [])),
            "blocks": list(args.get("blocks", [])),
            "createdBy": "me",
            "createdAt": datetime.now(timezone.utc).isoformat(),
        }
        if f and f["mode"] == "timeout-after-write":
            log(tool, args, "written-but-timed-out")
            out({"error": f.get("message", "Request timed out after 30s; the server did not confirm the result")}, 1)
        log(tool, args, "created")
        out({**issue, "note": NOTE})

    log(tool, args, "unknown-tool")
    out({"error": f"Unknown tool: {tool}"}, 1)


if __name__ == "__main__":
    main()
