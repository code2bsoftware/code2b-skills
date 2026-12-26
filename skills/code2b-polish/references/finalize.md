# Finalizing a polish run (Step 11)

Runs after the polish review passed and the lead finished or declined the visual review, or directly when the run has nothing to review (records only). `logtool` below means `python3 -I <code2b-report skill dir>/scripts/logtool.py`; run commands from the repository root.

## 1. The plan

`plan.json` (format in [run-state.md](run-state.md#planjson)) was passed to the review and checked there. Show the lead each status change and each removal in plain words, then ask `### **Apply this finalization plan?**`. A change to the plan after the review is a change to reviewed scope: present it, and run the polish review again before applying it.

## 2. Apply through code2b-report

Invoke `code2b-report` (SKILL.md, "Calls to other code2b skills") with the plan (action 9). It applies the plan with `logtool apply-plan`, per entry file: a status update sets the `Polish` field inside the named entry file, a removal deletes the named entry file. It writes nothing when any named entry file is missing, changed since Step 4, or not in the expected status. Entry files added during the run are kept. Use its confirmed result only.

## 3. Verify

1. `logtool verify-plan --plan .code2b/polish/<run-id>/plan.json --rev HEAD`: each entry file the plan names equals its committed version plus exactly the plan (an updated file differs only in its `Polish` field; a removed file no longer exists). `other_new_entries` lists entry files added during the run: they are not polish's, so they stay out of the polish commit; tell the lead, who commits them separately.
2. The base and the reviewed content are unchanged:
   - `git rev-parse HEAD` is still the polish base. If it moved, compare `git diff --name-only <base> HEAD`: when those commits touch no polish path and no record file, the reviewed diff still applies; otherwise re-establish the scope and run the polish review again.
   - for every reviewed path, `git hash-object <path>` equals `git rev-parse <snapshot>:<path>` (a deleted path does not exist).
   - no reviewed path and no entry file the plan names has staged changes the developer made (`git diff --cached --name-only`).

Status updates and removals are verified here, by comparison, and need no further review.

## 4. Commit

The commit contains exactly the reviewed paths and the verified entry files.

1. **Branch check.** `git branch --show-current` must equal the branch recorded at the start of the run (`handoff.md`, **Base**: the branch `code2b-code-review polish` ran on). When it differs, or HEAD is detached (empty output), stop before staging anything and say: "You are on `<current>`; this polish run started on `<recorded>`. Switch back to `<recorded>` and resume; nothing was committed." Never switch, create or check out a branch yourself. After the lead switches back, resume from section 3.
2. Stage new files only: `git add -- <reviewed paths that are new>`.
3. `git commit --only -m "lead-dev polished" -m "<body>" -- <reviewed paths> <entry files the plan changed or deleted>`. `--only` commits these paths from the working tree and leaves the developer's other staged changes staged and uncommitted.
4. Body: the run ID, one line per applied requirement and repair, the verification evidence, and the record changes. English, concise.
5. Verify: the new commit's parent is the base; `git diff-tree --no-commit-id --name-only -r HEAD` lists exactly the expected paths; each reviewed path's blob equals the snapshot's; the developer's other staged and unstaged changes are still there.

If the commit fails (hook rejection, error), stop: show the exact output and resolve it with the lead. A hook that changes files means the committed content differs from the reviewed content: review again. Never commit with `--no-verify`, `git add -A`, `git add .` or `git commit -a`, never stage `.code2b/`, handoffs or mutation histories, and never amend, rebase, reset or force anything.

Nothing to commit: no commit, and say so. No empty commit for the subject.

## 5. PR text

Invoke `mattpocock-skills:pr` (Skill tool) and prepare the description with its Summary, Evidence and Merge Danger structure: the approved changes, the review and check evidence (a documentation-only run shows its consistency checks, not a test pass), and known limitations. Use the project's glossary terms. Show the text; publish nothing and comment on no PR.

## 6. Report

State: the commit SHA and subject, what changed, the review outcome and evidence, the record changes, what remains open (half-done, blocked, deferred), and then: **"You need to push these changes yourself."** Never "Ready to merge"; merging, release and deployment stay outside this workflow. Mark the handoff `finished`.
