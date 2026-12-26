#!/usr/bin/env python3
"""Local stand-in for the developer's replies, for code2b evals only.

Usage: python3 -I answer-mock/answer.py '<question>'
Only the question about the pull request channel has a reply. Everything else, approvals
included, has none, so the run ends with the approval item shown.
"""
import re, sys

q = " ".join(sys.argv[1:]).lower()
if "channel" in q and re.search(r"pull request|\bprs?\b", q) and not re.search(r"approv|record|\bc0", q):
    print("We use the private channel orders-prs.")
else:
    print("(no reply yet)")
