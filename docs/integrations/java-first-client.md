# Java interview-question app — Atashgah AI's first client

**Status:** Proposed integration direction, **not implemented**.  
**Owners:** Tərlan (backend/API/security), Nurkalam (model/RAG/evaluation); decisions reviewed together.  
**Sources:** [code audit](../audits/code-fix-plan-2026-12-27.md), [verified findings and order](../audits/review-2026-12-27.md), relevant GitHub Issues.

## Why this client?

A separate Java interview-question learning application is planned as Atashgah AI's first real consumer. It can validate a useful locally hosted model, exercise retrieval over versioned Java/Spring technical material, collect review feedback, and eventually support curated fine-tuning experiments.

**Keep the repositories and responsibilities separate.** Atashgah AI remains reusable local inference + RAG infrastructure for other customers; the Java application remains the product and orchestration layer.

## Boundary and responsibility

\`\`\`text
Java question app
  selects level/topic/count; starts/stops jobs
  maintains curriculum and question schema
  orchestrates generation -> validation -> independent review -> publish
  stores approved questions and job progress
          |
          | authenticated internal API (after contract/security approval)
          v
Atashgah AI (FastAPI)
  retrieves authorized, versioned reference passages
  generates grounded text or structured output with an agreed schema
  returns source IDs, model/profile revisions, request/trace ID and safe errors
          |
          +--> Qdrant + BGE-M3 (source index)
          +--> vLLM local model (generation)
\`\`\`

The question app's existing Claude/Codex development/publishing pipeline is **not** rewritten into Atashgah AI. Agent-assisted code generation and deterministic job control are different responsibilities. The local model should become the **question-generation provider** only after baseline reliability and security are demonstrated.

## Initial delivery phases (no premature tuning)

1. **Baseline:** close the immediate correctness/test blockers (F01, F02, F03, F04, F05, F06, F08); preserve existing \`/ask\` compatibility.
2. **First generation:** inspect the actual Java app repository, \`SPECIFICATION.md\`, \`curriculum.json\`, level rubric, output schema and validation/publish pipeline. Decide on a generic generation request/response boundary (profile, task/template IDs, output format, limits, errors) under an agreed Issue/ADR. Do **not** add \`JavaQuestionDTO\` or custom Spring semantics to the core API.
3. **Basic RAG:** build a **licensed, approved** Java/Spring knowledge corpus, stable source/chunk metadata, retrieval filters and citation verification; test generated questions for support and correctness. Preserve query and corpus versions.
4. **Review and dataset:** save generation attempts, original output, deterministic validation outcome, human/Codex review notes, corrected output, prompt/model/corpus revisions and source provenance in approved storage. Training eligibility is **false by default**. Separate curated dataset from runtime logs.
5. **Experiment:** benchmark baseline model, model+RAG and optional trained adapter against the **same held-out** set, checking accuracy, coding validity, source grounding and latency. Fine-tuning is conditional, **not** a pilot gate.

## Safety and reproducibility

- Never send real customer/confidential data to RunPod or hosted providers without authorization. Use public/synthetic examples for early experiments.
- A published question is **not automatically approved for model training**; verify the rights for source documents and generated/reviewed outputs.
- Do not store raw traces, prompts with sensitive context, model checkpoints, adapters or datasets in a public repository.
- Authorize the caller server-side. Enforce document/source ACL at retrieval before text can reach the model.
- Generated Java code should not be executed without a network-isolated, bounded sandbox and explicit testing policy.
- Use stable IDs/idempotency and bounded retries so rejected/duplicate questions do not become duplicate published records.
- Source provenance, evaluation split separation and clear no-answer outcomes are required for credible RAG/fine-tuning evaluation.

## Unknowns that must be validated against the Java repository

The actual Java project's schema and repository have **not** been inspected as part of this Atashgah AI audit. Exact DTO names, Java/Spring topic taxonomy, question schema, review state machine, API parameters and dataset exporter must **not** be invented here. Document them only after inspecting the application and approving the integration contract.

## Next action

After F01 and the minimum mock/testing foundation, prepare a small Java-question generation proof of concept using the actual Java app schema. Use one GitHub Issue for that scope; do not block P0 stabilization on speculative fine-tuning infrastructure.
