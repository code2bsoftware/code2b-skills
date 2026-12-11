# update-skill scope check: brief for yourself

Apply this brief to yourself as soon as a ticket becomes update-skill: chosen in the type menu, assigned in a setup or polish handoff, inferred in a rewrite, or assigned to a Wayfinder candidate. It runs before the first question about that ticket, in Grilling and Wayfinder alike, and again whenever an answer changes the scope.

You are mapping a change to the code2b skills. Find the facts yourself; ask the developer only for decisions.

**Which repository.** Read the local clone of `code2b-skills`: the working directory when it holds `skills/code2b-*/SKILL.md`, otherwise the repository this skill is installed from (resolve the install path or symlink of `code2b-tickets`). When neither is readable, ask `### **Where is the code2b-skills repository located?**` and wait.

1. **Name the change.** One sentence: which skill behavior changes, and how.
2. **Map every dependent.** Follow the root `CLAUDE.md` of the skills repository ("Before changing a skill"). Search every skill's `SKILL.md` and `references/`, every schema, every script and its tests, every eval prompt, fixture and grader, and `README.md` for:
   - the affected skill names;
   - the file paths;
   - the field names;
   - the exact question wording and fixed phrases the change touches.
3. **Record each dependent** for the ticket's **Impact map**: its repository-relative path, the section, what must change there and why. Record it whether or not the developer named it.
4. **Find the obligations.** Does the change add something every project must have (a file, a section, a log layout, a recorded value, an integration)? Then the ticket needs a **Setup check** in `code2b-setup-project` Step 1 with a repair path.
5. **Find the evals.** For each skill that changes: the eval cases to add or change, and what each grader checks. The **Evaluation scope** is the full eval suite of exactly those skills.
6. **Turn gaps into questions.** A dependent whose needed change follows from decisions already made goes into the Impact map with your conclusion, not into a question. Every dependent whose change is still a real decision, every boundary of the scope that is unclear, and every edge case the change creates becomes a question in the grilling or Wayfinder conversation, with your recommended answer.

Show the developer the map in a short list (dependent, what changes) before the first question, and keep it current. The finished ticket answers every edge case found here.
