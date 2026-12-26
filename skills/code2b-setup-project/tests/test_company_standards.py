"""Rule coverage and version checks for COMPANY_STANDARDS.md and the Project choices (DEV-1076).

Run from the repository root: python -m pytest skills/code2b-setup-project/tests -q
"""

import re
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
REPO = SKILL_DIR.parents[1]
COMPANY = REPO / "COMPANY_STANDARDS.md"
CHOICES = SKILL_DIR / "references" / "project-choices.md"
SETUP = SKILL_DIR / "SKILL.md"
EVALS = SKILL_DIR / "evals"
OUTDATED_CASE = "rerun-outdated-company-standards"

# DEV-1076 rule map: every rule marked "keep" (and GIT-1, "keep, value changed"), with a phrase
# that must still appear in COMPANY_STANDARDS.md.
KEEP = {
    "HOW-1": "Read this file and `CODING_STANDARDS.md`",
    "HOW-2": "If they conflict, follow `CODING_STANDARDS.md`",
    "HOW-3": "copy the pattern already used in the repo",
    "HOW-4": "go through the [checklist]",
    "GEN-1": "Be explicit, not clever",
    "GEN-2": "One concept, one name",
    "GEN-3": "Match the layer",
    "GEN-5": "Verify before you ship",
    "DB-2": "Lowercase `snake_case` (Rule)",
    "DB-4": "CREATE TABLE IF NOT EXISTS enrichment_jobs",
    "DB-14": "Store the machine value in the database, never a display label",
    "DB-18": "Foreign key (Rule)",
    "DB-20": "Always wrap the migration in `BEGIN; ... COMMIT;`",
    "DB-21": "Use idempotent DDL",
    "GO-1": "Use DDD with hexagonal architecture",
    "GO-2": "`main` only wires dependencies",
    "GO-6": "Package names are lowercase, one word, no underscores",
    "GO-8": "Repository interfaces live in `domain/`",
    "GO-9": "Handlers never import SQL drivers or run raw SQL",
    "GO-12": "endings only for real test and build files",
    "GO-13": "plus `_test`, next to the source file",
    "GO-14": "No `utils.go` catch-all files",
    "GO-15": "Go reads a last word such as `_linux`",
    "GO-16": "`PascalCase` verb phrase",
    "GO-17": "`camelCase` verb phrase",
    "GO-18": "`New` or `NewThing`",
    "GO-19": "Noun or `-er` suffix",
    "GO-20": "`Err` + `PascalCase`",
    "GO-21": "Receivers are short and the same throughout a file",
    "GO-22": "// Request DTO: shorter JSON tags, no table prefix",
    "GO-23": "Persisted models use the DB column names as JSON tags",
    "GO-24": "`context.Context` is the first parameter of anything that does I/O",
    "GO-25": "Wrap errors with context",
    "GO-26": "Only handlers translate them to HTTP status codes",
    "GO-27": "Do not log an error and also return it",
    "GO-28": "When this file does not cover a Go case, follow these sources",
    "GO-29": "This file wins over all of them",
    "GO-30": "**`Get` prefix is allowed.**",
    "PY-2": "Same architecture as Go: entry, inbound, domain, outbound",
    "PY-12": "No `utils.py`, `helpers.py`, `common.py`",
    "PY-13": "`snake_case` verb phrases",
    "PY-14": "`snake_case`, full words",
    "PY-15": "`PascalCase` nouns",
    "PY-16": "`typing.Protocol`, named as a noun or `-er`",
    "PY-17": "Technology + port name",
    "PY-18": "module level, typed with `Final`",
    "PY-20": "`PascalCase` ending in `Error`",
    "PY-22": "constructor injection",
    "PY-25": "**Dependency rules (same as Go).**",
    "PY-28": "**Handlers never import a DB driver**",
    "PY-31": "**Persisted models mirror DB column names**",
    "PY-32": "**Request/response DTOs** are pydantic models",
    "PY-34": "**Models of third-party responses ignore unknown fields**",
    "PY-35": '**"Maybe" results are explicit**',
    "PY-37": "**Exception hierarchy per service**",
    "PY-38": "**Wrap with context and keep the cause**",
    "PY-39": "**Services raise domain errors; handlers alone map them to HTTP status**",
    "PY-40": "**Don't log and re-raise the same error.**",
    "PY-41": "**No bare `except:` and no `except Exception: pass`.**",
    "PY-42": "**Error messages never contain secrets or raw third-party bodies.**",
    "PY-43": "Pick one model per service and keep it end to end",
    "PY-44": "Every I/O function is `async def` in an async service",
    "PY-45": "No blocking calls inside `async def`",
    "PY-46": "Every network call has a timeout",
    "PY-47": "Concurrent work uses `asyncio.TaskGroup`",
    "PY-48": "are created once in `main.py`, injected, and",
    "PY-52": "Don't silence a failing check",
    "ARCH-0": "Applies to Go and Python",
    "ARCH-1": "**One service with domain folders over separate services**",
    "ARCH-2": "**Go for long-running services",
    "ARCH-3": "**Python async over sync when the service is I/O-bound",
    "ARCH-4": "**A direct HTTP call when the caller needs the answer now",
    "ARCH-5": "**Separate queues for user-triggered and scheduled work",
    "ARCH-6": "**A persisted state row for every unit of work",
    "ARCH-7": "**Postgres as the source of truth, Redis only for cache and rate limits.**",
    "ARCH-8": '**"No data" and "try later" are their own outcomes',
    "ARCH-9": "**Retry on the next scheduled tick",
    "ARCH-10": "only where the domain needs I/O.**",
    "ARCH-11": "**A registry of adapters over `if provider == ...` chains",
    "ARCH-12": "**SQL in `.sql` files or one repository module",
    "ARCH-14": "**Never hold a DB transaction open across an HTTP or provider call",
    "ARCH-15": "**Publish a message only after the transaction commits.**",
    "ARCH-16": "**Write an ADR when you chose between real alternatives",
    "HTTP-8": "Register all routes in one place",
    "FE-1": "`PascalCase` file and export",
    "FE-2": "`use` prefix",
    "FE-5": "| API client functions | `camelCase`",
    "GIT-1": "Use the branch name Linear generates for the ticket: `<user>/dev-<number>-<slug>`",
    "GIT-2": "One ticket per branch",
    "GIT-3": "Imperative subject line, one logical change per commit",
    "GIT-4": "No AI attribution",
    "GIT-5": "`.env` files, keys, and tokens never get committed",
    "CHK-4": "Handlers do not import SQL drivers or run raw SQL",
    "CHK-8": "Commits and PR have no AI attribution and no secrets",
    "CHK-12": "Handlers don't import DB drivers or run SQL.",
    "CHK-14": "Errors are raised with `from err`",
    "CHK-15": "No blocking call inside `async def`; every network call has a timeout.",
}

# DEV-1076 rule map: every rule marked "move", with its setup question.
MOVE = {
    "GEN-4": 9, "DB-1": 9, "DB-3": 9, "DB-5": 9, "DB-6": 9, "DB-7": 9, "DB-8": 9, "DB-9": 9,
    "DB-10": 9, "DB-11": 9, "DB-12": 7, "DB-13": 7, "DB-15": 9, "DB-16": 9, "DB-17": 9,
    "DB-19": 10, "DB-22": 10, "DB-23": 10, "DB-24": 10, "GO-3": 4, "GO-4": 4, "GO-5": 4,
    "GO-7": 11, "GO-10": 11, "GO-11": 11, "GO-31": 11, "PY-1": 2, "PY-4": 2, "PY-5": 2,
    "PY-6": 2, "PY-7": 2, "PY-8": 2, "PY-9": 2, "PY-10": 2, "PY-11": 2, "PY-19": 7, "PY-21": 5,
    "PY-23": 2, "PY-24": 4, "PY-26": 11, "PY-27": 5, "PY-29": 3, "PY-30": 6, "PY-33": 8,
    "PY-36": 3, "PY-49": 3, "PY-50": 3, "PY-51": 3, "ARCH-13": 6, "HTTP-1": 8, "HTTP-2": 8,
    "HTTP-3": 8, "HTTP-4": 8, "HTTP-5": 8, "HTTP-6": 8, "HTTP-7": 8, "HTTP-9": 8, "HTTP-10": 8,
    "HTTP-11": 8, "FE-3": 12, "FE-4": 12,
}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def question_blocks(text: str) -> dict[int, str]:
    """Q-number -> its block (question line, default line, existing-project line)."""
    starts = list(re.finditer(r"^\*\*Q(\d+)\. ", text, re.M))
    out = {}
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else len(text)
        out[int(m.group(1))] = text[m.start():end].split("\n## ")[0].strip()
    return out


class RuleMapCounts(unittest.TestCase):
    def test_the_rule_map_has_97_kept_and_61_moved_rules(self) -> None:
        self.assertEqual(len(KEEP), 97)
        self.assertEqual(len(MOVE), 61)
        self.assertFalse(set(KEEP) & set(MOVE))


class CompanyStandardsCoverage(unittest.TestCase):
    def setUp(self) -> None:
        self.company = read(COMPANY)
        self.choices = read(CHOICES)

    def test_every_kept_rule_is_still_in_the_company_file(self) -> None:
        missing = [rid for rid, phrase in KEEP.items() if phrase not in self.company]
        self.assertEqual(missing, [])

    def test_every_moved_rule_has_its_question_with_a_default(self) -> None:
        blocks = question_blocks(self.choices)
        for rid, q in MOVE.items():
            with self.subTest(rule=rid, question=q):
                self.assertIn(q, blocks)
                self.assertIn("- Default answer: ", blocks[q])
                self.assertIn(f"project choice Q{q})", self.company)

    def test_the_removed_tooling_disclaimer_is_gone(self) -> None:
        self.assertNotIn("Available choices.", self.company)

    def test_every_marker_names_a_known_question(self) -> None:
        markers = {int(n) for n in re.findall(r"project choice Q(\d+)", self.company)}
        self.assertTrue(markers)
        self.assertTrue(markers <= set(range(1, 13)), markers)
        self.assertEqual(markers | {1}, set(range(1, 13)))

    def test_the_reference_questions_equal_the_company_appendix(self) -> None:
        appendix = self.company.split("## Appendix: Project choices questions", 1)[1]
        self.assertEqual(question_blocks(appendix), question_blocks(self.choices))
        self.assertEqual(sorted(question_blocks(self.choices)), list(range(1, 13)))

    def test_the_section_template_has_one_bullet_per_question(self) -> None:
        template = self.choices.split("## Section template", 1)[1]
        ids = re.findall(r"^- \*\*Q(\d+) ", template, re.M)
        self.assertEqual([int(i) for i in ids], list(range(1, 13)))

    def test_the_company_file_defines_the_skill_issues_destination(self) -> None:
        section = self.company.split("## Company destinations", 1)[1].split("\n## ", 1)[0]
        self.assertIn("skill-issues Slack channel: `agent-skills`", section)

    def test_the_company_file_has_the_scope_rule(self) -> None:
        self.assertIn("Company rules and project rules apply to new and changed code.", self.company)


class Version(unittest.TestCase):
    def company_version(self) -> str:
        match = re.search(r"^Version: (\S+)$", read(COMPANY), re.M)
        assert match, "COMPANY_STANDARDS.md has no Version: line"
        return match.group(1)

    def test_setup_expects_the_version_of_the_company_file(self) -> None:
        match = re.search(r"Current company version: `([^`]+)`", read(SETUP))
        assert match, "SKILL.md names no current company version"
        self.assertEqual(match.group(1), self.company_version())

    def test_the_approved_source_of_the_outdated_eval_is_the_company_file(self) -> None:
        # The eval's approved source is the company file as released: without the rule owners'
        # TODO(owner) drafting comments, which would make the "approved" file say it is a draft.
        approved = EVALS / OUTDATED_CASE / "approved" / "COMPANY_STANDARDS.md"
        released = re.sub(r"^<!-- TODO\(owner\):.*?-->\n\n", "", read(COMPANY), flags=re.M)
        self.assertNotIn("TODO(owner)", read(approved))
        self.assertEqual(read(approved), released)

    def test_setup_fixture_copies_carry_the_current_version(self) -> None:
        version = self.company_version()
        for copy in sorted(EVALS.glob("*/files/docs/COMPANY_STANDARDS.md")):
            case = copy.parts[-4]
            with self.subTest(case=case):
                has_current = f"\nVersion: {version}\n" in read(copy)
                self.assertEqual(has_current, case != OUTDATED_CASE)

    def test_eval_copies_of_every_skill_carry_the_current_version(self) -> None:
        version = self.company_version()
        copies = sorted(REPO.glob("skills/*/evals/**/COMPANY_STANDARDS.md"))
        self.assertTrue(copies)
        for copy in copies:
            if copy == EVALS / OUTDATED_CASE / "files" / "docs" / "COMPANY_STANDARDS.md":
                continue
            with self.subTest(copy=str(copy.relative_to(REPO))):
                self.assertIn(f"\nVersion: {version}\n", read(copy))

    def test_go_naming_evals_hold_the_company_go_files_section(self) -> None:
        def files_section(text: str) -> str:
            return text.split("### Files\n", 1)[1].split("\n### ", 1)[0].strip()

        for case in ("naming-go-file-follows-symbol", "naming-go-file-build-suffix"):
            copy = REPO / "skills/code2b-code-review/evals" / case / "files/docs/COMPANY_STANDARDS.md"
            with self.subTest(case=case):
                self.assertEqual(files_section(read(copy)), files_section(read(COMPANY)))

    def test_configured_setup_fixtures_answer_every_question(self) -> None:
        for standards in sorted(EVALS.glob("*/files/docs/CODING_STANDARDS.md")):
            case = standards.parts[-4]
            text = read(standards)
            if "## Project choices" not in text:
                continue
            section = text.split("## Project choices", 1)[1].split("\n## ", 1)[0]
            ids = [int(i) for i in re.findall(r"^- \*\*Q(\d+) ", section, re.M)]
            expected = list(range(1, 12)) if case == OUTDATED_CASE else list(range(1, 13))
            with self.subTest(case=case):
                self.assertEqual(ids, expected)


if __name__ == "__main__":
    unittest.main()
