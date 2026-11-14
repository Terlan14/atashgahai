# Variant B — ChatGPT architecture, Claude Code implementation, human-reviewed merge

**Status:** Team-selected workflow (14 November 2026). This document does not override security requirements in root `CLAUDE.md`.

## Source-of-truth order for a specific task

1. Direct developer approval and accepted ADRs/security constraints.
2. Root `CLAUDE.md` and reviewed engineering rules.
3. [Master Project Plan](../plans/master-plan.md) — goals, product phases, gates.
4. [Two-person Team Plan](../plans/team-plan.md) — ownership, tasks and dependencies.
5. Current GitHub Issue — requested scope and acceptance criteria; verified repository state, current code/tests and merged PRs are evidence of actual progress.
6. **Accepted implementation brief** — approved file-by-file design for the specific Issue. A draft brief does not override previously accepted decisions.

If documents conflict, flag the conflict before coding. Do not silently treat an old proposed plan as a binding architecture decision.

## Roles

- **ChatGPT:** research and architecture support, design alternatives, threat model implications, issue-specific implementation brief, independent PR review.
- **Developer (Tərlan or Nurkalam):** final approval of design/implementation, permissions, operational safety, evidence review and merge decision.
- **Claude Code:** inspect repository and Issue, prepare implementation plan, implement **only after explicit developer approval**, run tests, propose PR with evidence.
- **Other developer:** peer review of change, validate Issue acceptance criteria and CI before merge.

The tools do not communicate with each other automatically. A ChatGPT-generated brief must be **placed in GitHub** (linked Issue comment or a versioned `docs/implementation-briefs/<issue-id>.md`) and explicitly approved by the developer before Claude implements it.

## Workflow

1. **Select issue:** Developer chooses e.g. Issue #2. GitHub Project displays task status.
2. **Design:** ChatGPT reads the latest Issue, code, plans and ADRs; provides the proposed brief using [implementation-brief template](implementation-brief-template.md).
3. **Review/approve:** Developer confirms scope, architecture, tradeoffs and test strategy; store the approved brief or its approved GitHub Issue link. Do not infer approval just because text exists.
4. **Plan in Claude Code:** Developer checks out project root and starts `/start-issue 2`. Claude reads the Issue, approved brief, actual repository state and `CLAUDE.md`; reports a plan with discrepancies **without editing**.
5. **Implement:** After developer approval, Claude creates a task branch, changes code/docs and executes relevant tests. Record exact commands/results.
6. **PR:** Link the Issue and accepted brief; state what was done, what was not tested, migration and security effects.
7. **Review:** ChatGPT can assess diff and tests, while the **other human developer** reviews and approves. A ChatGPT recommendation is not a GitHub approval or successful CI.
8. **Merge and close:** Developer merges only after relevant gates pass. If PR completes the whole Issue, close Issue; otherwise keep it open and list remaining acceptance criteria.
9. **Handoff:** `/handoff <issue>` produces a portable summary; latest Issue/PR/code remain authoritative.

## Critical decisions

For OpenAPI contract, Qdrant payload/ACL, authentication, security, model serving architecture and production deployment:
- ChatGPT and developer compare options, assumptions and threats.
- Record decision in an accepted ADR reviewed by both developers.
- Claude Code may raise objections or suggest alternatives, but it must **stop and ask** before deviating from the accepted design.

## Different Claude accounts

- Both accounts read checked-in `CLAUDE.md`, project skills and docs from the same commit.
- GitHub Issue, accepted brief, PR, tests and ADRs carry current context; **no dependence on account memory**.
- Each developer authenticates with their own GitHub and Claude account. Never share tokens.
- Personal skills, hooks, per-account plugin installation and local settings are not guaranteed to transfer.
- Repo-native skills from Issue #11 / PR #12 should implement these requirements. If PR #12 is not yet merged, do not assume slash skills exist on `master`.

## Scope boundary

This workflow defines **how** tasks are executed. It does not authorize editing code, paying cloud bills, changing production data, force-pushing or merging without approval.
