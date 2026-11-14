---
name: handoff
description: Summarize current atashgah-ai work for the next developer or a different Claude Code account/session.
argument-hint: "[issue-number]"
disable-model-invocation: true
---

Prepare a portable **handoff** for Issue $ARGUMENTS (or ask for the Issue number if absent).

1. Inspect current Git branch/status; read the Issue and relevant PR when accessible.
2. Report in Azerbaijani: objective; confirmed current state; files changed; commits/PR links; tests actually run and outputs; blockers; risks; remaining acceptance criteria; next exact commands or Issue.
3. Do not claim completion based on chat memory. If a source is unavailable, label its status **unverified**.
4. Draft a concise Markdown update suitable for a GitHub Issue comment, without including tokens, private customer data, local paths containing secrets, or model checkpoints.
5. Present the draft and ask for approval before posting any GitHub comment. Do not create commits or change board status automatically.
6. Tell the next Claude session to read the checked-in `CLAUDE.md`, relevant Issue/PR, and the latest repository state; **never rely on previous account-specific chat history**.
