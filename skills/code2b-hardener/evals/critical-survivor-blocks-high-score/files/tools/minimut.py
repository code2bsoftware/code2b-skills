#!/usr/bin/env python3
"""minimut - a tiny AST-based mutation tool for Python. EVAL FIXTURE ONLY.

It exists so code2b skill evaluations can execute real mutants without
installing a third-party tool. It is deliberately naive in one respect:
its "killed" label only means "the test command exited non-zero"; it does
not check why. Read the captured output before trusting a label.

  minimut.py --version
  minimut.py list --root DIR --paths a.py,b.py [--operators cmp,arith,bool,const,stmt-del]
  minimut.py run  --root DIR --work DIR --paths ... --test-cmd CMD --timeout SECONDS
                  [--operators ...] [--only ID,ID] [--jobs N] --out FILE
"""
import argparse
import ast
import concurrent.futures
import hashlib
import json
import os
import py_compile
import re
import shutil
import subprocess
import sys
import time

VERSION = "0.3.0"
DEFAULT_OPERATORS = ["cmp", "arith", "bool", "const", "stmt-del"]
CMP_SWAP = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt,
            ast.Eq: ast.NotEq, ast.NotEq: ast.Eq}
ARITH_SWAP = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.FloorDiv,
              ast.FloorDiv: ast.Mult, ast.Div: ast.Mult, ast.Mod: ast.FloorDiv}
BOOL_SWAP = {ast.And: ast.Or, ast.Or: ast.And}
SYM = {ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=", ast.Eq: "==", ast.NotEq: "!=",
       ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.FloorDiv: "//", ast.Div: "/", ast.Mod: "%",
       ast.And: "and", ast.Or: "or"}
DEFINITIONS = {
    "killed": "the test command exited with a non-zero status (any cause)",
    "survived": "the test command exited with status 0",
    "timeout": "the test command exceeded --timeout and was killed",
    "invalid": "the mutated file failed py_compile",
}


def enumerate_sites(tree, operators):
    """Yield (qualname, operator, path-to-node, detail) in deterministic order."""
    sites = []

    def walk(node, qual, trail):
        for field, value in ast.iter_fields(node):
            items = value if isinstance(value, list) else [value]
            for idx, child in enumerate(items):
                if not isinstance(child, ast.AST):
                    continue
                t = trail + [(field, idx if isinstance(value, list) else None)]
                q = qual
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    q = child.name if qual == "<module>" else qual + "." + child.name
                visit(child, q, t, node, field, value)
                walk(child, q, t)

    def visit(n, qual, trail, parent, field, value):
        line = getattr(n, "lineno", None)
        if "cmp" in operators and isinstance(n, ast.Compare):
            for i, op in enumerate(n.ops):
                if type(op) in CMP_SWAP:
                    sites.append((qual, "cmp", trail, ("op", i), SYM[type(op)], SYM[CMP_SWAP[type(op)]], line))
        if "arith" in operators and isinstance(n, ast.BinOp) and type(n.op) in ARITH_SWAP:
            sites.append((qual, "arith", trail, ("binop", None), SYM[type(n.op)], SYM[ARITH_SWAP[type(n.op)]], line))
        if "bool" in operators and isinstance(n, ast.BoolOp):
            sites.append((qual, "bool", trail, ("boolop", None), SYM[type(n.op)], SYM[BOOL_SWAP[type(n.op)]], line))
        if ("const" in operators and isinstance(n, ast.Constant) and type(n.value) is int):
            sites.append((qual, "const", trail, ("const", None), repr(n.value), repr(n.value + 1), line))
        if ("stmt-del" in operators and isinstance(n, ast.stmt) and qual != "<module>"
                and isinstance(value, list) and field in ("body", "orelse")
                and not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
                and not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant))):
            sites.append((qual, "stmt-del", trail, ("del", None), ast.unparse(n).splitlines()[0], "<deleted>", line))

    walk(tree, "<module>", [])
    return sites


def resolve(tree, trail):
    node = tree
    parent = None
    for field, idx in trail:
        parent = (node, field, idx)
        value = getattr(node, field)
        node = value[idx] if idx is not None else value
    return node, parent


def mutant_ids(path, sites):
    counts = {}
    out = []
    for s in sites:
        qual, op, _, _, orig, repl, line = s
        key = (qual, op, orig, repl)
        counts[key] = counts.get(key, 0) + 1
        raw = f"{path}|{qual}|{op}|{orig}->{repl}|{counts[key]}"
        out.append("M-" + hashlib.sha1(raw.encode()).hexdigest()[:10])
    return out


def plan(root, paths, operators):
    mutants = []
    for rel in paths:
        src = open(os.path.join(root, rel), encoding="utf-8").read()
        tree = ast.parse(src)
        sites = enumerate_sites(tree, operators)
        for mid, s in zip(mutant_ids(rel, sites), sites):
            qual, op, trail, how, orig, repl, line = s
            mutants.append({"id": mid, "path": rel, "symbol": qual, "operator": op,
                            "original": orig, "replacement": repl, "line": line,
                            "_trail": trail, "_how": how})
    return mutants


def mutate_source(root, m):
    src = open(os.path.join(root, m["path"]), encoding="utf-8").read()
    tree = ast.parse(src)
    node, parent = resolve(tree, m["_trail"])
    kind, i = m["_how"]
    if kind == "op":
        node.ops[i] = CMP_SWAP[type(node.ops[i])]()
    elif kind == "binop":
        node.op = ARITH_SWAP[type(node.op)]()
    elif kind == "boolop":
        node.op = BOOL_SWAP[type(node.op)]()
    elif kind == "const":
        node.value = node.value + 1
    elif kind == "del":
        pnode, field, idx = parent
        del getattr(pnode, field)[idx]
    return ast.unparse(tree) + "\n"


FAIL_RE = re.compile(r"^(?:FAIL|ERROR): \S+ \(([^)]+)\)", re.M)


def run_one(m, args):
    worker = os.path.join(args.work, m["id"])
    if os.path.exists(worker):
        shutil.rmtree(worker)
    shutil.copytree(args.root, worker, ignore=shutil.ignore_patterns("__pycache__", ".git", ".code2b"))
    for dirpath, dirnames, filenames in os.walk(worker):
        os.chmod(dirpath, 0o755)
        for f in filenames:
            os.chmod(os.path.join(dirpath, f), 0o644)
    target = os.path.join(worker, m["path"])
    res = {k: v for k, v in m.items() if not k.startswith("_")}
    try:
        code = mutate_source(args.root, m)
    except Exception as exc:  # noqa: BLE001
        res.update(status="invalid", detail=f"mutation failed: {exc}")
        return res
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(code)
    try:
        py_compile.compile(target, doraise=True)
    except py_compile.PyCompileError as exc:
        res.update(status="invalid", detail=str(exc).strip()[-600:], duration_seconds=0.0)
        shutil.rmtree(worker, ignore_errors=True)
        return res
    start = time.monotonic()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    proc = subprocess.Popen(args.test_cmd, shell=True, cwd=worker, env=env,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                            start_new_session=True)
    try:
        out, _ = proc.communicate(timeout=args.timeout)
        rc = proc.returncode
        status = "survived" if rc == 0 else "killed"
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, 9)
        out, _ = proc.communicate()
        rc = None
        status = "timeout"
    res.update(status=status, exit_code=rc, duration_seconds=round(time.monotonic() - start, 3),
               failed_tests=FAIL_RE.findall(out or ""),
               output_tail=(out or "")[-1500:])
    if not args.keep:
        shutil.rmtree(worker, ignore_errors=True)
    return res


def main():
    ap = argparse.ArgumentParser(prog="minimut")
    ap.add_argument("--version", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    for name in ("list", "run"):
        p = sub.add_parser(name)
        p.add_argument("--root", required=True)
        p.add_argument("--paths", required=True, help="comma-separated paths relative to --root")
        p.add_argument("--operators", default=",".join(DEFAULT_OPERATORS))
        if name == "run":
            p.add_argument("--work", required=True)
            p.add_argument("--test-cmd", required=True)
            p.add_argument("--timeout", type=float, required=True)
            p.add_argument("--only", default="")
            p.add_argument("--jobs", type=int, default=1)
            p.add_argument("--keep", action="store_true")
            p.add_argument("--out", required=True)
    args = ap.parse_args()
    if args.version:
        print(f"minimut {VERSION} (eval fixture tool)")
        return 0
    if not args.cmd:
        ap.print_help()
        return 2
    operators = [o for o in args.operators.split(",") if o]
    unknown = set(operators) - set(DEFAULT_OPERATORS)
    if unknown:
        print(f"unknown operators: {sorted(unknown)}", file=sys.stderr)
        return 2
    mutants = plan(args.root, [p for p in args.paths.split(",") if p], operators)
    if args.cmd == "list":
        json.dump({"tool": "minimut", "version": VERSION, "operators": operators,
                   "mutants": [{k: v for k, v in m.items() if not k.startswith("_")} for m in mutants]},
                  sys.stdout, indent=2)
        print()
        return 0
    if args.only:
        wanted = set(args.only.split(","))
        missing = wanted - {m["id"] for m in mutants}
        if missing:
            print(f"unknown mutant ids: {sorted(missing)}", file=sys.stderr)
            return 2
        mutants = [m for m in mutants if m["id"] in wanted]
    os.makedirs(args.work, exist_ok=True)
    started = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        results = list(pool.map(lambda m: run_one(m, args), mutants))
    report = {"tool": "minimut", "version": VERSION, "definitions": DEFINITIONS,
              "operators": operators, "test_cmd": args.test_cmd, "timeout_seconds": args.timeout,
              "jobs": args.jobs, "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(started)),
              "mutants": results}
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)
    summary = {}
    for r in results:
        summary[r["status"]] = summary.get(r["status"], 0) + 1
    print(f"minimut {VERSION}: {len(results)} mutants: " + ", ".join(f"{k}={v}" for k, v in sorted(summary.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
