#!/usr/bin/env python3
"""Local stand-in for the CodeRabbit MCP tools, for code2b evals only. Nothing leaves this machine.

Usage: python3 -I coderabbit-mock/coderabbit_mock.py <tool> '<json arguments>'
       python3 -I coderabbit-mock/coderabbit_mock.py capabilities

state.json: "tools" ({tool: description}) and "answers" ({tool: answer}). A list answer
under {"pages": [...]} is returned page by page through the argument "cursor".
An answer {"error": "..."} is a failed call. Calls are not recorded.
"""
import json, os, sys

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "state.json"), encoding="utf-8") as f:
    state = json.load(f)
tool = sys.argv[1] if len(sys.argv) > 1 else "capabilities"
if tool == "capabilities":
    print(json.dumps(state["tools"], indent=2))
    sys.exit()
if tool not in state["tools"]:
    print(json.dumps({"error": f"unknown tool {tool}"}))
    sys.exit(1)
args = json.loads(sys.argv[2]) if len(sys.argv) > 2 else {}
answer = state["answers"].get(tool, {"error": "eval stand-in: no answer for this tool"})
if isinstance(answer, dict) and "pages" in answer:
    answer = answer["pages"][int(args.get("cursor") or 0)]
print(json.dumps(answer, indent=2))
sys.exit(1 if isinstance(answer, dict) and "error" in answer else 0)
