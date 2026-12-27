# atashgah-ai

Private, local-first LLM + Retrieval-Augmented Generation (RAG) prototype aimed at on-premises deployments for organizations.

> **Status:** early prototype, **not production-ready**. Security, GPU compatibility, model selection, model-language evaluation, and offline packaging remain to be validated.

## Current architecture

```text
Document upload -> FastAPI -> text extraction/chunking -> BGE-M3 embeddings -> Qdrant
User question -> FastAPI -> BGE-M3 query embedding -> Qdrant retrieval -> vLLM/Qwen -> answer + source chunks
```

| Component | Current code |
| --- | --- |
| API | FastAPI: `GET /health`, `POST /upload`, `POST /ask` |
| Text formats | PDF, DOCX, TXT, MD |
| Chunking | Fixed character windows (default 800 characters, 100 overlap) |
| Embeddings | `BAAI/bge-m3` via SentenceTransformers |
| Vector storage | Qdrant, `documents` collection |
| LLM integration | OpenAI-compatible **local** vLLM endpoint |
| Inference candidate | Qwen3.5-27B (actual GPU compatibility has **not** been confirmed) |
| Deploy file | `docker-compose.yml` (unvalidated on a Docker-capable GPU host) |

**Important:** Using the OpenAI Python client against `http://vllm:8000/v1` does **not** mean this project calls OpenAI's hosted API.

## Repository structure

```text
backend/
  config.py
  main.py
  models.py
  document_processor.py
  vector_store.py
  llm_client.py
  requirements.txt
  Dockerfile
docker-compose.yml
.gitignore
```

Documentation and tests will be introduced through tracked GitHub Issues and Pull Requests.

## Before running

1. Obtain an authorized GPU environment supported by the chosen vLLM/model combination.
2. Review `docker-compose.yml` **before use**: it currently includes an unpinned `latest` image, a large context setting and published service ports. This is **not** a hardened deployment configuration.
3. Use **only public or synthetic documents** in development/cloud environments. Never upload real client-confidential data to RunPod without an approved data-handling arrangement.
4. Do not commit `.env`, secrets, model weights, Qdrant data, or customer documents.
5. The existing API does not implement authentication or document-level authorization. Do **not** expose it to the public internet.

## Running locally (developer guide)

The backend depends on Qdrant and a vLLM endpoint, and loads the BGE-M3 embedding model at startup. Merely starting the backend without these dependencies is not a meaningful end-to-end test.

```bash
cd backend
python -m venv .venv
# Activate .venv for your OS (PowerShell: .venv\Scripts\Activate.ps1)
pip install -r requirements.txt
# Configure QDRANT_URL and VLLM_URL appropriately
uvicorn main:app --host 127.0.0.1 --port 8080
```

The first run may download embedding assets. This procedure is for a trusted developer machine and **is not an offline installation method**. GPU-free mocked unit tests are planned in M0-08.

## Working together

See [CONTRIBUTING.md](CONTRIBUTING.md) for branches, Pull Requests, reviews and task tracking.

- Project planning: Master Project Plan.
- Ownership and sequence: two-person Team Plan.
- Current status: GitHub Project board and Issues.
- Implementation and evidence: Pull Requests, tests and Architecture Decision Records (ADRs).

### Current phase

**M0 — Project Initialization.** Tracked work: Issues [#1](../../issues/1) through [#8](../../issues/8).

## Main known risks

- Qwen/vLLM/precision support on A100 is unverified; native FP8 execution on A100 is not assumed.
- No authentication or ACL enforcement; the retrieved context can include unauthorized documents.
- Basic character chunking; no validated page-level citations or Azerbaijani-language benchmark.
- Qdrant/vLLM ports are currently published in Compose; no air-gap packaging yet.

**Do not call this repository production-ready until the corresponding security, quality and deployment gates have passed.**


## Code audit and first client (December 2026)

- [Code-fix plan — original audit, proposed changes](docs/audits/code-fix-plan-2026-12-27.md)
- [Verified source findings and smallest-first implementation sequence](docs/audits/review-2026-12-27.md)
- [Java interview-question application as first client](docs/integrations/java-first-client.md)

**Current status:** Audit findings are not implemented by these documentation changes. Start with the scoped F01 correctness fix under Issue #2, then establish CPU-only tests/CI under Issue #8. The Java application remains a separate consumer; structured generation/RAG and dataset collection are future approved work, not substitutes for baseline security. Current runtime behavior must be confirmed with tests. For daily execution, the GitHub Issue is the work tracker; ChatGPT supplies the concrete technical instructions and Claude Code implements them in a feature branch after developer approval.
