"""Tests for prwatch.py. Run: python3 skills/code2b-code-review/scripts/test_prwatch.py"""

import errno
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest import mock

try:
    import fcntl
except ImportError:  # Windows: the simulations below are skipped, the native lock test runs
    fcntl = None

SCRIPT = Path(__file__).with_name("prwatch.py")
H, OTHER, OLD = "a" * 40, "b" * 40, "c" * 40
BRANCH = "alex/dev-1-x"
PR = {"number": 7, "url": "https://github.com/o/r/pull/7"}

# Stand-in for git and gh. answers.json maps the start of a command line to a list
# of [exit code, stdout, stderr]; each call uses the next one, the last one repeats.
FAKE = """#!{python}
import json, os, sys
folder = os.path.dirname(os.path.abspath(__file__))
line = " ".join([os.path.basename(sys.argv[0])] + sys.argv[1:])
answers = json.load(open(folder + "/answers.json"))
with open(folder + "/calls.log", "a") as log:
    log.write(line + "\\n")
for start in sorted(answers, key=len, reverse=True):
    if line.startswith(start):
        used = sum(c.startswith(start) for c in open(folder + "/calls.log").read().splitlines())
        code, out, err = answers[start][min(used, len(answers[start])) - 1]
        sys.stdout.write(out); sys.stderr.write(err); sys.exit(code)
sys.stderr.write("no answer for: " + line); sys.exit(99)
"""


def ok(out=""):
    return [0, out if isinstance(out, str) else json.dumps(out), ""]


def remote(sha):
    return ok(f"{sha}\trefs/heads/{BRANCH}\n" if sha else "")


def check(conclusion, status="completed", **extra):
    return ok({"check_runs": [{"id": 1, "name": "CodeRabbit", "status": status, "conclusion": conclusion,
                               "started_at": "2026-12-26T10:00:00Z", "html_url": "https://check",
                               "output": {"title": f"title {conclusion}"}, **extra}]})


class PrWatch(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name, "repo")
        self.bin = Path(tmp.name, "bin")
        self.root.mkdir()
        self.bin.mkdir()
        for name in ("git", "gh"):
            path = self.bin / name
            path.write_text(FAKE.format(python=sys.executable))
            path.chmod(0o755)
        self.answers = {
            "git rev-parse --show-toplevel": [ok(f"{self.root}\n")],
            "git remote get-url origin": [ok("https://github.com/o/r\n")],
            "git fetch": [ok()],
            "gh auth token": [ok("token\n")],
            "gh pr view 7": [ok({"headRefOid": H, "headRefName": BRANCH, "url": PR["url"]})],
        }
        self.state_file = self.root / ".code2b/review/DEV-1-pr.json"

    def start(self, *args):
        (self.bin / "answers.json").write_text(json.dumps(self.answers))
        return subprocess.Popen([sys.executable, "-I", SCRIPT, *args], cwd=self.root, text=True,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                env={**os.environ, "PATH": str(self.bin)})

    def call(self, *args, code=0):
        p = self.start(*args)
        out, err = p.communicate(timeout=30)
        self.assertEqual(p.returncode, code, out + err)
        return json.loads(out)

    def push(self, timeout="0.3", **kw):
        return self.call("push", "--ticket", "DEV-1", "--branch", BRANCH, "--head", H,
                         "--timeout", timeout, "--interval", "0.01", **kw)

    def pr(self, **kw):
        return self.call("pr", "--ticket", "DEV-1", "--branch", BRANCH, "--timeout", "0.3",
                         "--interval", "0.01", **kw)

    def coderabbit(self, **kw):
        return self.call("coderabbit", "--ticket", "DEV-1", "--pr", "7", "--head", H, "--timeout", "0.3",
                         "--interval", "0.01", **kw)

    def state(self):
        return json.loads(self.state_file.read_text())

    # push

    def test_push_waits_until_the_head_is_on_the_remote(self):
        self.answers["git ls-remote"] = [remote(None), remote(None), remote(H)]
        self.assertEqual(self.push("10"), {"outcome": "pushed", "ticket": "DEV-1", "branch": BRANCH, "head": H})
        state = self.state()
        self.assertEqual((state["last_command"], state["last_outcome"], state["head"]), ("push", "pushed", H))

    def test_push_moved_tells_log_commits_from_others(self):
        self.answers["git ls-remote"] = [remote(OTHER)]
        self.answers["git merge-base"] = [ok()]
        for names, log_only in (("docs/history/code-changes/a.md\0docs/retrospective/b.md\0", True),
                                ("docs/history/a.md\0src/a.py\0", False)):
            self.answers["git log"] = [ok(names)]
            out = self.push()
            self.assertEqual((out["outcome"], out["remote_head"], out["log_only"]), ("moved", OTHER, log_only))
            self.assertEqual((self.state()["log_only"], self.state()["remote_head"]), (log_only, OTHER))
        self.assertIn("--no-renames", (self.bin / "calls.log").read_text())
        self.answers["git ls-remote"] = [remote(H)]
        self.push()
        self.assertFalse({"log_only", "remote_head"} & self.state().keys())

    def test_push_old_remote_head_keeps_waiting_and_a_changed_one_diverged(self):
        self.answers["git merge-base"] = [[1, "", ""]]
        self.answers["git ls-remote"] = [remote(OLD)]
        self.assertEqual(self.push()["outcome"], "timeout")
        self.assertEqual(self.state()["last_outcome"], "timeout")
        (self.bin / "calls.log").unlink()
        self.answers["git ls-remote"] = [remote(OLD), remote(OTHER)]
        out = self.push("10")
        self.assertEqual((out["outcome"], out["remote_head"]), ("diverged", OTHER))

    def test_network_error_is_retried(self):
        self.answers["git ls-remote"] = [[128, "", "could not resolve host"], remote(H)]
        self.assertEqual(self.push("10")["outcome"], "pushed")
        (self.bin / "calls.log").unlink()
        self.answers["git ls-remote"] = [[128, "", "could not resolve host"]]
        out = self.push()
        self.assertEqual(out["outcome"], "timeout")
        self.assertIn("could not resolve host", out["last_error"])

    # pr

    def test_pr_open_removes_the_prbot_record(self):
        self.call("prbot", "--ticket", "DEV-1", "--result", "sent", "--message", "https://slack/1")
        found = {**PR, "headRefOid": H, "baseRefName": "main"}
        self.answers["gh pr list"] = [ok([]), ok([found])]
        out = self.pr()
        self.assertEqual((out["outcome"], out["pr"], out["head"], out["base"]), ("open", PR, H, "main"))
        self.assertEqual(self.state()["pr"], PR)
        self.assertNotIn("prbot", self.state())

    def test_pr_timeout_keeps_the_prbot_record(self):
        self.answers["gh pr list"] = [ok([])]
        self.pr()
        self.call("prbot", "--ticket", "DEV-1", "--result", "unconfirmed")
        self.assertEqual(self.pr()["outcome"], "timeout")
        self.assertEqual(self.state()["prbot"]["result"], "unconfirmed")

    # coderabbit

    def test_check_run_conclusions(self):
        runs = "gh api repos/{owner}/{repo}/commits/" + H + "/check-runs"
        for conclusion, outcome in (("success", "finished"), ("skipped", "skipped"), ("neutral", "not-reviewed"),
                                    ("failure", "not-reviewed"), ("cancelled", "not-reviewed"),
                                    ("timed_out", "not-reviewed")):
            with self.subTest(conclusion):
                self.answers[runs] = [check(conclusion)]
                out = self.coderabbit()
                self.assertEqual((out["outcome"], out["pr"], out["branch"]), (outcome, PR, BRANCH))
                self.assertEqual(out["check"], {"id": 1, "conclusion": conclusion, "title": f"title {conclusion}",
                                                "url": "https://check"})
                self.assertEqual(self.state()["last_outcome"], outcome)

    def test_waits_while_the_check_runs_or_is_missing(self):
        base = "gh api repos/{owner}/{repo}/commits/" + H
        self.answers[base + "/status"] = [ok({"statuses": []})]
        self.answers[base + "/check-runs"] = [ok({"check_runs": []}), check(None, "queued"),
                                              check(None, "in_progress"), check("success")]
        self.assertEqual(self.coderabbit()["outcome"], "finished")

    def test_the_newest_check_run_counts(self):
        old = json.loads(check("success")[1])["check_runs"]
        new = json.loads(check("neutral", id=2, started_at="2026-12-26T11:00:00Z")[1])["check_runs"]
        self.answers["gh api"] = [ok({"check_runs": new + old})]
        self.assertEqual(self.coderabbit()["outcome"], "not-reviewed")

    def test_commit_status_is_used_without_a_check_run(self):
        base = "gh api repos/{owner}/{repo}/commits/" + H
        self.answers[base + "/check-runs"] = [ok({"check_runs": []})]
        for state, outcome in (("success", "finished"), ("failure", "not-reviewed"), ("error", "not-reviewed"),
                               ("pending", "timeout")):
            with self.subTest(state):
                self.answers[base + "/status"] = [ok({"statuses": [
                    {"context": "ci", "state": "success"},
                    {"context": "CodeRabbit", "state": state, "description": "d", "target_url": None}]})]
                self.assertEqual(self.coderabbit()["outcome"], outcome)

    def test_head_changed(self):
        self.answers["gh pr view 7"] = [ok({"headRefOid": OTHER, "headRefName": BRANCH, "url": PR["url"]})]
        self.answers["git merge-base"] = [[1, "", ""]]
        out = self.coderabbit()
        self.assertEqual((out["outcome"], out["pr_head"]), ("head-changed", OTHER))
        self.assertEqual(self.state()["pr_head"], OTHER)

    def test_a_late_pr_head_is_waited_for(self):
        self.answers["git merge-base"] = [ok()]
        self.answers["gh pr view 7"].insert(0, ok({"headRefOid": OLD, "headRefName": BRANCH, "url": PR["url"]}))
        self.answers["gh api"] = [check("success")]
        self.assertEqual(self.coderabbit()["outcome"], "finished")

    def test_after_ignores_the_old_check(self):
        args = ("coderabbit", "--ticket", "DEV-1", "--pr", "7", "--head", H, "--interval", "0.01", "--after", "1")
        self.answers["gh api"] = [check("neutral")]
        self.assertEqual(self.call(*args, "--timeout", "0.2")["outcome"], "timeout")
        (self.bin / "calls.log").unlink()
        self.answers["gh api"] = [check("neutral"), check("success", id=2, started_at="2026-12-26T11:00:00Z")]
        self.assertEqual(self.call(*args, "--timeout", "10")["outcome"], "finished")

    # state and lock

    def test_status(self):
        self.assertEqual(self.call("status", "--ticket", "dev-1"), {"outcome": "none", "ticket": "DEV-1"})
        self.assertFalse(self.state_file.exists())
        self.answers["git ls-remote"] = [remote(H)]
        self.push()
        before = self.state_file.read_text()
        out = self.call("status", "--ticket", "DEV-1")
        self.assertEqual((out["outcome"], out["last_command"], out["watcher_running"]), ("pushed", "push", False))
        self.assertEqual(self.state_file.read_text(), before)

    def test_prbot_writes_only_its_record(self):
        self.answers["git ls-remote"] = [remote(H)]
        self.push()
        before = self.state()
        out = self.call("prbot", "--ticket", "DEV-1", "--result", "sent", "--message", "https://slack/1")
        self.assertEqual(out["outcome"], "recorded")
        after = self.state()
        self.assertEqual((after["prbot"]["result"], after["prbot"]["message"]), ("sent", "https://slack/1"))
        for data in (before, after):
            data.pop("updated_at")
        after.pop("prbot")
        self.assertEqual(before, after)

    def test_another_branch_starts_a_new_state(self):
        self.state_file.parent.mkdir(parents=True)
        self.state_file.write_text(json.dumps({"branch": "old", "head": OLD, "pr": PR, "prbot": {"result": "sent"}}))
        self.answers["gh pr list"] = [ok([])]
        self.pr()
        self.assertEqual(self.state().keys(), {"branch", "last_command", "last_outcome", "updated_at"})

    def test_one_watcher_per_ticket_and_a_killed_one_is_replaced(self):
        self.answers["git ls-remote"] = [remote(None)]
        first = self.start("push", "--ticket", "DEV-1", "--branch", BRANCH, "--head", H, "--interval", "0.05")
        self.addCleanup(lambda: (first.kill(), first.communicate()))
        for _ in range(200):
            if self.state_file.exists() and self.state().get("last_outcome") == "running":
                break
            time.sleep(0.02)
        before = self.state()
        out = self.pr()
        self.assertEqual((out["outcome"], out["watching"]["last_command"], out["watching"]["head"]),
                         ("already-running", "push", H))
        self.assertEqual(self.state(), before)
        self.assertTrue(self.call("status", "--ticket", "DEV-1")["watcher_running"])
        first.kill()
        first.wait()
        self.assertEqual((self.root / ".code2b/review/DEV-1-watch.lock").read_text(), f"{first.pid}\n")
        out = self.call("status", "--ticket", "DEV-1")
        self.assertEqual((out["outcome"], out["watcher_running"]), ("running", False))
        self.answers["git ls-remote"] = [remote(H)]
        self.assertEqual(self.push()["outcome"], "pushed")

    # errors

    def test_errors_end_with_exit_code_2(self):
        cases = (("git remote get-url origin", [2, "", "no such remote"], "origin"),
                 ("gh auth token", [1, "", "no token"], "not signed in"),
                 ("gh pr list", [1, "", "HTTP 401: Bad credentials"], "not signed in"))
        for command, answer, reason in cases:
            with self.subTest(command):
                saved = self.answers.get(command)
                self.answers[command] = [answer]
                out = self.pr(code=2)
                self.assertEqual(out["outcome"], "error")
                self.assertIn(reason, out["reason"])
                self.assertEqual(self.state()["last_outcome"], "error")
                self.answers[command] = saved
        (self.bin / "gh").unlink()
        self.assertIn("gh is not installed", self.pr(code=2)["reason"])


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@unittest.skipUnless(os.name == "nt", "needs Windows")
class LockOnRealWindows(unittest.TestCase):
    def test_second_watcher_is_refused_until_the_first_ends(self):
        check_watcher_lock(self, load_script("prwatch_native"))


def check_watcher_lock(test, module):
    with tempfile.TemporaryDirectory() as tmp:
        first, second = module.State(Path(tmp), "DEV-1"), module.State(Path(tmp), "DEV-1")
        test.assertFalse(second.watcher_running())
        test.assertTrue(first.lock())
        test.assertTrue(second.watcher_running())
        test.assertFalse(second.lock())
        second.lock_file.close()
        first.lock_file.close()
        test.assertFalse(second.watcher_running())


@unittest.skipUnless(fcntl, "simulates Windows on Unix")
class SimulatedWindows(unittest.TestCase):
    """prwatch without fcntl, with a stand-in for msvcrt."""

    def setUp(self):
        def locking(fd, mode, nbytes):
            self.assertEqual((os.lseek(fd, 0, os.SEEK_CUR), nbytes), (0, 1))
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise PermissionError(errno.EACCES, "Permission denied")

        fake = types.SimpleNamespace(LK_NBLCK=2, locking=locking)
        with mock.patch.dict(sys.modules, {"fcntl": None, "msvcrt": fake}):
            self.win = load_script("prwatch_windows")

    def test_second_watcher_is_refused_until_the_first_ends(self):
        check_watcher_lock(self, self.win)

    def test_state_write_waits_for_a_reader(self):
        real, busy = os.replace, [PermissionError("in use")] * 2

        def replace(a, b):
            if busy:
                raise busy.pop()
            return real(a, b)

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(self.win.os, "replace", replace):
            state = self.win.State(Path(tmp), "DEV-1")
            state.update(pr=7)
            self.assertEqual(state.read()["pr"], 7)

    def test_state_that_stays_unwritable_is_a_reported_error(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(self.win.time, "sleep"), \
                mock.patch.object(self.win.os, "replace", side_effect=PermissionError("in use")):
            with self.assertRaises(self.win.Fatal):
                self.win.State(Path(tmp), "DEV-1").update(pr=7)


if __name__ == "__main__":
    unittest.main()
