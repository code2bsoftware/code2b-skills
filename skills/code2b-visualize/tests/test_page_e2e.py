"""Headless-browser test of the review page. Skipped when Node or Chromium is missing.

Run: python3 -I -m unittest discover -s tests -p 'test_page*.py'
"""
import json
import os
import shutil
import subprocess
import unittest
from pathlib import Path

import test_c2bviz as T

CHROME = next((shutil.which(b) for b in ("chromium-browser", "chromium", "google-chrome") if shutil.which(b)), None)
NODE = shutil.which("node")


def drive(test, srv, phase, args=None):
    url = "http://127.0.0.1:%d/#t=tok123" % srv.port
    p = subprocess.run([NODE, str(Path(__file__).with_name("page_e2e.mjs")), CHROME, url, phase, json.dumps(args or {})],
                       capture_output=True, text=True, timeout=120)
    test.assertEqual(p.returncode, 0, p.stderr)
    return json.loads(p.stdout.strip().splitlines()[-1])


@unittest.skipUnless(CHROME and NODE, "needs node and chromium")
class PageInBrowser(T.Base):
    handoff = True
    report_append = T.Processing.report_append
    changes_append = T.Processing.changes_append

    def drive(self, srv, phase, args=None):
        return drive(self, srv, phase, args)

    def test_review_flow_in_browser(self):
        hf = self.fx.repo / "docs/demo-401_implement_handoff.md"
        hf.write_text(hf.read_text().replace("  - {3: Validated negative percentages (elevated).}\n", ""))
        self.fx.write({"src/shop/limits.py": 'MIN_ORDER_CENTS = 100\nMAX_DISCOUNT_CENTS = 5000\nLABEL = "<b>bold</b>"\n'})
        T.sh(self.fx.repo, "git", "commit", "-qam", "label")
        T.sh(self.fx.repo, "git", "push", "-q")
        self.fx.head = T.sh(self.fx.repo, "git", "rev-parse", "HEAD")
        sdir, srv, review, out = self.ready()
        disc = self.file_id(review, "src/shop/discount.py")
        # The discount file starts collapsed, so a node click must open and fill it.
        self.put(srv, expanded={"file:" + disc: {"v": False, "ts": "2026-12-01T10:00:00Z"}})
        r = self.drive(srv, "review", {"discount": disc, "legacy": self.file_id(review, "src/shop/legacy.py")})
        self.assertEqual(r["gateInitial"], "Elevated sections opened: 0 of 2")
        self.assertTrue(r["approveDisabledInitially"])
        self.assertFalse(r["approveInHeader"])
        self.assertTrue(r["approveAfterFiles"])
        self.assertEqual(r["reasonsInitial"], ["H1: open this elevated section", "H2: open this elevated section"])
        self.assertEqual(r["goApproveText"], "Go to Approve")
        self.assertIn("ADDED", r["diagramNodes"])
        self.assertIn("REMOVED", r["diagramNodes"])
        self.assertEqual(r["injectedElements"], 0)
        self.assertTrue(r["markupShownAsText"])
        self.assertEqual(r["commentButtonsOnDeletedOrContext"], 0)
        # Click-to-code: a changed node opens its collapsed file, scrolls and frames the span.
        self.assertTrue(r["discountClosedInitially"])
        self.assertTrue(r["changedOpened"])
        self.assertEqual(r["changedFramedNew"], [4, 5, 6, 7, 8])
        self.assertEqual(r["changedFramedOutside"], 0)
        self.assertTrue(r["changedInView"])
        self.assertEqual(r["beforeFramedOld"], [4, 5, 6])
        self.assertGreater(r["removedFramedDel"], 0)
        self.assertEqual(r["frameAfterDiffClick"], 0)
        # An unchanged neighbor scrolls to its file, no frame; a file outside the diff gets a note.
        self.assertEqual(r["neighborFrames"], 0)
        self.assertTrue(r["neighborFileInView"])
        self.assertEqual(r["neighborNote"], "")
        self.assertEqual(r["outsideNote"], "README: not changed in this ticket.")
        self.assertEqual(r["outsideNoteLive"], "polite")
        self.assertEqual(r["outsideFrames"], 0)
        self.assertGreater(r["h1CodeRows"], 0)
        self.assertEqual(r["gateAfterH1"], "Elevated sections opened: 1 of 2")
        self.assertTrue(r["approveDisabledAfterH1"])
        self.assertEqual(r["reasonsAfterH1"], ["H2: open this elevated section"])
        self.assertEqual(r["selectedRows"], 2)
        self.assertIn("Check the cap", r["restoredComment"])
        self.assertIn("–", r["restoredRef"])
        self.assertEqual((r["restoredOpened"], r["restoredBlockOpen"]), ("opened", True))
        self.assertGreater(r["restoredScrollY"], 400)
        self.assertEqual(r["commentInjected"], 0)
        self.assertGreater(r["h2OldSideRows"], 0)
        self.assertEqual(r["reasonsWhenEnabled"], 0)
        self.assertEqual(r["goApproveFocus"], "approve")
        self.assertTrue(r["approveInView"])
        # The result screen replaces the review. No messaging socket in tests: not notified, event kept.
        res = r["resultAfterApprove"]
        self.assertTrue(res["visible"] and res["mainHidden"], res)
        self.assertEqual((res["state"], res["heading"]), ("not-notified", "Not notified"))
        self.assertTrue(res["detail"].startswith("Approved and saved, but Claude Code was not notified"), res)
        self.assertTrue(r["showResultHiddenOnResult"])
        self.assertEqual(r["backToReview"], {"mainVisible": True, "resultHidden": True, "showResult": True, "goApprove": False})
        self.assertEqual(r["commentButtonsVisibleAfterSubmit"], 0)
        self.assertTrue(r["stillOnReviewAfterPoll"])
        self.assertEqual(r["narrowColumns"], 1)
        self.assertTrue(r["showResultAgain"]["visible"])
        events = [p for p in (sdir / "events").glob("*.json") if p.name.count(".") == 1]
        self.assertEqual(len(events), 1)  # double click made one submission
        ev = json.loads(events[0].read_text())
        sid = ev["submission_id"]
        self.assertEqual(ev["comments"][0]["end"] - ev["comments"][0]["start"], 1)
        # Coordinator side: Processing with its step, then a failure with its message, then Ready to merge.
        T.run("event", "claim", "--session", sdir, "--id", sid)
        res = self.drive(srv, "result")["result"]
        self.assertEqual((res["state"], res["heading"], res["step"]), ("processing", "Processing", "Current step: summarizing comments"))
        T.run("event", "fail", "--session", sdir, "--id", sid, "--detail", "push rejected by the remote")
        res = self.drive(srv, "result")["result"]
        self.assertEqual((res["state"], res["detail"]), ("failed", "push rejected by the remote"))
        self.assertEqual(res["step"], "Your 1 comment is kept; Claude Code will resolve this with you.")
        T.run("event", "claim", "--session", sdir, "--id", sid)
        sums = sdir.parent / "s.json"
        sums.write_text(json.dumps({"%s#c1" % sid: "Asks to double-check the cap value."}))
        T.run("event", "summaries", "--session", sdir, "--id", sid, "--file", sums)
        self.report_append(sdir, sid)
        self.assertEqual(T.run("event", "publish", "--session", sdir, "--id", sid)[0], 0)
        self.assertEqual(T.run("event", "done", "--session", sdir, "--id", sid)[0], 0)
        self.assertEqual(self.drive(srv, "ready")["status"], "Ready to merge")


@unittest.skipUnless(CHROME and NODE, "needs node and chromium")
class PolishPageInBrowser(unittest.TestCase):
    # Borrows the polish fixture without running the polish tests a second time.
    setUp, snapshot, passed, build, serve = (T.PolishMode.setUp, T.PolishMode.snapshot, T.PolishMode.passed,
                                             T.PolishMode.build, T.PolishMode.serve)

    def test_polish_result_never_says_ready_to_merge(self):
        self.passed()
        sdir, srv, review = self.serve()
        sid = srv.req("POST", "/api/approve", {})[1]["submission_id"]
        T.run("event", "claim", "--session", sdir, "--id", sid)
        res = drive(self, srv, "result")["result"]
        self.assertEqual((res["state"], res["heading"]), ("processing", "Processing"))
        self.assertIn("going through your comments with you in the chat", res["detail"])
        self.assertEqual(T.run("event", "done", "--session", sdir, "--id", sid)[0], 0)
        res = drive(self, srv, "result")["result"]
        self.assertEqual((res["state"], res["heading"]), ("finished", "Visual review finished"))
        self.assertNotIn("Ready to merge", json.dumps(res))


if __name__ == "__main__":
    unittest.main()
