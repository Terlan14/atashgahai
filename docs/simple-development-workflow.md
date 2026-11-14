# atashgah-ai — simple ChatGPT → Claude Code workflow (Variant B)

**Decision:** This is the team's chosen workflow. Keep it lightweight.

## Roles

- **ChatGPT** — reads the active Issue, original plans, code and design context; prepares the **concrete technical implementation instructions** (files to change, proposed approach, constraints and tests); reviews resulting PRs when requested.
- **Tərlan / Nurkalam** — choose the next Issue, approve or revise instructions, authorize actions, and accept/merge work after reviewing evidence.
- **Claude Code** — reads the checked-in `CLAUDE.md`, active Issue and **ChatGPT's instructions**, implements the task, runs tests and opens a PR after developer permission.
- **GitHub** — repository, Issues, PRs, status and evidence. Neither assistant has direct access to the other assistant's live chat.

## The 5-step loop

1. **Pick Issue** in GitHub Projects: e.g. `M0-02 / #2`.
2. **Ask ChatGPT:** “M0-02 üçün Claude Code təlimatını hazırla.” ChatGPT prepares an actionable task, grounded in the current code and original plans.
3. **Give instructions to Claude:** Paste the instructions in Claude Code (or have ChatGPT add them as an Issue comment so another account/session can read them). The developer authorizes implementation. No mandatory new brief file or extra approval bureaucracy is required.
4. **Claude implements:** Work on a task branch; run relevant tests; open a PR with actual results. Never push directly to `master`.
5. **Review + merge:** The other developer reviews, ChatGPT can independently assess the diff, and merge occurs when acceptance criteria and applicable checks are satisfied.

**For new Claude accounts:** Read current `CLAUDE.md`, the GitHub Issue, and the **latest approved ChatGPT instructions**. If instructions were only in a past chat and are unavailable, request them; do not guess. To avoid losing context, prefer keeping each implementation instruction as a short GitHub Issue comment. This is a convenience, not an additional mandatory gate.

## Guardrails

- No silent changes to API contracts, ACL policy, production deployment or model decisions. Ask the developer to resolve an architectural conflict.
- Never commit secrets, model weights or real customer documents; no unapproved cloud uploads.
- Do not say tests passed if they did not run.
- Do not merge without review. Do not auto-close an Issue after a partial PR.
- Existing Master/Team/Sprint plans are **reference materials**, not separate daily status trackers.
- A task's acceptance criteria live in the GitHub Issue; completion evidence lives in tests and merged PRs.

## Minimal prompt to Claude Code

```text
Work on GitHub Issue #N in Terlan14/atashgahai.
Follow CLAUDE.md and the current repository state.
Below are the technical instructions prepared by ChatGPT and approved by me.
[PASTE TASK INSTRUCTIONS]
Implement only this scope on a new branch, test it and prepare a PR.
Do not merge. Summarize changed files, test evidence and remaining risks.
```

If using the `/start-issue N` skill, it must **check for ChatGPT's instructions**, not invent a substitute architecture. The skill is optional; pasting the instructions directly is enough.
