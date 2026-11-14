# Project documents — original November 2026 set

These four documents are derived from the original DOCX files provided in the user-supplied archive `atashgah_all_documents(1).zip`.

| Document | Git path | Original | Purpose |
| --- | --- | --- | --- |
| Master Project Plan | [master-plan.md](master-plan.md) | `atashgah_master_plan.docx` (v1.0, 08 Nov 2026) | Product scope, business-to-production roadmap M0–M10, acceptance gates |
| Two-person Team Plan | [team-plan.md](team-plan.md) | `atashgah_team_plan.docx` (v2.0, 08 Nov 2026) | Tərlan/Nurkalam split, engineering assignments, milestones and dependencies |
| Sprint Implementation Plan | [sprint-plan.md](sprint-plan.md) | `atashgah_sprint_plan.docx` (v1.0, 07 Nov 2026) | Detailed technical breakdown and code-file work plan |
| Learning Guide | [learning-guide.md](learning-guide.md) | `atashgah_learning_guide.docx` (v1.0, 07 Nov 2026) | Explanations and learning material accompanying implementation |

The Markdown files preserve the **extracted source text** for shared Claude Code context and Git history; complicated table formatting and page layout are not guaranteed identical to the original DOCX/PDF. Original document hashes are recorded at the top of each Markdown file. For visual fidelity, consult the user's original archive.

**Do not confuse these sources:** the Master Plan is the end-to-end roadmap, Team Plan v2.0 assigns work across two developers, and Sprint Plan v1.0 gives a technical file-by-file sequence. Where scheduling or nomenclature differs, use the current GitHub Issue and accepted decisions. Do not silently rewrite historical plan content to manufacture consistency.

## Practical rule

**Build the product instead of maintaining more plans.** Existing Issues carry the day-to-day implementation work. ChatGPT gives focused technical instructions for each Issue, Claude Code implements them, and peer-reviewed PRs carry the code. The Learning Guide is optional reference material, not a mandatory prerequisite to coding.

See [simple-development-workflow.md](../simple-development-workflow.md).
