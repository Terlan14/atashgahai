# Implementation Brief — [Issue ID]

**Status:** Draft | Accepted | Superseded  
**Owner:**  
**Issue:** URL / number  
**Design reviewer(s):**  
**Approval record:** reviewer and Issue comment/PR URL  
**Date / revision:**

## 1. Problem and baseline

What currently exists, proven by links to files/commits or tests? What gap does this Issue close?

## 2. Scope and non-goals

**In scope:**

**Out of scope:**

## 3. Decisions and alternatives

Describe chosen design, considered alternatives, why chosen and related accepted ADRs. Flag decisions awaiting approval.

## 4. Proposed file-by-file implementation

| File / module | Change | Reason | Impact |
| --- | --- | --- | --- |
|  |  |  |  |

## 5. API, schema and security

List request/response changes, Qdrant payload or ACL changes, threat boundaries, sensitive-data handling and migration/rollback plans. Write N/A with a reason when not applicable.

## 6. Dependencies and integration

Linked Issues, environment/GPU assumptions, feature flags, other developer contracts and external services.

## 7. Verification plan

| Acceptance criterion | Test command or manual check | Expected evidence |
| --- | --- | --- |
|  |  |  |

Explicitly distinguish unit (GPU-free), integration (services), and GPU benchmarking where relevant.

## 8. Claude Code execution handoff

- The accepted brief lives at: `docs/implementation-briefs/<issue-id>.md` OR an approved GitHub Issue comment link.
- Claude must read root `CLAUDE.md`, Issue, accepted brief, related ADRs and live code.
- Claude first explains discrepancies and presents a plan; wait for developer authorization to modify code.
- No direct edits to `master`; PR required; do not auto-merge.

## 9. Acceptance and open questions

- [ ] Developer has explicitly approved the final design (record link).
- [ ] Integration/security impacts considered.
- [ ] All relevant acceptance tests specified.
- [ ] Open questions resolved or explicitly deferred with owner.
