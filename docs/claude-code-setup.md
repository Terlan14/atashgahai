# Claude Code — account-portable project setup

This document is a proposal under [M0-09](../../issues/11). The Git repository — not an individual Claude account's memory — is the shared source for instructions and skills.

## What is shared and what is not

| Shared through Git | Per-developer / per-account |
| --- | --- |
| `CLAUDE.md`, `README.md`, `CONTRIBUTING.md` | Claude account subscription/login |
| `.claude/skills/**/SKILL.md` | Session chat history and auto-memory |
| Issue descriptions and PR discussion | `~/.claude/settings.json` and personal skills |
| Versioned ADRs, code and tests | GitHub CLI authentication, SSH keys, tokens, local permissions |

Git alone does **not** copy credentials, Claude usage quota, installed global plugins, browser sessions or per-user memory. Different accounts should obtain their own legitimate access and permissions.

## Setup on each developer computer

1. Install Git, the Claude Code version approved by the team, and GitHub CLI (`gh`); follow each vendor's official installation instructions.
2. Log into GitHub using your **own** identity (`gh auth login`) and verify `gh auth status` — do not share personal tokens.
3. Clone the private repository using the approved remote: `git clone https://github.com/Terlan14/atashgahai.git`.
4. Enter the repository directory, update `master` and verify the active branch and clean worktree:
   ```bash
   cd atashgahai
   git switch master
   git pull --ff-only
   git status
   ```
5. Run `claude` **from the repository root**. Verify that it reads `CLAUDE.md` and sees the three project skills in the slash menu. In current Claude Code versions, `/skills` can help inspect discovered skills.
6. Start a task with `/start-issue 2`. The skill should read Issue #2 and return a plan **without editing**. Use `/review-pr 10` to request a read-only review, and `/handoff 2` to generate a session handoff.
7. If `gh` authentication or repository access fails, stop and fix permissions; don't replace canonical Issue content with remembered summaries.

## Skill design

Project skills are committed under `.claude/skills/<name>/SKILL.md` and reviewed through PRs. They use official Claude Code YAML frontmatter:
- `name`: slash command.
- `description`: task purpose.
- `disable-model-invocation: true`: run only on explicit user invocation.
- `argument-hint`: Issue or PR number.

The skills provide **instructions**, not a security sandbox. Account-specific permission settings and external MCP servers can still affect behavior. Critical push, merge, deploy, deletion, secret, and customer-data safeguards require normal Git permissions, human review, and hardened tooling.

## Extensions and plugins

Start with these three repo-native skills. Do **not** silently install third-party marketplace plugins, MCP servers or background hooks. Before adopting an external plugin:
1. Record source, pinned version/commit, maintainers, permissions, endpoints and expected network egress.
2. Review security and licensing, especially access to private repository content and customer data.
3. Verify installation, commands and output on **both** developer accounts.
4. Document the install and fallback steps in this repository and use a reviewed PR for the change.
5. Never commit credentials or `.claude/settings.local.json`; keep personal overrides in ignored local settings.

Project-wide `.claude/settings.json` may be added later only after reviewing permission and plugin consequences. Do not commit a permissive configuration that bypasses approval.

## Stable workflows

- **CLAUDE.md**: standing principles.
- **GitHub Issue**: actual current task, acceptance criteria and owner.
- **GitHub Project**: status.
- **GitHub PR**: reviewed implementation and evidence.
- **Skill**: repeatable task procedure.
- **Handoff**: a verifiable status update; not a replacement for Issue/PR/code.

If switching accounts or computers, first pull `master`, authenticate independently, select an Issue, inspect the latest open PR and run the corresponding skill. Do not assume the new session knows previous conversations.

## Verification before marking M0-09 done

- [ ] Skills visible and invocable in Tərlan's Claude Code session.
- [ ] Skills visible and invocable in Nurkalam's Claude Code session.
- [ ] `/start-issue 2` returns a plan without making changes.
- [ ] `/review-pr 10` gives read-only findings.
- [ ] `/handoff 2` produces a useful handoff.
- [ ] Both developers review this PR; any differences between accounts documented.
