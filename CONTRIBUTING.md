# Contributing to atashgah-ai

The team currently has two roles: **Tərlan** (backend, security, deployment) and **Nurkalam** (model serving, RAG quality, evaluation). Cross-cutting contracts require both reviews.

## Branches and commits

- Current default branch: **`master`**. Do not assume `main`; any future rename must be communicated and documented.
- Create a branch per GitHub Issue: `feature/M0-03-api-contract`, `fix/T1-02-health`, `docs/M0-01-repository-baseline`.
- Commit messages: `docs: ...`, `feat: ...`, `fix: ...`, `test: ...`, `chore: ...`.
- Do not push work directly to `master`. Open a Pull Request and have the other developer review it.
- Never merge your own PR without the required peer review and available checks. If GitHub branch protection is unavailable on the plan, follow the same process manually.

## Daily flow

1. Pick a **Ready** GitHub Issue that is linked to Master/Team Plan work.
2. Move it to **In Progress** in the Project board.
3. Create a branch from the current `master` and commit small changes.
4. Open a PR using the template; link the Issue (`Closes #NUMBER` only when the PR completes the entire Issue).
5. The other developer reviews functionality, security, docs, and tests.
6. After approval and successful checks, merge; update the Project status to **Done**.

The board is the source of truth for *current status*; Master Plan and Team Plan remain the source of truth for goals and responsibilities.

## Ownership and interfaces

| Workstream | Primary owner | Reviewer |
| --- | --- | --- |
| API, ingestion, auth, deployment, UI | Tərlan | Nurkalam |
| Model selection, serving, retrieval, evaluation | Nurkalam | Tərlan |
| `docker-compose.yml`, dependencies, OpenAPI, Qdrant payload/ACL schema | Joint decision | Both |

Do not unilaterally change API schemas, authentication boundaries, Qdrant payload schema, model contract or production deployment assumptions. Record decisions in `docs/adr/` as future work.

## Pull Request completion checklist

- Issue referenced and acceptance criteria addressed.
- Code and documentation updated together.
- Tests added or missing tests explicitly explained.
- No model weights, dataset contents, secrets or real customer documents.
- No new external network egress or open ports without documented justification.
- Backward compatibility and migration impact documented for API/payload changes.

## Data protection rules

- RunPod development uses public or synthetic documents only.
- Do not use real customer data without separate written approval and appropriate processing environment.
- Never commit `.env`, tokens, passwords, private keys, model weights, Qdrant storage or client documents.
- `.gitignore` prevents common accidental additions but **does not** remove sensitive material from prior commits.
- If a secret is accidentally committed, stop, revoke/rotate it, and coordinate history remediation.

## Initial GitHub Project columns

`Backlog` -> `Ready` -> `In Progress` -> `In Review` -> `Done`; use `Blocked` when a dependency prevents progress.

Recommended fields: Priority, Workstream, Phase and Iteration. Project-field updates are managed in GitHub's UI if connector support is unavailable.

## Review cadence

- Monday: select and scope weekly Issues; check dependencies.
- Friday: demonstrate integrated work, review blockers, confirm completed acceptance criteria.

The 13-week roadmap is a planning estimate, not proof of completed tasks.
