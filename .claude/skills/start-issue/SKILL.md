---
name: start-issue
description: Read an atashgah-ai GitHub Issue and ChatGPT's approved task instructions, then orient Claude Code to implementation.
argument-hint: "[issue-number]"
disable-model-invocation: true
---

Prepare for **GitHub Issue $ARGUMENTS** in `Terlan14/atashgahai`.

1. Read root `CLAUDE.md`, `docs/simple-development-workflow.md` (when merged), current Issue and relevant repository files. Verify branch and `git status` without resetting any work.
2. Look for the developer-provided, **ChatGPT-authored technical instructions** for this Issue: pasted in the current session or saved in the Issue comments. The Issue's acceptance criteria and original `docs/plans/` sources are supporting context.
3. If ChatGPT instructions are unavailable, **ask the developer for them**. Do not independently create binding architecture decisions or impose a new implementation-brief document.
4. Compare the instructions with the actual code, existing tests, accepted decisions and scope. Identify any conflicts or missing prerequisites and explain briefly in Azerbaijani.
5. Summarize the specific files, changes and tests implied by the instructions. Prefer a short confirmation rather than an unnecessary multi-page plan.
6. **Wait for explicit developer approval** before editing, committing, pushing, or opening a PR. After approval, implement only the instructed scope on a task branch, test it and prepare a PR for human review. Never auto-merge.
7. If tests cannot run, state why. No secrets, customer documents or unapproved external transfers.

If `$ARGUMENTS` is missing, ask for the Issue number.
