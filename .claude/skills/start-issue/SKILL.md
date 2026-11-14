---
name: start-issue
description: Prepare an implementation plan for an atashgah-ai GitHub Issue without editing code.
argument-hint: "[issue-number]"
disable-model-invocation: true
---

Start planning the repository task identified by **GitHub Issue $ARGUMENTS**.

1. Confirm we are in `Terlan14/atashgahai`, and inspect `git status`, current branch, and default branch (`master`). Never discard local changes.
2. Read the root `CLAUDE.md` and relevant current source files. Read Issue $ARGUMENTS with `gh issue view` if authenticated; otherwise request its full text from the developer.
3. Identify the Issue's acceptance criteria, dependencies, owner, files likely to change, security implications, and missing information.
4. Verify whether required design decisions have already been documented. Do not invent missing ADRs or silently change API/Qdrant contracts.
5. Produce a concise **Azerbaijani** plan: existing behavior, missing work, file-by-file changes, tests, rollback considerations and definition of done.
6. Explicitly state what has been observed vs. what is a proposed change.
7. **Stop after presenting the plan.** Do not edit, commit, push, merge or deploy until the developer explicitly approves implementation.

If `$ARGUMENTS` is missing or not a valid Issue number, request the number before proceeding.
