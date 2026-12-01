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


@unittest.skipUnless(CHROME and NODE, "needs node and chromium")
class PageInBrowser(T.Base):
    handoff = True
    report_append = T.Processing.report_append

    def drive(self, srv, phase):
        url = "http://127.0.0.1:%d/#t=tok123" % srv.port
        p = subprocess.run([NODE, str(Path(__file__).with_name("page_e2e.mjs")), CHROME, url, phase],
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout.strip().splitlines()[-1])

    def test_review_flow_in_browser(self):
        hf = self.fx.repo / "docs/demo-401_implement_handoff.md"
        hf.write_text(hf.read_text().replace("  - {3: Validated negative percentages (elevated).}\n", ""))
        self.fx.write({"src/shop/limits.py": 'MIN_ORDER_CENTS = 100\nMAX_DISCOUNT_CENTS = 5000\nLABEL = "<b>bold</b>"\n'})
        T.sh(self.fx.repo, "git", "commit", "-qam", "label")
        T.sh(self.fx.repo, "git", "push", "-q")
        self.fx.head = T.sh(self.fx.repo, "git", "rev-parse", "HEAD")
        sdir, srv, review, out = self.ready()
        r = self.drive(srv, "review")
        self.assertEqual(r["gateInitial"], "Elevated sections opened: 0 of 2")
        self.assertTrue(r["approveDisabledInitially"])
        self.assertIn("ADDED", r["diagramNodes"])
        self.assertIn("REMOVED", r["diagramNodes"])
        self.assertEqual(r["injectedElements"], 0)
        self.assertTrue(r["markupShownAsText"])
        self.assertEqual(r["commentButtonsOnDeletedOrContext"], 0)
        self.assertGreater(r["h1CodeRows"], 0)
        self.assertEqual(r["gateAfterH1"], "Elevated sections opened: 1 of 2")
        self.assertTrue(r["approveDisabledAfterH1"])
        self.assertEqual(r["selectedRows"], 2)
        self.assertIn("Check the cap", r["restoredComment"])
        self.assertIn("–", r["restoredRef"])
        self.assertEqual((r["restoredOpened"], r["restoredBlockOpen"]), ("opened", True))
        self.assertGreater(r["restoredScrollY"], 400)
        self.assertEqual(r["commentInjected"], 0)
        self.assertGreater(r["h2OldSideRows"], 0)
        self.assertTrue(r["statusAfterApprove"].startswith("Approved (1 comment)"), r["statusAfterApprove"])
        self.assertEqual(r["commentButtonsVisibleAfterSubmit"], 0)
        self.assertEqual(r["narrowColumns"], 1)
        events = [p for p in (sdir / "events").glob("*.json") if p.name.count(".") == 1]
        self.assertEqual(len(events), 1)  # double click made one submission
        ev = json.loads(events[0].read_text())
        sid = ev["submission_id"]
        self.assertEqual(ev["comments"][0]["end"] - ev["comments"][0]["start"], 1)
        # Coordinator side, then the page shows the exact final status.
        T.run("event", "claim", "--session", sdir, "--id", sid)
        sums = sdir.parent / "s.json"
        sums.write_text(json.dumps({"%s#c1" % sid: "Asks to double-check the cap value."}))
        T.run("event", "summaries", "--session", sdir, "--id", sid, "--file", sums)
        self.report_append(sdir, sid)
        self.assertEqual(T.run("event", "publish", "--session", sdir, "--id", sid)[0], 0)
        self.assertEqual(T.run("event", "done", "--session", sdir, "--id", sid)[0], 0)
        self.assertEqual(self.drive(srv, "ready")["status"], "Ready to merge")


if __name__ == "__main__":
    unittest.main()
