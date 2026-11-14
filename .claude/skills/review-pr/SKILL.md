---
name: review-pr
description: Read-only review of an atashgah-ai Pull Request against its linked Issue, tests, and security requirements.
argument-hint: "[pr-number]"
disable-model-invocation: true
---

Review **Pull Request $ARGUMENTS** in `Terlan14/atashgahai`.

1. Read `CLAUDE.md`, `CONTRIBUTING.md`, the PR description, linked Issue(s), relevant ADRs and changed-file diff. Use `gh pr view` and `gh pr diff` if authenticated; otherwise ask for PR diff and linked Issue text.
2. Check requested Issue acceptance criteria, changes outside scope, backward compatibility, data migrations, auth/ACL, potential egress, secret exposure, dependencies and test coverage.
3. Distinguish **tests executed by you**, **CI results observed**, **developer claims**, and **tests not run**. Never report a pass without evidence.
4. Give review findings in Azerbaijani ordered by severity: blocker, major, minor, suggestion. Include file/line references where available and concrete fixes.
5. Make a recommendation: `REQUEST CHANGES`, `APPROVE`, or `NEEDS EVIDENCE`. A recommendation is not a submitted GitHub review.
6. **Read-only by default:** do not modify code, submit a review, approve, push, close Issues or merge unless the developer explicitly requests that action.

If `$ARGUMENTS` is missing, request the PR number.
