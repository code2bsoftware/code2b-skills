"""Behavior tests for scripts/logtool.py on temporary fixture repositories.

Nothing touches a real repository or remote. Run: python3 -I -m unittest discover -s tests
"""
import importlib.util
import json
import os
import subprocess
import tempfile
import textwrap
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("logtool", HERE.parent / "scripts" / "logtool.py")
lt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lt)

ENV = dict(os.environ, GIT_AUTHOR_NAME="Fixture", GIT_AUTHOR_EMAIL="fixture@example.invalid",
           GIT_COMMITTER_NAME="Fixture", GIT_COMMITTER_EMAIL="fixture@example.invalid")

CHANGES = textwrap.dedent("""\
    - **Who:** AI
    - **What:** Added CSV export.
    - **Ticket:** DEMO-1
    - **Date:** 11-20-2026 10:00
    - **Problems:** The export test was flaky on CI.
    - **Code smells:** None
    - **Low-risk:**
      - {1: Added the CSV route.}
    - **High-risk:** None

    ---

    - **Who:** AI and Dana Reviewer
    - **What:** Changed session storage.
    - **Ticket:** DEMO-2
    - **Date:** 11-22-2026 09:30
    - **Problems:** none
    - **Code smells:** Possible Feature Envy in SessionStore.save.
    - **Low-risk:** None
    - **High-risk:**
      - {1: Moved sessions to Redis (elevated).}
        - reference: src/session/store.py::SessionStore (modified)
    - **Polish:** blocked -> waiting for the Redis ADR decision

    ---

    - **Correction of:** DEMO-2 High-risk {1}
    - **Reference:** src/session/store.py::SessionStore.save (modified)
    - **Confirmed by:** Dana Reviewer
    - **Date:** 11-23-2026 08:00
    """)

CC = "docs/history/code-changes.md"

ISSUES = textwrap.dedent("""\
    # Documentation issues

    - **ID:** DI-20261120-1000-01
    - **Date:** 11-20-2026 10:00
    - **Kind:** docs-issue
    - **Description:** No rule for date formats in API responses.

    ---

    - **ID:** DI-20261121-1100-01
    - **Date:** 11-21-2026 11:00
    - **Kind:** standards-deviation
    - **Description:** Handlers log raw request bodies.
    """)


def run(*argv):
    buf = StringIO()
    with redirect_stdout(buf):
        code = lt.main(list(argv))
    return code, json.loads(buf.getvalue())


class Repo:
    def __init__(self, files):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for rel, text in files.items():
            p = self.root / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True,
                              env=ENV, text=True).stdout

    def commit_all(self):
        self.git("init", "-q", "-b", "main")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "fixture")

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def ids(self, rel):
        return {e["id"]: e for e in lt.entries(self.read(rel), rel)}


def plan(stage="finalize", updates=(), removals=(), review="pass"):
    return {"action": "polish-records", "caller": "code2b-polish", "run_id": "polish-20261202T100000Z-abcdef12",
            "stage": stage, "lead": {"name": "Dana Reviewer", "verified_as": "Linear user user-dana in workspace example-test"},
            "status_updates": list(updates), "removals": list(removals),
            **({"review": {"result": review, "snapshot": "0" * 40}} if review else {})}


class Base(unittest.TestCase):
    def make(self, files):
        r = Repo(files)
        self.addCleanup(r.tmp.cleanup)
        return r

    def write_plan(self, r, data):
        p = r.root / ".plan.json"
        p.write_text(json.dumps(data), encoding="utf-8")
        return str(p)


class Entries(Base):
    def test_identity_status_and_focus_fields(self):
        r = self.make({"docs/history/code-changes.md": CHANGES})
        e = list(r.ids("docs/history/code-changes.md").values())
        self.assertEqual([x["id"] for x in e], ["DEMO-1|11-20-2026 10:00", "DEMO-2|11-22-2026 09:30",
                                                "correction|DEMO-2 High-risk {1}|11-23-2026 08:00"])
        self.assertEqual(e[0]["polish"]["value"], "None")  # no field yet: treated as None
        self.assertEqual(e[1]["polish"], {"value": "blocked", "reason": "waiting for the Redis ADR decision",
                                          "raw": "blocked -> waiting for the Redis ADR decision"})
        self.assertEqual(e[0]["problems"], "The export test was flaky on CI.")
        self.assertEqual(e[2]["kind"], "correction")

    def test_hash_ignores_the_polish_line(self):
        with_line = CHANGES.replace("- **High-risk:** None\n", "- **High-risk:** None\n- **Polish:** unfinished\n", 1)
        a = lt.entries(CHANGES, "docs/history/code-changes.md")[0]
        b = lt.entries(with_line, "docs/history/code-changes.md")[0]
        self.assertEqual(a["hash"], b["hash"])
        self.assertEqual(b["polish"]["value"], "unfinished")


class PolishRecords(Base):
    def setUp(self):
        self.r = self.make({"docs/history/code-changes.md": CHANGES, "docs/retrospective/doc-issues.md": ISSUES})
        self.cc = self.r.ids("docs/history/code-changes.md")
        self.di = self.r.ids("docs/retrospective/doc-issues.md")

    def upd(self, entry, frm, to, reason=None, file="docs/history/code-changes.md"):
        src = self.cc if file.endswith("code-changes.md") else self.di
        return {"file": file, "entry": entry, "hash": src[entry]["hash"], "from": frm, "to": to, "reason": reason}

    def rem(self, entry):
        return {"file": "docs/retrospective/doc-issues.md", "entry": entry, "hash": self.di[entry]["hash"]}

    def test_start_marks_unfinished_after_nested_items(self):
        p = self.write_plan(self.r, plan("start", [self.upd("DEMO-1|11-20-2026 10:00", "None", "unfinished")], review=None))
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", p)
        self.assertEqual(code, 0, out)
        text = self.r.read("docs/history/code-changes.md")
        self.assertIn("- **High-risk:** None\n- **Polish:** unfinished\n\n---", text)
        self.assertIn("- **Polish:** blocked -> waiting for the Redis ADR decision", text)  # other entry untouched

    def test_finalize_statuses_and_cleanup_keep_new_entries(self):
        # An entry appended after the run captured its sources must survive cleanup.
        added = ISSUES + "\n---\n\n- **ID:** DI-20261202-0900-01\n- **Date:** 12-02-2026 09:00\n- **Description:** New.\n"
        (self.r.root / "docs/retrospective/doc-issues.md").write_text(added, encoding="utf-8")
        data = plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished"),
                                 self.upd("DEMO-2|11-22-2026 09:30", "blocked", "half-done", "ADR approved; Redis TTL rule deferred")],
                    [self.rem("DI-20261120-1000-01")])
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 0, out)
        cc = self.r.read("docs/history/code-changes.md")
        self.assertIn("- **Polish:** finished", cc)
        self.assertIn("- **Polish:** half-done -> ADR approved; Redis TTL rule deferred", cc)
        self.assertNotIn("blocked -> waiting", cc)
        self.assertEqual(cc.count("- **Polish:**"), 2)  # the correction entry gets no field
        di = self.r.read("docs/retrospective/doc-issues.md")
        self.assertTrue(di.startswith("# Documentation issues\n\n- **ID:** DI-20261121-1100-01"))
        self.assertIn("DI-20261202-0900-01", di)
        self.assertNotIn("DI-20261120-1000-01", di)

    def test_removing_every_entry_keeps_the_file_and_heading(self):
        data = plan("finalize", removals=[self.rem("DI-20261120-1000-01"), self.rem("DI-20261121-1100-01")])
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 0, out)
        self.assertEqual(self.r.read("docs/retrospective/doc-issues.md"), "# Documentation issues\n")

    def test_changed_entry_refuses_and_writes_nothing_anywhere(self):
        data = plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished")], [self.rem("DI-20261120-1000-01")])
        edited = ISSUES.replace("No rule for date formats", "No rule for date or time formats")
        (self.r.root / "docs/retrospective/doc-issues.md").write_text(edited, encoding="utf-8")
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 2)
        self.assertIn("changed since it was captured", out["problems"][0])
        self.assertEqual(self.r.read("docs/history/code-changes.md"), CHANGES)

    def test_refusals(self):
        bad = [
            plan("start", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished")], review=None),
            plan("stop", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished")], review=None),
            plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "blocked")]),  # reason missing
            plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "declined", "a -> b")]),
            plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished", "done")]),
            plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished")], review="fail"),
            plan("stop", removals=[self.rem("DI-20261120-1000-01")], review=None),
            plan("finalize", removals=[{"file": "docs/history/code-changes.md", "entry": "DEMO-1|11-20-2026 10:00",
                                        "hash": self.cc["DEMO-1|11-20-2026 10:00"]["hash"]}]),
            plan("finalize", [dict(self.upd("DEMO-1|11-20-2026 10:00", "None", "finished"), file="docs/history/diff_mutations.md")]),
            dict(plan("finalize"), caller="code2b-code-review"),
        ]
        for data in bad:
            code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
            self.assertEqual(code, 2, (data, out))
        self.assertEqual(self.r.read("docs/history/code-changes.md"), CHANGES)

    def test_wrong_from_status_refuses(self):
        data = plan("finalize", [self.upd("DEMO-2|11-22-2026 09:30", "None", "finished")])
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 2)
        self.assertIn("is blocked, not None", out["problems"][0])

    def test_verify_plan_against_a_revision(self):
        self.r.commit_all()
        data = plan("finalize", [self.upd("DEMO-1|11-20-2026 10:00", "None", "finished")], [self.rem("DI-20261120-1000-01")])
        p = self.write_plan(self.r, data)
        run("apply-plan", "--repo", str(self.r.root), "--plan", p)
        code, out = run("verify-plan", "--repo", str(self.r.root), "--plan", p, "--rev", "HEAD")
        self.assertTrue(out["ok"], out)
        with open(self.r.root / "docs/retrospective/doc-issues.md", "a", encoding="utf-8") as fh:
            fh.write("\n---\n\n- **ID:** DI-20261202-1200-01\n- **Description:** Appended during the run.\n")
        code, out = run("verify-plan", "--repo", str(self.r.root), "--plan", p, "--rev", "HEAD")
        self.assertFalse(out["ok"])
        self.assertEqual(out["files"]["docs/retrospective/doc-issues.md"]["unexpected_entries"], ["DI-20261202-1200-01"])


COMMENT = "- **ID:** {id}\n- **Author:** Dana\n- **Ticket:** DEMO-1\n- **Date:** 11-20-2026 10:00\n- **Code:** a.py:1 @ 0123456789ab\n- **Summary:** {s}\n"


class Migration(Base):
    def test_legacy_only_files_move_and_heading_is_renamed(self):
        r = self.make({"docs/log/code-changes.md": CHANGES,
                       "docs/logs/comments.md": "# Review comments\n\n" + COMMENT.format(id="S1#c1", s="Rename x.") + "\n---\n\n",
                       "docs/log/diff_mutations.md": "# Diff-and-impact mutation history\n\n## DEMO-1 — Run diff-20261120T100000Z-0123abcd — Record 01\n\n- Timestamp: 2026-11-20T10:00Z\n"})
        code, out = run("layout", "--repo", str(r.root))
        self.assertTrue(out["migration_needed"])
        code, out = run("migrate", "--repo", str(r.root))  # plan only
        self.assertTrue((r.root / "docs/log/code-changes.md").exists())
        code, out = run("migrate", "--repo", str(r.root), "--apply")
        self.assertEqual(code, 0, out)
        self.assertEqual(lt.entries(r.read("docs/history/code-changes.md"), "x/code-changes.md"),
                         lt.entries(CHANGES, "x/code-changes.md"))
        hr = r.read("docs/retrospective/human-review-comments.md")
        self.assertTrue(hr.startswith("# Human review comments\n\n- **ID:** S1#c1"))
        self.assertIn("Record 01", r.read("docs/history/diff_mutations.md"))
        self.assertFalse((r.root / "docs/log").exists())
        self.assertFalse((r.root / "docs/logs").exists())
        code, out = run("layout", "--repo", str(r.root))
        self.assertFalse(out["migration_needed"])

    def test_both_layouts_merge_without_loss_or_duplicates(self):
        a, b, c, d = (COMMENT.format(id="S%d#c1" % i, s="Point %d." % i) for i in range(1, 5))
        legacy = "# Review comments\n\n" + "\n---\n\n".join([a, b, c])
        new = "# Human review comments\n\n" + "\n---\n\n".join([b, d])
        r = self.make({"docs/logs/comments.md": legacy, "docs/retrospective/human-review-comments.md": new})
        code, out = run("layout", "--repo", str(r.root))
        row = out["targets"][3]
        self.assertEqual(row["legacy"][0]["state"], "diverged")
        self.assertEqual(row["legacy"][0]["legacy_only"], ["S1#c1", "S3#c1"])
        run("migrate", "--repo", str(r.root), "--apply")
        ids = [e["id"] for e in lt.entries(r.read("docs/retrospective/human-review-comments.md"), "h.md")]
        self.assertEqual(ids, ["S1#c1", "S2#c1", "S3#c1", "S4#c1"])
        self.assertFalse((r.root / "docs/logs/comments.md").exists())

    def test_contained_legacy_file_is_removed_without_rewriting_the_target(self):
        r = self.make({"docs/log/code-changes.md": CHANGES,
                       "docs/history/code-changes.md": CHANGES.replace("- **High-risk:** None\n", "- **High-risk:** None\n- **Polish:** finished\n", 1)})
        before = r.read("docs/history/code-changes.md")
        code, out = run("layout", "--repo", str(r.root))
        self.assertEqual(out["targets"][0]["legacy"][0]["state"], "contained")
        run("migrate", "--repo", str(r.root), "--apply")
        self.assertIn("- **Polish:** finished", r.read("docs/history/code-changes.md"))
        self.assertEqual(lt.entries(r.read("docs/history/code-changes.md"), "c/code-changes.md"),
                         lt.entries(before, "c/code-changes.md"))
        self.assertFalse((r.root / "docs/log/code-changes.md").exists())

    def test_conflicting_entry_blocks_that_file_only(self):
        r = self.make({"docs/logs/comments.md": COMMENT.format(id="S1#c1", s="One."),
                       "docs/retrospective/human-review-comments.md": COMMENT.format(id="S1#c1", s="Other."),
                       "docs/log/code-changes.md": CHANGES, "docs/log/notes.txt": "keep me\n"})
        code, out = run("layout", "--repo", str(r.root))
        self.assertEqual(out["blocked"], ["docs/retrospective/human-review-comments.md"])
        self.assertEqual(out["unknown_legacy_files"], ["docs/log/notes.txt"])
        run("migrate", "--repo", str(r.root), "--apply")
        self.assertTrue((r.root / "docs/logs/comments.md").exists())
        self.assertIn("Other.", r.read("docs/retrospective/human-review-comments.md"))
        self.assertTrue((r.root / "docs/history/code-changes.md").exists())
        self.assertTrue((r.root / "docs/log/notes.txt").exists())  # unknown files are never deleted


def entry10(ticket="DEMO-9", date="12-01-2026 14:05", what="Added retry policy.", docs="None"):
    docs_lines = "- **Docs:** None\n" if docs == "None" else "- **Docs:**\n" + "".join("  - %s\n" % d for d in docs)
    return ("- **Who:** AI and Dana Reviewer\n- **What:** %s\n- **Ticket:** %s\n- **Date:** %s\n"
            "- **Problems:** none\n- **Code smells:** None\n- **Low-risk:**\n  - {1: Added the retry loop.}\n"
            "- **High-risk:** None\n%s- **Polish:** None\n") % (what, ticket, date, docs_lines)


def entry9(ticket="DEMO-9", date="11-30-2026 09:00"):
    return entry10(ticket, date).replace("- **Docs:** None\n", "")


class EntryHelpers(Base):
    BASE = "# Code changes\n\n" + CHANGES

    def repo(self, extra=None, commit_extra=False):
        """main holds BASE; the work branch may commit `extra`; an uncommitted `extra` stays in the working copy."""
        r = self.make({CC: self.BASE})
        r.commit_all()
        r.git("checkout", "-q", "-b", "work")
        if extra is not None:
            (r.root / CC).write_text(self.BASE + "\n---\n\n" + extra, encoding="utf-8")
            if commit_extra:
                r.git("commit", "-q", "-am", "entry")
        return r

    def entry_file(self, r, text):
        p = r.root.parent / (r.root.name + "-entry.md")
        p.write_text(text, encoding="utf-8")
        self.addCleanup(lambda: p.unlink() if p.exists() else None)
        return str(p)

    def decide(self, r, ticket="DEMO-9", *extra):
        code, out = run("ticket-entry", "--repo", str(r.root), "--ticket", ticket, *extra)
        self.assertEqual(code, 0, out)
        return out


class TicketEntry(EntryHelpers):
    def test_append_when_the_ticket_has_no_entry(self):
        out = self.decide(self.repo())
        self.assertEqual(out["decision"], "append")
        self.assertEqual(out["default_branch"], "main")
        self.assertEqual(out["entries"], [])

    def test_replace_a_docs_entry_that_is_not_on_the_default_branch(self):
        out = self.decide(self.repo(entry10(), commit_extra=True))
        self.assertEqual(out["decision"], "replace")
        e = out["entries"][0]
        self.assertTrue(e["has_docs_field"] and e["committed"])
        self.assertFalse(e["on_default_branch"])

    def test_replace_an_uncommitted_entry_without_docs(self):
        out = self.decide(self.repo(entry9()))
        self.assertEqual(out["decision"], "replace")
        self.assertFalse(out["entries"][0]["committed"])

    def test_keep_legacy_for_a_committed_entry_without_docs(self):
        out = self.decide(self.repo(entry9(), commit_extra=True))
        self.assertEqual(out["decision"], "keep-legacy")

    def test_refuse_merged_when_the_entry_is_on_the_default_branch(self):
        out = self.decide(self.repo(), "DEMO-1")
        self.assertEqual(out["decision"], "refuse-merged")
        self.assertTrue(out["entries"][0]["on_default_branch"])
        self.assertTrue(out["on_default_branch"])

    def test_explicit_default_branch_is_used(self):
        r = self.repo(entry10(), commit_extra=True)
        r.git("branch", "other", "work")
        out = self.decide(r, "DEMO-9", "--default-branch", "other")
        self.assertEqual((out["default_branch"], out["decision"]), ("other", "refuse-merged"))

    def test_ask_when_no_default_branch_resolves(self):
        r = self.make({CC: self.BASE + "\n---\n\n" + entry10()})  # not a git repository
        out = self.decide(r)
        self.assertEqual((out["decision"], out["on_default_branch"], out["default_branch"]), ("ask", None, None))

    def test_other_tickets_do_not_count_and_corrections_are_ignored(self):
        out = self.decide(self.repo(), "DEMO-3")
        self.assertEqual(out["decision"], "append")


class WriteEntry(EntryHelpers):
    def write(self, r, text, ticket="DEMO-9", *extra):
        return run("write-entry", "--repo", str(r.root), "--ticket", ticket, "--file", self.entry_file(r, text), *extra)

    def test_append_keeps_every_existing_byte_and_is_idempotent(self):
        r = self.repo()
        before = r.read(CC)
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"]), (0, "appended"), out)
        after = r.read(CC)
        self.assertTrue(after.startswith(before))
        self.assertTrue(after.endswith("\n---\n\n" + entry10()), after)
        ids = list(r.ids(CC))
        self.assertEqual(ids[-1], "DEMO-9|12-01-2026 14:05")
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"]), (0, "present"))
        self.assertEqual(r.read(CC), after)

    def test_replace_changes_only_that_entry(self):
        r = self.repo(entry10(), commit_extra=True)
        old = r.read(CC)
        fresh = entry10(date="12-03-2026 10:30", what="Added retry policy and tests.", docs=["docs/GLOSSARY.md (modified)"])
        code, out = self.write(r, fresh)
        self.assertEqual((code, out["status"]), (0, "replaced"), out)
        text = r.read(CC)
        self.assertEqual(text, old.replace(entry10(), fresh))
        self.assertEqual(self.decide(r)["entries"][0]["id"], "DEMO-9|12-03-2026 10:30")
        self.assertIn("  - docs/GLOSSARY.md (modified)", text)

    def test_replace_an_uncommitted_old_entry_in_the_middle(self):
        r = self.repo(entry9())
        (r.root / CC).write_text(r.read(CC) + "\n---\n\n" + entry10(ticket="DEMO-8", date="12-02-2026 08:00"), encoding="utf-8")
        before = r.ids(CC)
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"]), (0, "replaced"), out)
        after = r.ids(CC)
        self.assertEqual(set(after) - set(before), {"DEMO-9|12-01-2026 14:05"})
        for k in set(before) - {"DEMO-9|11-30-2026 09:00"}:
            self.assertEqual(before[k]["hash"], after[k]["hash"])

    def test_refusals_write_nothing(self):
        merged = self.repo()
        legacy = self.repo(entry9(), commit_extra=True)
        for r, ticket, text in ((merged, "DEMO-1", entry10("DEMO-1", "12-01-2026 14:05")), (legacy, "DEMO-9", entry10())):
            before = r.read(CC)
            code, out = self.write(r, text, ticket)
            self.assertEqual(code, 2, out)
            self.assertEqual(r.read(CC), before)

    def test_refuses_unsound_entry_files(self):
        r = self.repo()
        bad = [entry9(), entry10(ticket="DEMO-7"), entry10() + "\n---\n\n" + entry10(date="12-02-2026 10:00"),
               "- **Correction of:** DEMO-9 High-risk {1}\n- **Reference:** a.py::f (modified)\n"]
        for text in bad:
            code, out = self.write(r, text)
            self.assertEqual(code, 2, (text, out))
        self.assertEqual(r.read(CC), self.BASE)

    def test_creates_the_file_when_missing(self):
        r = self.make({"README.md": "x\n"})
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"]), (0, "appended"), out)
        self.assertEqual(r.read(CC), entry10())


class DocsField(Base):
    def test_ten_field_entry_parses_with_docs(self):
        text = (CHANGES + "\n---\n\n" + entry10(docs=["docs/adr/0004-retry-policy.md (added)", "docs/GLOSSARY.md (modified)"])
                + "\n---\n\n" + entry10(ticket="DEMO-8", date="12-02-2026 08:00"))
        e = lt.entries(text, "docs/history/code-changes.md")
        self.assertEqual([x["id"] for x in e][-2:], ["DEMO-9|12-01-2026 14:05", "DEMO-8|12-02-2026 08:00"])
        self.assertEqual(e[-2]["docs"], "")  # nested bullets follow the field line
        self.assertEqual(e[-1]["docs"], "None")
        self.assertIsNone(e[0]["docs"])  # old nine-field entry
        self.assertEqual(e[-2]["polish"]["value"], "None")
        self.assertEqual(e[3]["kind"], "change")
        self.assertEqual(e[2]["kind"], "correction")  # old correction entries are still read


DI = "docs/retrospective/doc-issues.md"
DM = "docs/history/diff_mutations.md"


def issue(n, ticket):
    return ("- **ID:** DI-20261210-0900-%02d\n- **Date:** 12-10-2026 09:00\n- **Kind:** docs-issue\n"
            "- **Ticket:** %s\n- **Description:** Issue %d.\n\n---\n\n" % (n, ticket, n))


def record(ticket, nn):
    return ("## %s — Run diff-20261210T090000Z-0a1b2c3d — Record %s\n\n- Event: review-concluded\n"
            "- Final outcome: PASS\n\n---\n\n" % (ticket, nn))


class PendingLogs(Base):
    """`pending` and `commit-logs`: log-only commits on the ticket's branch, never pushed."""

    def repo(self, files=None):
        base = {DI: "# Documentation issues\n\n" + issue(1, "DEMO-1"), "src/app.py": "x = 1\n",
                ".gitignore": "docs/*_implement_handoff.md\n.code2b/\n"}
        base.update(files or {})
        r = self.make(base)
        r.commit_all()
        r.git("config", "user.name", "Fixture")
        r.git("config", "user.email", "fixture@example.invalid")
        remote = r.root.parent / (r.root.name + "-remote.git")
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True, capture_output=True)
        self.addCleanup(lambda: subprocess.run(["rm", "-rf", str(remote)]))
        r.git("remote", "add", "origin", str(remote))
        r.git("push", "-q", "-u", "origin", "main")
        r.git("checkout", "-q", "-b", "feature/demo-7")
        r.git("push", "-q", "-u", "origin", "feature/demo-7")
        r.remote = remote
        return r

    def append(self, r, rel, text):
        p = r.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text((p.read_text(encoding="utf-8") if p.exists() else "") + text, encoding="utf-8")

    def commit(self, r, *paths, ticket="DEMO-7", branch="feature/demo-7", message="DEMO-7: Log documentation issues"):
        return run("commit-logs", "--repo", str(r.root), "--ticket", ticket, "--branch", branch,
                   "--paths", *paths, "--message", message)

    def test_pending_reports_appends_edits_and_tickets(self):
        r = self.repo()
        self.append(r, DI, issue(2, "DEMO-7") + issue(3, "none") + issue(4, "DEMO-9: other"))
        self.append(r, DM, "# Diff-and-impact mutation history\n\n" + record("N/A", "01") + record("DEMO-7", "01"))
        code, out = run("pending", "--repo", str(r.root), "--ticket", "demo-7")
        self.assertEqual(code, 0, out)
        files = {f["path"]: f for f in out["files"]}
        self.assertEqual((files[DI]["state"], files[DM]["state"]), ("append", "new"))
        self.assertEqual([e["ticket"] for e in files[DI]["entries"]], ["DEMO-7", "NONE", "DEMO-9"])
        self.assertEqual(files[DI]["foreign"], ["DI-20261210-0900-04"])
        self.assertEqual([e["ticket"] for e in files[DM]["entries"]], ["N/A", "DEMO-7"])
        self.assertEqual(files[DM]["foreign"], [])
        self.assertEqual(files[CC]["state"], "absent")
        self.assertEqual(sorted(out["pending"]), sorted([DI, DM]))
        self.assertEqual(out["branch"], "feature/demo-7")
        # Rewriting an existing entry is an edit, not an append.
        (r.root / DI).write_text(r.read(DI).replace("Issue 1.", "Issue one."), encoding="utf-8")
        self.assertEqual({f["path"]: f["state"] for f in run("pending", "--repo", str(r.root))[1]["files"]}[DI],
                         "edited")

    def test_commit_takes_only_the_named_logs_and_never_pushes(self):
        r = self.repo()
        self.append(r, DI, issue(2, "DEMO-7") + issue(3, "none"))
        # Unrelated work, staged and unstaged, must survive untouched and stay out of the commit.
        (r.root / "notes.txt").write_text("staged\n", encoding="utf-8")
        r.git("add", "notes.txt")
        (r.root / "src/app.py").write_text("x = 2\n", encoding="utf-8")
        before = r.git("rev-parse", "HEAD").strip()
        code, out = self.commit(r, DI)
        self.assertEqual(code, 0, out)
        self.assertEqual(out["paths"], [DI])
        self.assertFalse(out["pushed"])
        self.assertEqual(r.git("rev-parse", "HEAD^").strip(), before)
        self.assertEqual(r.git("diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD").split(), [DI])
        self.assertEqual(r.git("log", "-1", "--format=%s").strip(), "DEMO-7: Log documentation issues")
        self.assertEqual(r.git("diff", "--cached", "--name-only").strip(), "notes.txt")
        self.assertEqual(r.git("diff", "--name-only").strip(), "src/app.py")
        remote_head = subprocess.run(["git", "-C", str(r.remote), "rev-parse", "feature/demo-7"],
                                     capture_output=True, text=True).stdout.strip()
        self.assertEqual(remote_head, before)
        # Nothing left: a second run is a skip, not a second commit.
        code, again = self.commit(r, DI)
        self.assertEqual((code, again["skipped"]), (0, True))
        self.assertEqual(r.git("rev-parse", "HEAD^").strip(), before)

    def test_a_new_log_file_is_added(self):
        r = self.repo()
        self.append(r, DM, "# Diff-and-impact mutation history\n\n" + record("DEMO-7", "01"))
        code, out = self.commit(r, DM, message="DEMO-7: Log mutation history (diff-20261210T090000Z-0a1b2c3d record 01)")
        self.assertEqual(code, 0, out)
        self.assertEqual(out["entries"][DM], [r.read(DM).splitlines()[2]])
        self.assertEqual(r.git("status", "--porcelain").strip(), "")

    def test_refusals_commit_nothing(self):
        r = self.repo()
        head = r.git("rev-parse", "HEAD").strip()
        self.append(r, DI, issue(2, "DEMO-9"))
        code, out = self.commit(r, DI)
        self.assertEqual(code, 2)
        self.assertIn("another ticket", out["problems"][0])
        (r.root / DI).write_text(r.read(DI).replace("Issue 1.", "Changed."), encoding="utf-8")
        code, out = self.commit(r, DI)
        self.assertEqual(code, 2)
        self.assertIn("not a pure append", out["problems"][0])
        r.git("checkout", "--", DI)
        code, out = self.commit(r, "src/app.py")
        self.assertEqual(code, 2)
        self.assertEqual(out["refused"], ["src/app.py"])
        # --ticket none accepts only entries that name no ticket.
        self.append(r, DI, issue(5, "DEMO-7"))
        code, out = self.commit(r, DI, ticket="none")
        self.assertEqual(code, 2)
        self.assertEqual(r.git("rev-parse", "HEAD").strip(), head)

    def test_ignored_log_is_refused(self):
        r = self.repo({".gitignore": "docs/history/\n"})
        self.append(r, DM, record("DEMO-7", "01"))
        code, out = self.commit(r, DM)
        self.assertEqual(code, 2)
        self.assertIn("git-ignored", out["problems"][0])

    def test_other_branch_and_detached_head_are_skipped(self):
        r = self.repo()
        self.append(r, DI, issue(2, "DEMO-7"))
        head = r.git("rev-parse", "HEAD").strip()
        code, out = self.commit(r, DI, branch="main")
        self.assertEqual((code, out["skipped"], out["pending"]), (0, True, [DI]))
        r.git("checkout", "-q", "--detach")
        code, out = self.commit(r, DI)
        self.assertEqual((code, out["reason"]), (0, "detached HEAD"))
        self.assertEqual(r.git("rev-parse", "HEAD").strip(), head)
        self.assertIn(DI, r.git("status", "--porcelain"))

    def test_union_merge_of_two_appends_keeps_both_entries_apart(self):
        # merge=union (setup Step 8b) drops the shared `---` between two appended entries.
        r = self.repo({".gitattributes": "docs/retrospective/doc-issues.md merge=union\n"})
        r.git("checkout", "-q", "main")
        r.git("checkout", "-q", "-b", "a")
        self.append(r, DI, issue(2, "DEMO-2"))
        r.git("commit", "-qam", "a")
        r.git("checkout", "-q", "main")
        r.git("checkout", "-q", "-b", "b")
        self.append(r, DI, issue(3, "DEMO-3"))
        r.git("commit", "-qam", "b")
        r.git("checkout", "-q", "main")
        r.git("merge", "-q", "--no-edit", "a")
        r.git("merge", "-q", "--no-edit", "b")
        text = r.read(DI)
        self.assertEqual([e["id"] for e in lt.entries(text, DI)],
                         ["DI-20261210-0900-01", "DI-20261210-0900-02", "DI-20261210-0900-03"])

    def test_git_operation_in_progress_is_refused(self):
        r = self.repo()
        self.append(r, DI, issue(2, "DEMO-7"))
        git_dir = Path(r.git("rev-parse", "--absolute-git-dir").strip())
        (git_dir / "MERGE_HEAD").write_text(r.git("rev-parse", "HEAD"), encoding="utf-8")
        code, out = self.commit(r, DI)
        self.assertEqual(code, 2)
        self.assertIn("MERGE_HEAD", out["error"])


if __name__ == "__main__":
    unittest.main()
