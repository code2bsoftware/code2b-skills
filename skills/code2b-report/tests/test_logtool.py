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


    def test_an_entry_file_is_identified_by_its_path(self):
        rel = "docs/history/code-changes/20261120-1000-DEMO-1-dana.md"
        e = lt.entries(split(CHANGES)[0], rel)
        self.assertEqual(len(e), 1)
        self.assertEqual((e[0]["id"], e[0]["path"], e[0]["key"]), (rel, rel, "DEMO-1|11-20-2026 10:00"))


def split(text):
    """The entries of a single-file log as entry-file texts (no heading, no separator)."""
    lines, segs = lt.parse(text)
    return ["\n".join(lines[s["entry"][0]:s["entry"][1]]) + "\n" for s in segs if s["entry"]]


CC = "docs/history/code-changes"
DI = "docs/retrospective/doc-issues"
HR = "docs/retrospective/human-review-comments"
DM = "docs/history/diff_mutations"
CC1 = CC + "/20261120-1000-DEMO-1-dana-reviewer.md"
CC2 = CC + "/20261122-0930-DEMO-2-dana-reviewer.md"
CC3 = CC + "/20261123-0800-DEMO-2-dana-reviewer-2.md"
DI1 = DI + "/20261120-1000-none-unassigned.md"
DI2 = DI + "/20261121-1100-none-unassigned.md"


def folder_files():
    c, i = split(CHANGES), split(ISSUES)
    return {CC1: c[0], CC2: c[1], CC3: c[2], DI1: i[0], DI2: i[1]}


class EntryNames(Base):
    def test_name_rule_and_collision_suffix(self):
        self.assertEqual(lt.entry_name("12-14-2026 11:30", "DEV-1112", "Zivan", set()), "20261214-1130-DEV-1112-zivan.md")
        self.assertEqual(lt.entry_name("2026-12-14T11:30Z", "N/A", "Dana  Reviewer!", set()),
                         "20261214-1130-none-dana-reviewer.md")
        self.assertEqual(lt.entry_name("12-14-2026 11:30", "none", "", set()), "20261214-1130-none-unassigned.md")
        taken = {"20261214-1130-DEV-7-dana-reviewer.md"}
        self.assertEqual(lt.entry_name("12-14-2026 11:30", "DEV-7", "Dana Reviewer", taken),
                         "20261214-1130-DEV-7-dana-reviewer-2.md")
        taken.add("20261214-1130-DEV-7-dana-reviewer-2.md")
        self.assertEqual(lt.entry_name("12-14-2026 11:30", "DEV-7", "Dana Reviewer", taken),
                         "20261214-1130-DEV-7-dana-reviewer-3.md")

    def test_entry_name_command_sees_the_folder(self):
        r = self.make({DI + "/20261214-1130-DEV-7-dana-reviewer.md": split(ISSUES)[0]})
        code, out = run("entry-name", "--repo", str(r.root), "--folder", DI, "--date", "12-14-2026 11:30",
                        "--ticket", "DEV-7", "--person", "Dana Reviewer")
        self.assertEqual(code, 0, out)
        self.assertEqual(out["path"], DI + "/20261214-1130-DEV-7-dana-reviewer-2.md")
        code, out = run("entry-name", "--repo", str(r.root), "--folder", "docs/other", "--date", "12-14-2026 11:30",
                        "--ticket", "DEV-7")
        self.assertEqual(code, 2)

    def test_folder_entries_are_read_in_name_order(self):
        r = self.make(folder_files())
        code, out = run("entries", "--repo", str(r.root), "--file", CC)
        self.assertEqual(code, 0, out)
        self.assertEqual([e["id"] for e in out["entries"]], [CC1, CC2, CC3])
        self.assertEqual(out["entries"][1]["polish"]["value"], "blocked")
        code, out = run("entries", "--repo", str(r.root), "--file", "docs/history/full_mutations")
        self.assertEqual((code, out["entries"]), (0, []))  # a missing folder means no entries


class PolishRecords(Base):
    def setUp(self):
        self.r = self.make(folder_files())
        self.items = {e["id"]: e for f in (CC, DI) for e in lt.folder_items(self.r.root, f)}

    def upd(self, entry, frm, to, reason=None):
        return {"file": entry, "entry": entry, "hash": self.items[entry]["hash"], "from": frm, "to": to, "reason": reason}

    def rem(self, entry):
        return {"file": entry, "entry": entry, "hash": self.items[entry]["hash"]}

    def test_start_marks_unfinished_after_nested_items(self):
        p = self.write_plan(self.r, plan("start", [self.upd(CC1, "None", "unfinished")], review=None))
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", p)
        self.assertEqual(code, 0, out)
        self.assertTrue(self.r.read(CC1).endswith("- **High-risk:** None\n- **Polish:** unfinished\n"))
        self.assertEqual(self.r.read(CC2), folder_files()[CC2])  # other entry file untouched

    def test_finalize_statuses_and_cleanup_keep_new_entries(self):
        new = DI + "/20261202-0900-none-unassigned.md"
        (self.r.root / new).write_text("- **ID:** DI-20261202-0900-01\n- **Date:** 12-02-2026 09:00\n- **Description:** New.\n",
                                       encoding="utf-8")
        data = plan("finalize", [self.upd(CC1, "None", "finished"),
                                 self.upd(CC2, "blocked", "half-done", "ADR approved; Redis TTL rule deferred")],
                    [self.rem(DI1)])
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 0, out)
        self.assertIn("- **Polish:** finished", self.r.read(CC1))
        cc2 = self.r.read(CC2)
        self.assertIn("- **Polish:** half-done -> ADR approved; Redis TTL rule deferred", cc2)
        self.assertNotIn("blocked -> waiting", cc2)
        self.assertNotIn("- **Polish:**", self.r.read(CC3))  # the correction entry gets no field
        self.assertFalse((self.r.root / DI1).exists())
        self.assertTrue((self.r.root / DI2).exists())
        self.assertTrue((self.r.root / new).exists())

    def test_removing_every_entry_keeps_nothing_but_the_folder_may_go(self):
        data = plan("finalize", removals=[self.rem(DI1), self.rem(DI2)])
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 0, out)
        self.assertEqual(lt.list_folder(self.r.root, DI), [])

    def test_changed_entry_refuses_and_writes_nothing_anywhere(self):
        data = plan("finalize", [self.upd(CC1, "None", "finished")], [self.rem(DI1)])
        (self.r.root / DI1).write_text(self.r.read(DI1).replace("No rule for date formats", "No rule for date or time formats"),
                                       encoding="utf-8")
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 2)
        self.assertIn("changed since it was captured", out["problems"][0])
        self.assertEqual(self.r.read(CC1), folder_files()[CC1])

    def test_refusals(self):
        bad = [
            plan("start", [self.upd(CC1, "None", "finished")], review=None),
            plan("stop", [self.upd(CC1, "None", "finished")], review=None),
            plan("finalize", [self.upd(CC1, "None", "blocked")]),  # reason missing
            plan("finalize", [self.upd(CC1, "None", "declined", "a -> b")]),
            plan("finalize", [self.upd(CC1, "None", "finished", "done")]),
            plan("finalize", [self.upd(CC1, "None", "finished")], review="fail"),
            plan("stop", removals=[self.rem(DI1)], review=None),
            plan("finalize", removals=[self.rem(CC1)]),
            plan("finalize", [dict(self.upd(CC1, "None", "finished"), file=DM + "/x.md", entry=DM + "/x.md")]),
            plan("finalize", [dict(self.upd(CC1, "None", "finished"), entry="DEMO-1|11-20-2026 10:00")]),
            plan("finalize", [dict(self.upd(CC1, "None", "finished"), file="docs/history/code-changes.md",
                                   entry="docs/history/code-changes.md")]),
            dict(plan("finalize"), caller="code2b-code-review"),
        ]
        for data in bad:
            code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
            self.assertEqual(code, 2, (data, out))
        self.assertEqual(self.r.read(CC1), folder_files()[CC1])

    def test_wrong_from_status_refuses(self):
        data = plan("finalize", [self.upd(CC2, "None", "finished")])
        code, out = run("apply-plan", "--repo", str(self.r.root), "--plan", self.write_plan(self.r, data))
        self.assertEqual(code, 2)
        self.assertIn("is blocked, not None", out["problems"][0])

    def test_verify_plan_against_a_revision(self):
        self.r.commit_all()
        data = plan("finalize", [self.upd(CC1, "None", "finished")], [self.rem(DI1)])
        p = self.write_plan(self.r, data)
        run("apply-plan", "--repo", str(self.r.root), "--plan", p)
        code, out = run("verify-plan", "--repo", str(self.r.root), "--plan", p, "--rev", "HEAD")
        self.assertTrue(out["ok"], out)
        # A new entry file written during the run is not polish's: listed, never part of the plan.
        new = DI + "/20261202-1200-none-unassigned.md"
        (self.r.root / new).write_text("- **ID:** DI-20261202-1200-01\n- **Description:** Written during the run.\n",
                                       encoding="utf-8")
        code, out = run("verify-plan", "--repo", str(self.r.root), "--plan", p, "--rev", "HEAD")
        self.assertTrue(out["ok"], out)
        self.assertEqual(out["other_new_entries"], [new])
        (self.r.root / CC1).write_text(self.r.read(CC1) + "- **Extra:** x\n", encoding="utf-8")
        code, out = run("verify-plan", "--repo", str(self.r.root), "--plan", p, "--rev", "HEAD")
        self.assertFalse(out["ok"])


COMMENT = "- **ID:** {id}\n- **Author:** Dana\n- **Ticket:** DEMO-1\n- **Date:** 11-20-2026 10:00\n- **Code:** a.py:1 @ 0123456789ab\n- **Summary:** {s}\n"
SINGLE_ATTRS = "".join("%s merge=union\n" % f for f in lt.SINGLE_FILES)


class Migration(Base):
    def test_legacy_files_are_split_into_entry_files(self):
        r = self.make({"docs/log/code-changes.md": CHANGES,
                       "docs/logs/comments.md": "# Review comments\n\n" + COMMENT.format(id="S1#c1", s="Rename x.") + "\n---\n\n",
                       "docs/log/diff_mutations.md": "# Diff-and-impact mutation history\n\n## DEMO-1 — Run diff-20261120T100000Z-0123abcd — Record 01\n\n- Timestamp: 2026-11-20T10:00Z\n"})
        code, out = run("layout", "--repo", str(r.root))
        self.assertTrue(out["migration_needed"])
        self.assertEqual(out["person_lookups"], ["DEMO-1", "DEMO-2"])
        code, out = run("migrate", "--repo", str(r.root))  # plan only
        self.assertTrue((r.root / "docs/log/code-changes.md").exists())
        people = r.root.parent / (r.root.name + "-people.json")
        people.write_text(json.dumps({"DEMO-1": "Dana Reviewer", "DEMO-2": None}), encoding="utf-8")
        self.addCleanup(people.unlink)
        code, out = run("migrate", "--repo", str(r.root), "--apply", "--people", str(people))
        self.assertEqual(code, 0, out)
        self.assertEqual(lt.list_folder(r.root, CC), [CC + "/20261120-1000-DEMO-1-dana-reviewer.md",
                                                      CC + "/20261122-0930-DEMO-2-unassigned.md",
                                                      CC + "/20261123-0800-DEMO-2-unassigned.md"])
        self.assertEqual("".join(r.read(p) for p in lt.list_folder(r.root, CC)), "".join(split(CHANGES)))
        self.assertEqual(r.read(HR + "/20261120-1000-DEMO-1-dana-reviewer.md"), COMMENT.format(id="S1#c1", s="Rename x."))
        self.assertEqual(lt.list_folder(r.root, DM), [DM + "/20261120-1000-DEMO-1-dana-reviewer.md"])
        self.assertFalse((r.root / "docs/log").exists())
        self.assertFalse((r.root / "docs/logs").exists())
        code, out = run("layout", "--repo", str(r.root))
        self.assertFalse(out["migration_needed"])

    def test_single_file_split_byte_for_byte_with_blame_fallback_and_gitattributes(self):
        no_date = "- **ID:** DI-OLD-01\n- **Kind:** docs-issue\n- **Description:**   trailing spaces kept   \n"
        doc_issues = ISSUES + "\n---\n\n" + no_date
        attrs = "*.png binary\n" + SINGLE_ATTRS + "*.sh text eol=lf\n"
        r = self.make({"docs/retrospective/doc-issues.md": doc_issues, "docs/history/code-changes.md": CHANGES,
                       ".gitattributes": attrs})
        r.commit_all()
        author = r.git("log", "-1", "--format=%ad", "--date=format:%Y%m%d-%H%M").strip()
        code, out = run("layout", "--repo", str(r.root))
        self.assertTrue(out["migration_needed"])
        self.assertEqual(len(out["gitattributes_union_lines"]), 5)
        planned = {p["entry"]: p for t in out["targets"] for p in t["planned"]}
        self.assertEqual(planned["DI-OLD-01"]["date_source"], "git blame")
        code, out = run("migrate", "--repo", str(r.root), "--apply")
        self.assertEqual(code, 0, out)
        files = lt.list_folder(r.root, DI)
        self.assertEqual(files, [DI1, DI2, DI + "/%s-none-unassigned.md" % author])
        self.assertEqual(r.read(files[2]), no_date)  # byte for byte
        self.assertEqual("".join(r.read(p) for p in files), "".join(split(doc_issues)))
        self.assertFalse((r.root / "docs/retrospective/doc-issues.md").exists())
        self.assertFalse((r.root / "docs/history/code-changes.md").exists())
        self.assertEqual(lt.list_folder(r.root, CC), [CC + "/20261120-1000-DEMO-1-unassigned.md",
                                                      CC + "/20261122-0930-DEMO-2-unassigned.md",
                                                      CC + "/20261123-0800-DEMO-2-unassigned.md"])
        self.assertEqual(r.read(".gitattributes"), "*.png binary\n*.sh text eol=lf\n")
        self.assertEqual(sorted(out["gitattributes_removed"]), sorted(SINGLE_ATTRS.splitlines()))
        self.assertFalse(run("layout", "--repo", str(r.root))[1]["migration_needed"])

    def test_gitattributes_with_only_the_union_lines_is_deleted(self):
        r = self.make({".gitattributes": SINGLE_ATTRS})
        self.assertTrue(run("layout", "--repo", str(r.root))[1]["migration_needed"])
        code, out = run("migrate", "--repo", str(r.root), "--apply")
        self.assertEqual(code, 0, out)
        self.assertFalse((r.root / ".gitattributes").exists())

    def test_entries_already_in_the_folder_are_not_duplicated(self):
        a, b, c = (COMMENT.format(id="S%d#c1" % i, s="Point %d." % i) for i in range(1, 4))
        r = self.make({"docs/logs/comments.md": "# Review comments\n\n" + "\n---\n\n".join([a, b]),
                       "docs/retrospective/human-review-comments.md": "# Human review comments\n\n" + "\n---\n\n".join([b, c]),
                       HR + "/20261120-1000-DEMO-1-dana.md": b})
        code, out = run("layout", "--repo", str(r.root))
        states = {l["path"]: l["state"] for l in out["targets"][3]["legacy"]}
        self.assertEqual(states, {"docs/logs/comments.md": "diverged",
                                  "docs/retrospective/human-review-comments.md": "diverged"})
        code, out = run("migrate", "--repo", str(r.root), "--apply")
        self.assertEqual(code, 0, out)
        ids = sorted(e["key"] for e in lt.folder_items(r.root, HR))
        self.assertEqual(ids, ["S1#c1", "S2#c1", "S3#c1"])
        self.assertEqual(r.read(HR + "/20261120-1000-DEMO-1-dana.md"), b)  # existing file untouched

    def test_conflicting_entry_blocks_that_folder_only(self):
        r = self.make({"docs/logs/comments.md": COMMENT.format(id="S1#c1", s="One."),
                       "docs/retrospective/human-review-comments.md": COMMENT.format(id="S1#c1", s="Other."),
                       "docs/log/code-changes.md": CHANGES, "docs/log/notes.txt": "keep me\n"})
        code, out = run("layout", "--repo", str(r.root))
        self.assertEqual(out["blocked"], [HR])
        self.assertEqual(out["unknown_legacy_files"], ["docs/log/notes.txt"])
        run("migrate", "--repo", str(r.root), "--apply")
        self.assertTrue((r.root / "docs/logs/comments.md").exists())
        self.assertTrue((r.root / "docs/retrospective/human-review-comments.md").exists())
        self.assertEqual(lt.list_folder(r.root, HR), [])
        self.assertEqual(len(lt.list_folder(r.root, CC)), 3)
        self.assertTrue((r.root / "docs/log/notes.txt").exists())  # unknown files are never deleted


def entry10(ticket="DEMO-9", date="12-01-2026 14:05", what="Added retry policy.", docs="None"):
    docs_lines = "- **Docs:** None\n" if docs == "None" else "- **Docs:**\n" + "".join("  - %s\n" % d for d in docs)
    return ("- **Who:** AI and Dana Reviewer\n- **What:** %s\n- **Ticket:** %s\n- **Date:** %s\n"
            "- **Problems:** none\n- **Code smells:** None\n- **Low-risk:**\n  - {1: Added the retry loop.}\n"
            "- **High-risk:** None\n%s- **Polish:** None\n") % (what, ticket, date, docs_lines)


def entry9(ticket="DEMO-9", date="11-30-2026 09:00"):
    return entry10(ticket, date).replace("- **Docs:** None\n", "")


E9 = CC + "/20261201-1405-DEMO-9-dana-reviewer.md"


class EntryHelpers(Base):
    def repo(self, extra=None, commit_extra=False, name=E9):
        """main holds the three entry files of CHANGES; the work branch may commit `extra` as entry file `name`;
        an uncommitted `extra` stays in the working copy."""
        c = split(CHANGES)
        r = self.make({CC1: c[0], CC2: c[1], CC3: c[2]})
        r.commit_all()
        r.git("checkout", "-q", "-b", "work")
        if extra is not None:
            (r.root / name).write_text(extra, encoding="utf-8")
            if commit_extra:
                r.git("add", "-A")
                r.git("commit", "-q", "-m", "entry")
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
        self.assertEqual(e["path"], E9)
        self.assertTrue(e["has_docs_field"] and e["committed"])
        self.assertFalse(e["on_default_branch"])

    def test_replace_an_uncommitted_entry_without_docs(self):
        out = self.decide(self.repo(entry9()))
        self.assertEqual(out["decision"], "replace")
        self.assertFalse(out["entries"][0]["committed"])

    def test_keep_legacy_for_a_committed_entry_without_docs(self):
        out = self.decide(self.repo(entry9(), commit_extra=True))
        self.assertEqual(out["decision"], "keep-legacy")

    def test_refuse_merged_when_the_entry_file_is_on_the_default_branch(self):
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
        r = self.make({E9: entry10()})  # not a git repository
        out = self.decide(r)
        self.assertEqual((out["decision"], out["on_default_branch"], out["default_branch"]), ("ask", None, None))

    def test_other_tickets_do_not_count_and_corrections_are_ignored(self):
        out = self.decide(self.repo(), "DEMO-3")
        self.assertEqual(out["decision"], "append")


class WriteEntry(EntryHelpers):
    def write(self, r, text, ticket="DEMO-9", *extra):
        return run("write-entry", "--repo", str(r.root), "--ticket", ticket, "--file", self.entry_file(r, text),
                   "--person", "Dana Reviewer", *extra)

    def test_create_a_new_entry_file_and_is_idempotent(self):
        r = self.repo()
        before = {p: r.read(p) for p in lt.list_folder(r.root, CC)}
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"], out["path"]), (0, "created", E9), out)
        self.assertEqual(r.read(E9), entry10())
        self.assertEqual({p: r.read(p) for p in before}, before)  # every other entry file untouched
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"]), (0, "present"))
        self.assertEqual(len(lt.list_folder(r.root, CC)), 4)

    def test_a_taken_name_gets_a_suffix(self):
        r = self.repo(entry10(ticket="DEMO-8"), commit_extra=True)  # occupies E9's name with another ticket
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["path"]), (0, E9.replace(".md", "-2.md")), out)

    def test_replace_rewrites_the_same_file(self):
        r = self.repo(entry10(), commit_extra=True)
        fresh = entry10(date="12-03-2026 10:30", what="Added retry policy and tests.", docs=["docs/GLOSSARY.md (modified)"])
        code, out = self.write(r, fresh)
        self.assertEqual((code, out["status"], out["path"]), (0, "replaced", E9), out)
        self.assertEqual(r.read(E9), fresh)
        self.assertEqual(len(lt.list_folder(r.root, CC)), 4)

    def test_refusals_write_nothing(self):
        merged = self.repo()
        legacy = self.repo(entry9(), commit_extra=True)
        for r, ticket, text in ((merged, "DEMO-1", entry10("DEMO-1", "12-01-2026 14:05")), (legacy, "DEMO-9", entry10())):
            before = {p: r.read(p) for p in lt.list_folder(r.root, CC)}
            code, out = self.write(r, text, ticket)
            self.assertEqual(code, 2, out)
            self.assertEqual({p: r.read(p) for p in lt.list_folder(r.root, CC)}, before)

    def test_refuses_unsound_entry_files(self):
        r = self.repo()
        bad = [entry9(), entry10(ticket="DEMO-7"), entry10() + "\n---\n\n" + entry10(date="12-02-2026 10:00"),
               "- **Correction of:** DEMO-9 High-risk {1}\n- **Reference:** a.py::f (modified)\n"]
        for text in bad:
            code, out = self.write(r, text)
            self.assertEqual(code, 2, (text, out))
        self.assertEqual(len(lt.list_folder(r.root, CC)), 3)

    def test_creates_the_folder_when_missing(self):
        r = self.make({"README.md": "x\n"})
        code, out = self.write(r, entry10())
        self.assertEqual((code, out["status"]), (0, "created"), out)
        self.assertEqual(r.read(E9), entry10())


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


def issue(n, ticket):
    return ("- **ID:** DI-20261210-0900-%02d\n- **Date:** 12-10-2026 09:00\n- **Kind:** docs-issue\n"
            "- **Ticket:** %s\n- **Description:** Issue %d.\n" % (n, ticket, n))


def issue_path(n, ticket):
    return "%s/20261210-09%02d-%s-dana.md" % (DI, n, lt.ticket_token(ticket))


def record(ticket, nn):
    return ("## %s — Run diff-20261210T090000Z-0a1b2c3d — Record %s\n\n- Event: review-concluded\n"
            "- Final outcome: PASS\n" % (ticket, nn))


def record_path(ticket, nn):
    return "%s/20261210-09%s-%s-dana.md" % (DM, nn, lt.ticket_token(ticket))


class PendingLogs(Base):
    """`pending` and `commit-logs`: log-only commits of new entry files on the ticket's branch, never pushed."""

    def repo(self, files=None):
        base = {issue_path(1, "DEMO-1"): issue(1, "DEMO-1"), "src/app.py": "x = 1\n",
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

    def put(self, r, rel, text):
        p = r.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        return rel

    def commit(self, r, *paths, ticket="DEMO-7", branch="feature/demo-7", message="DEMO-7: Log documentation issues"):
        return run("commit-logs", "--repo", str(r.root), "--ticket", ticket, "--branch", branch,
                   "--paths", *paths, "--message", message)

    def test_pending_reports_new_edited_and_tickets(self):
        r = self.repo()
        for n, t in ((2, "DEMO-7"), (3, "none"), (4, "DEMO-9: other")):
            self.put(r, issue_path(n, t), issue(n, t))
        self.put(r, record_path("N/A", "01"), record("N/A", "01"))
        self.put(r, record_path("DEMO-7", "02"), record("DEMO-7", "02"))
        code, out = run("pending", "--repo", str(r.root), "--ticket", "demo-7")
        self.assertEqual(code, 0, out)
        logs = {f["path"]: f for f in out["logs"]}
        self.assertEqual((logs[DI]["state"], logs[DM]["state"]), ("new", "new"))
        self.assertEqual([e["ticket"] for e in logs[DI]["entries"]], ["DEMO-7", "NONE", "DEMO-9"])
        self.assertEqual(logs[DI]["foreign"], [issue_path(4, "DEMO-9")])
        self.assertEqual([e["ticket"] for e in logs[DM]["entries"]], ["N/A", "DEMO-7"])
        self.assertEqual(logs[DM]["foreign"], [])
        self.assertEqual(logs[CC]["state"], "absent")
        self.assertEqual(len(out["pending"]), 5)
        self.assertEqual(out["branch"], "feature/demo-7")
        # Changing an existing entry file is an edit, not an append.
        self.put(r, issue_path(1, "DEMO-1"), issue(1, "DEMO-1").replace("Issue 1.", "Issue one."))
        logs = {f["path"]: f for f in run("pending", "--repo", str(r.root))[1]["logs"]}
        self.assertEqual((logs[DI]["state"], logs[DI]["edited"]), ("edited", [issue_path(1, "DEMO-1")]))

    def test_commit_takes_only_the_named_entry_files_and_never_pushes(self):
        r = self.repo()
        a = self.put(r, issue_path(2, "DEMO-7"), issue(2, "DEMO-7"))
        b = self.put(r, issue_path(3, "none"), issue(3, "none"))
        other = self.put(r, issue_path(4, "DEMO-7"), issue(4, "DEMO-7"))  # not named: stays out
        (r.root / "notes.txt").write_text("staged\n", encoding="utf-8")
        r.git("add", "notes.txt")
        (r.root / "src/app.py").write_text("x = 2\n", encoding="utf-8")
        before = r.git("rev-parse", "HEAD").strip()
        code, out = self.commit(r, a, b)
        self.assertEqual(code, 0, out)
        self.assertEqual(out["paths"], [a, b])
        self.assertFalse(out["pushed"])
        self.assertEqual(r.git("rev-parse", "HEAD^").strip(), before)
        self.assertEqual(sorted(r.git("diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD").split()), sorted([a, b]))
        self.assertEqual(r.git("log", "-1", "--format=%s").strip(), "DEMO-7: Log documentation issues")
        self.assertEqual(r.git("diff", "--cached", "--name-only").strip(), "notes.txt")
        self.assertEqual(r.git("diff", "--name-only").strip(), "src/app.py")
        self.assertIn(other, r.git("status", "--porcelain", "--untracked-files=all"))
        remote_head = subprocess.run(["git", "-C", str(r.remote), "rev-parse", "feature/demo-7"],
                                     capture_output=True, text=True).stdout.strip()
        self.assertEqual(remote_head, before)
        code, again = self.commit(r, a, b)  # nothing new: a skip, not a second commit
        self.assertEqual((code, again["skipped"]), (0, True))

    def test_a_folder_path_commits_its_new_entry_files(self):
        r = self.repo()
        rel = self.put(r, record_path("DEMO-7", "01"), record("DEMO-7", "01"))
        code, out = self.commit(r, DM, message="DEMO-7: Log mutation history (diff-20261210T090000Z-0a1b2c3d record 01)")
        self.assertEqual(code, 0, out)
        self.assertEqual(out["paths"], [rel])
        self.assertEqual(r.git("status", "--porcelain").strip(), "")

    def test_refusals_commit_nothing(self):
        r = self.repo()
        head = r.git("rev-parse", "HEAD").strip()
        foreign = self.put(r, issue_path(2, "DEMO-9"), issue(2, "DEMO-9"))
        code, out = self.commit(r, foreign)
        self.assertEqual(code, 2)
        self.assertIn("another ticket", out["problems"][0])
        (r.root / foreign).unlink()
        old = issue_path(1, "DEMO-1")
        self.put(r, old, issue(1, "DEMO-1").replace("Issue 1.", "Changed."))
        code, out = self.commit(r, old)
        self.assertEqual(code, 2)
        self.assertIn("edited, not a new entry file", out["problems"][0])
        r.git("checkout", "--", old)
        (r.root / old).unlink()
        code, out = self.commit(r, DI)
        self.assertEqual(code, 2)
        self.assertIn("deleted, not a new entry file", out["problems"][0])
        r.git("checkout", "--", old)
        code, out = self.commit(r, "src/app.py")
        self.assertEqual(code, 2)
        self.assertEqual(out["refused"], ["src/app.py"])
        code, out = self.commit(r, "docs/retrospective/doc-issues.md")  # the old single file is not a log any more
        self.assertEqual(code, 2)
        mine = self.put(r, issue_path(5, "DEMO-7"), issue(5, "DEMO-7"))
        code, out = self.commit(r, mine, ticket="none")  # --ticket none accepts only entries that name no ticket
        self.assertEqual(code, 2)
        self.assertEqual(r.git("rev-parse", "HEAD").strip(), head)

    def test_ignored_entry_file_is_refused(self):
        r = self.repo({".gitignore": "docs/history/\n"})
        rel = self.put(r, record_path("DEMO-7", "01"), record("DEMO-7", "01"))
        code, out = self.commit(r, rel)
        self.assertEqual(code, 2)
        self.assertIn("git-ignored", out["problems"][0])

    def test_other_branch_and_detached_head_are_skipped(self):
        r = self.repo()
        rel = self.put(r, issue_path(2, "DEMO-7"), issue(2, "DEMO-7"))
        head = r.git("rev-parse", "HEAD").strip()
        code, out = self.commit(r, rel, branch="main")
        self.assertEqual((code, out["skipped"], out["pending"]), (0, True, [rel]))
        r.git("checkout", "-q", "--detach")
        code, out = self.commit(r, rel)
        self.assertEqual((code, out["reason"]), (0, "detached HEAD"))
        self.assertEqual(r.git("rev-parse", "HEAD").strip(), head)

    def test_git_operation_in_progress_is_refused(self):
        r = self.repo()
        rel = self.put(r, issue_path(2, "DEMO-7"), issue(2, "DEMO-7"))
        git_dir = Path(r.git("rev-parse", "--absolute-git-dir").strip())
        (git_dir / "MERGE_HEAD").write_text(r.git("rev-parse", "HEAD"), encoding="utf-8")
        code, out = self.commit(r, rel)
        self.assertEqual(code, 2)
        self.assertIn("MERGE_HEAD", out["error"])


class Merges(Base):
    """One file per entry: merges, including squash merges, never conflict on new entries and never bring
    back an entry polish removed or a Polish line it replaced."""

    def repo(self):
        r = self.make(folder_files())
        r.commit_all()
        return r

    def branch_with(self, r, name, rel, text):
        r.git("checkout", "-q", "main")
        r.git("checkout", "-q", "-b", name)
        p = r.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
        r.git("add", "-A")
        r.git("commit", "-q", "-m", name)

    def test_two_branches_add_entries_and_squash_merge_without_conflict(self):
        r = self.repo()
        a, b = issue_path(2, "DEMO-2"), issue_path(3, "DEMO-3")
        self.branch_with(r, "a", a, issue(2, "DEMO-2"))
        self.branch_with(r, "b", b, issue(3, "DEMO-3"))
        r.git("checkout", "-q", "main")
        r.git("merge", "-q", "--squash", "a")
        r.git("commit", "-q", "-m", "squash a")
        r.git("merge", "-q", "--squash", "b")  # raises on a conflict
        r.git("commit", "-q", "-m", "squash b")
        self.assertEqual(lt.list_folder(r.root, DI), sorted([DI1, DI2, a, b]))
        self.assertEqual(r.read(b), issue(3, "DEMO-3"))

    def test_an_entry_polish_deleted_stays_deleted(self):
        r = self.repo()
        b = issue_path(3, "DEMO-3")
        self.branch_with(r, "add", b, issue(3, "DEMO-3"))
        r.git("checkout", "-q", "main")
        r.git("checkout", "-q", "-b", "polish")
        r.git("rm", "-q", DI1)
        r.git("commit", "-q", "-m", "lead-dev polished")
        r.git("checkout", "-q", "main")
        r.git("merge", "-q", "--no-edit", "polish")
        r.git("merge", "-q", "--no-edit", "add")
        self.assertFalse((r.root / DI1).exists())
        self.assertTrue((r.root / b).exists())

    def test_a_changed_polish_line_is_not_duplicated(self):
        r = self.repo()
        b = issue_path(3, "DEMO-3")
        self.branch_with(r, "add", b, issue(3, "DEMO-3"))
        r.git("checkout", "-q", "main")
        r.git("checkout", "-q", "-b", "polish")
        (r.root / CC2).write_text(r.read(CC2).replace("- **Polish:** blocked -> waiting for the Redis ADR decision",
                                                      "- **Polish:** finished"), encoding="utf-8")
        r.git("commit", "-q", "-am", "lead-dev polished")
        r.git("checkout", "-q", "main")
        r.git("merge", "-q", "--squash", "add")
        r.git("commit", "-q", "-m", "squash add")
        r.git("merge", "-q", "--no-edit", "polish")
        self.assertEqual(r.read(CC2).count("- **Polish:**"), 1)
        self.assertEqual(lt.folder_items(r.root, CC)[1]["polish"]["value"], "finished")


if __name__ == "__main__":
    unittest.main()
