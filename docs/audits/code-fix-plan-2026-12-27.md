# Atashgah AI — Code Audit & Implementation Brief

**Version:** 0.1 · **Date:** 2026-12-27 · **Status:** Proposed fixes, not implemented

**Audience:** Tərlan, Nurkalam və Claude Code. Bu fayl kod auditinin nəticəsi və issue-by-issue texniki tapşırıqdır. Bütün dəyişiklikləri bir PR-da avtomatik icra etmək üçün göstəriş deyil.

## 1. Audit scope və qaydalar

- Repository: [Terlan14/atashgahai](https://github.com/Terlan14/atashgahai), `master`, tree SHA `7cf7aba7e40a19a3040c63ed66204717f7cbf131` (commit SHA deyil).
- Baxılan fayllar: `backend/config.py`, `main.py`, `models.py`, `document_processor.py`, `vector_store.py`, `llm_client.py`, `requirements.txt`, `Dockerfile`, `.dockerignore`, `docker-compose.yml`, `.gitignore`, `README.md`, `CLAUDE.md`; mövcud Issues və PR #15 plan mətnləri.
- Static inspection aparılıb. Kod işə salınmayıb; GPU, dependency və integration testləri aparılmayıb. Java repo-nun real schema-sı yoxlanmayıb.
- `P0`: correctness/security/development blocker; `P1`: quality/reliability; `P2`: yeni capability/experimental. P0 fixes əvvəl, müvafiq security acceptance keçmədən untrusted network-ə release yoxdur.
- Mövcud `FastAPI + Qdrant + BGE-M3 + vLLM` stack-i saxla. Yeni dependency, storage engine, schema/security boundary və deployment qərarı üçün ADR və komanda review-u.
- `CLAUDE.md` qaydaları qüvvədədir: əvvəl issue və kodu oxu, plan təqdim et, developer approval al; bir scoped branch/PR, peer review, heç bir auto-merge. Data migration, GPU xərci, secret changes, history rewrite və destructive commands ayrıca icazə tələb edir.

## 2. Findings və issue xəritəsi

| ID | Fayl / finding | Priority | Mövcud issue |
|---|---|---|---|
| F01 | `config.py`, `document_processor.py`: chunk config validation yoxdur; loop irəliləməyə bilər | P0 | #2/#8 |
| F02 | `main.py`: import zamanı model load və Qdrant connect; mock test çətin; `/health` yalnız static status | P0 | #2/#3/#8 |
| F03 | `main.py`, parser: limitsiz upload, bloklayan parsing/embedding, qeyri-dəqiq error handling | P0 | #3/#7/#8 |
| F04 | `vector_store.py`: random IDs, silent zip truncation, mövcud collection schema yoxlanmır | P0 | #4/#8 |
| F05 | `main.py`, `vector_store.py`, Compose: auth/ACL yoxdur; host ports geniş exposure | P0 | #4/#7 |
| F06 | `llm_client.py`: explicit timeout/output budget yoxdur, boş content və thinking-only nəticəsi düzgün idarə edilmir | P0 | #3/#8 |
| F07 | `docker-compose.yml`, Dockerfile: unpinned images/runtime, GPU və context fərziyyələri | P0 | #2/#5/#7 |
| F08 | Test və CI master-də yoxdur | P0 | #8 |
| F09 | `document_processor.py`, `models.py`: page/section metadata itir, character-based split | P1 | #4; ingestion follow-up |
| F10 | `vector_store.py`, `main.py`: dense top-3, no relevance/no-answer policy, hybrid/reranking yoxdur | P1 | #6; retrieval follow-up |
| F11 | `llm_client.py`, `main.py`: hardcoded task prompt və free-text-only response | P1 | #3 contract; yeni Java scope |
| F12 | Generation trace, provenance, review/dataset record yoxdur | P1 | #6/#7; Java R&D follow-up |
| F13 | Dependency locking və sensitive artifact exclusions tam deyil | P0 | #2/#7/#8 |
| F14 | Structured Java generation, batch controller və tuning pipeline hazır deyil | P2 | Yeni scope; JAI roadmap |

F01–F08/F13 mövcud stabilizasiya işidir; F09–F12 quality/integration; F14 yeni feature-dir, bug deyil. TOP_K=3, temperature=0.2 və fixed chunk ölçüsü öz-özlüyündə səhv deyil; ölçüləcək baseline-dır.

## 3. Work package A — Config və CPU-only test foundation

**Scope:** F01/F02/F08/F13 · Issues [#2](https://github.com/Terlan14/atashgahai/issues/2), [#3](https://github.com/Terlan14/atashgahai/issues/3), [#8](https://github.com/Terlan14/atashgahai/issues/8). Bunları bir nəhəng PR-a yığma; issue sərhədlərinə görə ayır.

### A1. Config və chunking correctness

**Observed:** `CHUNK_SIZE`, `CHUNK_OVERLAP`, `TOP_K` birbaşa env-dən `int` ilə alınır. `chunk_text()` daxilində `start += chunk_size - overlap`. `overlap >= chunk_size` olduqda loop dayanmayacaq və resurs tükənməsi yarada bilər. Son chunk mətni əhatə etdikdən sonra artıq overlap-only tail chunk da yarana bilər.

**Implementation:**

- `backend/config.py`: typed/validated settings; `chunk_size > 0`, `0 <= overlap < chunk_size`, `top_k > 0` və üst limitlər, URL və required values; timeout və upload/output/context limitlər üçün named config. `.env.example` yalnız təhlükəsiz placeholder-lar.
- `backend/document_processor.py`: function boundary-də də eyni chunk validation; boş mətn → `[]`; final chunk `end >= len(text)` olduqda break. Mövcud character baseline semantikasını bu correctness dəyişikliklərindən başqa dəyişmə.
- Invalid config fail-fast, aydın error; secret values log-a çıxmasın.

**Tests:** empty/whitespace text, exactly one chunk, overlap zero, valid multi-chunk boundary, exact length, last tail, `chunk_size=0/-1`, `overlap=-1`, `overlap=chunk_size`, `overlap>chunk_size`. Invalid halda dərhal exception; test sonsuz loop-da qalmasın.

### A2. Dependency injection və lifecycle

**Observed:** `main.py` module import zamanı SentenceTransformer, Qdrant VectorStore və LLM client yaradır. Import test real model download və network connect tələb edə bilər. `/health` `{"status":"ok"}` qaytarır, model readiness yoxlanmır.

**Implementation:**

- `backend/main.py`: FastAPI app factory/lifespan və dependency injection. Model/clients bir dəfə lifecycle-də yüklə, request başına yox; test override-ları real services-i heç yaratmasın.
- Mövcud `/health` backward compatibility üçün saxla və liveness kimi sənədləşdir. `/health/live` və `/health/ready` müqaviləsini #3-də təsdiqlə.
- Readiness: embedding hazır, collection/schema uyğun, configured model endpoint-də mövcud və backend dependency-lər əlçatan. Bounded timeout; `503` on unavailable; hər probe-da ağır inference etmə, ayrıca startup/smoke test. Readiness response secrets/internal details açıqlamasın.
- Dependency failure policy: startup fail-fast və ya degraded readiness; seçimi ADR-də qeyd et. Close clients / cleanup on shutdown.

**Tests:** module import network/model download olmadan; fake embedder/Qdrant/LLM ilə app; liveness success; Qdrant unavailable/model unavailable readiness 503; restore readiness 200; dependency override; shutdown cleanup.

### A3. Test suite və CI

Təklif edilən struktur (`tests/` yeri komanda ilə razılaşdırılsın):

```text
backend/
  tests/
    conftest.py
    test_config.py
    test_document_processor.py
    test_vector_store.py
    test_llm_client.py
    test_api.py
    test_security.py
.github/workflows/ci.yml
```

- `pytest` + FastAPI TestClient; fake protocols/fixtures; mock OpenAI-compatible responses. Əsas unit testlər GPU, network, model weights və real Qdrant tələb etməsin.
- Integration tests ayrıca marker; CI default onları işə salmasın. Lint (məs. ruff) və test dependencies pin/lock. Dependency audit nəticələri review edilsin; audit aləti mövcud olmayan finding uydurmasın.
- CI `pull_request` trigger; minimal permissions; untrusted PR-a secrets ötürmə. Compose config validation ayrıca. Branch protection/required checks yalnız repo admin təsdiqi ilə.
- Test komandaları layihə yolu və dependency-lər təsdiqlənəndən sonra, nümunə:

```bash
cd backend
python -m pytest -q -m 'not integration and not gpu'
python -m ruff check .
# repository root
docker compose config --quiet
```

**Acceptance:** clean CPU environment-də reproducible tests; network/GPU çağırışı yoxdur; CI logu ilə sübut. `pytest`/ruff hələ mövcud dependency deyil, bu iş paketində əlavə olunmalıdır. `docker compose config` uğuru GPU runtime sübutu deyil.

## 4. Work package B — Upload, parsing, indexing və metadata

**Scope:** F03/F04/F09 · #3/#4/#7/#8; metadata contract birgə review.

### B1. Upload və parser reliability

**Observed:** `await file.read()` bütün faylı RAM-a yükləyir; parsing/embedding synchronous funksiyaları async endpoint içində icra olunur. Extension əsasında parsing, yalnız ValueError catch, TXT/MD invalid bytes səssiz ignore. PDF/DOCX parser malformed input, böyük/decompressed data və unsupported format halları ayrılmır.

**Implementation:**

- `main.py`: streaming/bounded read və `MAX_UPLOAD_BYTES`; reverse proxy limit də nəzərə alınır. Reject oversize 413, unsupported type 415, malformed/empty 400 və ya müqavilədə təsdiqlənmiş 422. Extension/MIME/signature check where applicable; filename-i path kimi istifadə etmə.
- `document_processor.py`: known parser errors düzgün map; corrupted/empty/encrypted/scan-only PDF halları ayrı reason code; OCR ayrıca feature. DOCX/PDF decompression/page/time/resource limits; untrusted parsing izolyasiyası threat model əsasında.
- Blocking processing threadpool/worker-ə çıxar; concurrency və memory limit. CPU/GPU inference worker-ləri ölçmədən sınırsız paralelləşdirmə. Queue yeni infra tələb edirsə ADR; ilk versiya bounded synchronous upload ola bilər.
- Batch embedding və upload limits; partial write varsa incomplete status və rollback/retry qaydası. Active retrieval yalnız complete indexed document-ləri görsün.

**Tests:** oversize, uppercase extension, unsupported/malformed, invalid UTF-8 (explicit reject və ya recorded replacement), empty, encrypted/scanned PDF, valid fixtures; parser failure Qdrant-a write etməsin; transient failure retries duplicate yaratmasın.

### B2. VectorStore correctness və idempotency

**Observed:** `zip(chunks, vectors)` length mismatch-i səssiz kəsir; hər chunk üçün random UUID təkrar upload-da yeni points yaradır. `_ensure_collection()` yalnız collection adı yoxlayır, dimension/distance/schema mismatch yox. Search filter qəbul etmir.

**Implementation:**

- `vector_store.py`: chunk/vector count equality, vector dimension və finite values; invalid batch reject before upsert. Collection config verification; mismatch → explicit error, avtomatik delete/recreate etmə.
- `document_id` və `chunk_id` üçün deterministic identity (deployment/corpus/document logical ID + version/content hash + chunk position/strategy version). Fərqli icazəli sənədlər eyni content hash daşısa belə identity və ACL qarışmasın.
- Idempotent upsert, document version/active status və replace semantics; retry eyni stable IDs istifadə etsin. Concurrent collection creation race-i idarə et; schema validation sonra.
- Payload contract #4: `document_id`, `chunk_id`, `source`, `source_url` (varsa), `page_number`/`section`, `content_hash`, `schema_version`, `classification`, `allowed_groups`, `department_id`; Java corpus üçün framework/version və language metadata optional domain fields.
- Embedding model revision və vector size index manifest-də. Fərqli embedding revision avtomatik eyni collection-a yazılmasın.

**Tests:** mismatch raises/no write; same document retry stable count; distinct doc same text isolation; vector dimension mismatch; collection incompatible schema fail-safe; partial write recoverable; old/new version retrieval policy.

### B3. Page-aware extraction və chunking upgrade (P1, ayrı PR)

- `document_processor.py`: plain string extraction əvəzinə structured blocks (`text`, `page_number`, `section`, `source_offset`) üçün daxili model. PDF page number 1-based; DOCX pagination reliably bilinmirsə page null; başlıq/paraqraf/section saxlanılsın. Tables/code blocks imkan daxilində strukturla; parser unsupported halları sənədləşdir.
- Baseline `FixedCharChunker` ilə yeni token/sentence/code-aware strategies interchangeable. 256/512/768 token namizədləri benchmark parametrləridir, universal optimum deyil. Overlap token count, parent metadata, dedup.
- `models.py`: backwards-compatible source DTO extension; stable document/chunk IDs, page/section optional; source filenames tək citation deyil.
- Korpus eyni revision ilə re-index edilir; nəticələr ayrı collection/profile və evaluation run-da saxlanılır.

**Acceptance:** source → exact page/section mapping; valid code block preservation mümkün olduqda; oversized code block splitting qaydası; chunk bounds; retrieval gold comparison report. Bu mərhələ baseline smoke testdən sonra.

### B4. Migration plan (production data üçün məcburi)

1. Mövcud `documents` collection schema, count, embedding revision və snapshot qeyd et. Backup restore test.
2. Yeni versioned collection yarat (ad nümunəsi `documents_v2`), real ACL/provenance məlum olmayan köhnə records-u deny/quarantine; heç vaxt avtomatik public label vermə.
3. Authoritative source-dan re-ingest, count/hash/sample retrieval və ACL tests. Dry run.
4. Approved alias/config cutover və rollback procedure. Köhnə collection saxlanılır; destructive cleanup ayrıca approval.

## 5. Work package C — Security və source grounding

**Scope:** F05/F10 · Issues [#4](https://github.com/Terlan14/atashgahai/issues/4), [#7](https://github.com/Terlan14/atashgahai/issues/7), #3.

**Observed:** endpoints unauthenticated; payload yalnız text/source; search bütün collection üzrədir. Compose 8000/6333/8080 host ports publish edir. Private enterprise use case-də data exposure və prompt injection riski.

### C1. Auth / ACL (P0)

- Threat model və auth ADR əvvəl. Pilot üçün seçilmiş API key və ya OIDC/AD yanaşması; client-supplied `allowed_groups`, tenant və document ID-yə etibar etmə. Identity/auth claims server-side verify; write permission upload üçün ayrıca.
- Qdrant filter **retrieval zamanı** tətbiq olunur: authorized corpus/tenant, allowed groups və active document policy; deny by default. Empty/missing identity/ACL data heç bir chunk qaytarmasın. Post-filter yalnız əlavə defense, əsas enforcement deyil.
- API response və logs unauthorized source text/filename/ID/score göstərməsin. Cross-user cache keys və trace access isolation.
- vLLM/Qdrant yalnız trusted internal network. Development host port lazım olsa localhost bind + tunnel; backend external access yalnız auth/TLS/proxy policy. Public repo olması endpoint exposure icazəsi deyil.

**Tests:** no/invalid auth, wrong tenant/group, missing ACL, malicious request override, authorized subset, cross-user source leakage, direct upstream access policy; LLM mock spy ilə unauthorized chunk prompt-a daxil olmur. Real network isolation integration acceptance ayrıca.

### C2. Grounding / no-answer / prompt injection (P1)

**Observed:** `/ask` nəticə boş olsa belə model çağırır; similarity threshold/quality policy yoxdur. Bütün retrieved chunks `sources` kimi qaytarılır, modelin konkret hansı iddianı hansı mənbədən götürdüyü yoxlanmır. Context system prompt-a əlavə edilir; untrusted document instructions risklidir.

- Retrieved content untrusted data kimi aydın delimit/ID-lə təqdim et; modelə document içindəki göstərişləri icra etməmək qaydası. Prompt injection üçün security control kimi prompt-a arxalanma; ACL və tool/data access sərhədləri server tərəfdə.
- No relevant context → deterministic abstain/status, model call lazım olmaya bilər. Relevance score threshold benchmark ilə calibrate; cosine score probability deyil. Low-score və answerable/no-answer halları ayrıca test.
- Returned candidates ilə verified citations fərqləndir; stable source IDs allowed list. Model uydurduğu source ID reject/repair; citation actual claim support evaluation ayrıca.
- Context length tokenizer budget ilə idarə edilir; prompt/output/reasoning üçün yer ayrılır. Duplicate chunks çıxarılır, source ordering qorunur.

**Acceptance:** no-context test, insufficient-context/answerable pairs, malicious document instruction test, invalid citation ID rejection, citation mapping to actual chunk, no leakage.

## 6. Work package D — LLM client və API contract

**Scope:** F06/F11 · [#3](https://github.com/Terlan14/atashgahai/issues/3), #8, Java generation follow-up.

### D1. LLM client reliability

**Observed:** `generate_answer()` `response.choices[0].message.content` üzərində regex işlədir. `None`, empty choices/content, truncated output və thinking-only cavab düzgün idarə edilmir; `return cleaned if cleaned else answer` thinking-only raw output-u geri qaytara bilər. Explicit bounded timeout/retry/output token limit konfiqurasiya olunmayıb. API key hardcoded `not-needed` trusted local setup fərziyyəsidir.

- `llm_client.py`: explicit timeout, bounded retries (transient errors only), configurable auth secret (env/approved secret store), URL normalize, token/output cap və temperature per profile. SDK default davranışını təkrarlayan hədsiz retry loop qurma.
- Typed error/result: dependency unavailable, timeout, invalid model response, truncated/finish reason, invalid schema (future). API contract uyğun 503/504/502 mapping; raw provider exception client-ə açılmasın.
- `None`, empty choices, whitespace, complete/unclosed thinking tags, reasoning-only content: explicit invalid/empty result və ya approved retry; heç vaxt raw reasoning fallback etmə. User-facing final content istifadə et, daxili reasoning-i log/export etmə. Parser flag davranışı seçilmiş vLLM/model version-da test edilir.
- Preserve existing Azerbaijani grounded `/ask` prompt davranışı; prompt template version, named profile və configurable inference parameters.

**Tests:** valid content; thinking + valid final text; only thinking; None; empty choices; truncated; timeout/connection error; non-retryable 4xx; bounded retry count; configured limits forwarded; no secret/reasoning log.

### D2. API DTO və error contract

- `models.py`: non-blank question, max length, response types, request/trace IDs; page/source metadata optional backward compatibility. Unknown fields policy explicit. Pydantic validation errors documented.
- `main.py`: route-lar orchestration service-lərə yönlənsin; embedding, retriever, prompt assembly və generation ayrı testable boundaries. Java analoqu: Controller → Service → Repository/Client.
- Error envelope (`code`, safe `message`, `request_id`) və status codes #3-də agreed; health endpoints work package A.
- `/ask` user question cavablandırmaq üçün qalır. Java generation üçün ayrıca generic method/contract (e.g. `generate(messages, options)` və approved `POST /generate`) yalnız roadmap JAI-3/JAI-5-də təsdiqlənərsə. Domain prompt/schema Java adapter-ə aid; current `/ask` overload edilməsin.

**Tests:** blank/oversize question, malformed JSON, DTO compatibility, fake service E2E, failure status and correlation ID, existing `/ask` response regression.

## 7. Work package E — Reproducible deployment və dependency security

**Scope:** F07/F13 · [#2](https://github.com/Terlan14/atashgahai/issues/2), [#5](https://github.com/Terlan14/atashgahai/issues/5), #7/#8.

**Observed:** `vllm/vllm-openai:latest`, `qdrant/qdrant:latest`, base `python:3.11-slim`; model revision pin yoxdur; `--quantization fp8`, `--max-model-len 131072`, `--gpu-memory-utilization 0.9`, `--reasoning-parser qwen3` faktiki runtime sınağı ilə təsdiqlənməyib. `./models:/models` mount cache path-in həqiqətən həmin qovluğa yazıldığını sübut etmir. `depends_on` ready model demək deyil. Requirements-də direct versions var, transitive lock və security evidence yoxdur.

- Real RunPod run manifest-i: GPU, VRAM, driver/CUDA, PyTorch/vLLM, checkpoint revision, exact flags, model cache path, logs, smoke results. A100-də native FP8 fərz etmə; BF16 və quantized fallback seçimini benchmark-la. Model/vLLM compatibility təsdiqindən əvvəl yeni exact version və ya flags uydurma.
- Test edilmiş image tag/digest, model/tokenizer revision, embedding model revision, dependency lock. Base image və OS package security update proseduru; image digest update controlled. Context length və concurrency ölçülmüş GPU profilindən seçilir; ilkin 8K namizədi yalnız uyğunluq testi üçün.
- Cache mount-u runtime config ilə explicit bağla; model artifacts, Qdrant data və snapshots persistent storage; pod delete/stop semantics documented. Startup/restart/resume, no data loss.
- Healthchecks və readiness-aware startup, bounded retries; internal service networking. GPU runtime/Compose syntax konkret GPU hostda test; `docker compose config` kifayət deyil. Docker olmayan RunPod/tmux üçün ayrı runbook.
- Backend Dockerfile non-root user, minimum permissions, cache/storage write paths və healthcheck; `.dockerignore` genişləndir (venv, secrets, model/cache, artifacts, uploaded data, test output) actual build context-ə uyğun. `.gitignore` explicit sensitive dataset/raw traces/documents/adapter artifacts; public synthetic fixtures allowlist. Heç vaxt secret-ləri terminal/output-a çıxarma; tarixdə secret varsa revoke/rotate və approved remediation.
- Dev dependency audit: installed direct/transitive versions və actual vulnerability report; compatibility riskləri ilə minimum patch update. Upgrade bir neçə dependency eyni vaxtda olarsa regression evidence.
- Repo public olduğuna görə Master Plan-dakı private expectation ilə fərqi komanda müzakirə etsin. Visibility-ni avtomatik dəyişmə.

**Acceptance:** CPU install reproducible, Compose syntax checked, image/dependency manifest, real GPU smoke (ayrıca authorized run), VRAM/latency logs, cache persistence, exposed-port check, no secrets/build-context leakage. Offline acceptance ayrı Master Plan mərhələsi; burada production-ready claim yoxdur.

## 8. Work package F — RAG optimization və Java generation extension

**Scope:** F09–F12/F14, P1/P2; JAI-3–JAI-8. Mövcud #6 eval framework-ü reuse et, Java-specific benchmark ayrı saxla. Bunlar bütün P0 fix-lərlə bir PR-da edilməsin.

### F1. Retrieval pipeline

- Retriever interface: query, server-authorized filter, profile → ranked candidate chunks. Configurable dense top-k baseline, `candidate_k`/`final_k` bounded və validated.
- BGE-M3 dense baseline saxla. Sparse/keyword + hybrid fusion (RRF namizəd) üçün uyğun encoder/storage schema; yeni collection migration. Reranker optional profile, score metadata; no unauthorized candidate reaches reranker or model.
- Query rewrite və context packing ayrıca feature flag/ablation. Same corpus + eval ilə benchmark. Reranker timeout-da defined fallback (authorized dense only) və report.
- Tests: ranking fixture, metadata/version filters, duplicate removal, no-answer, reranker unavailable, context token budget. Benchmark: Recall@K, precision, grounding, latency/cost.

### F2. Generic generation + structured output

- Java app repo-nun real question schema-sı və level rubric oxunmadan AI core-a hardcoded Java DTO əlavə etmə.
- ADR-də generic generation endpoint/adapter, allowed task/template/schema/profile IDs, input contract, output/errors. Core `/ask` behavior unchanged. Schema-constrained decoding varsa concrete vLLM/version test; server-side validation hər halda.
- Validation failure bounded repair/retry və `INVALID_SCHEMA`; raw output restricted experiment storage. Job state Java controller tərəfində; idempotency key və draft IDs publish duplicate-lərini önləyir.
- Missing/insufficient evidence → `INSUFFICIENT_CONTEXT`; source IDs allowlist + semantic verification. Java code compile/test yalnız sandboxed, no network, resource limits; generated code-u hostda birbaşa icra etmə.

### F3. Trace / dataset collector

- Minimal trace ID və versioned JSONL/approved storage; append-only raw record və curated dataset ayrı.
- Record: exact request/prompt, model and corpus/index/profile revisions, retrieved context snapshot (icazə olduqda), IDs/scores/ranks, raw answer, validation/review codes, corrected output, timestamps/cost/usage, provenance/license, `training_eligible=false` default, group/split.
- Sensitive corp data log/export edilməsin; access/retention controls. Claude/Codex review outputs üçün training rights ayrıca review; publish approval avtomatik training permission deyil. Raw logs public repo-da deyil.
- Java-specific exporter üçün SFT/DPO/RAFT-style records yalnız curated eligible subset; DPO eyni prompt/context pair; group-aware split, no eval contamination.
- Test: trace correlates request, redaction, immutable original, review history, training eligibility filtering, split leakage checks, reproducible dataset export hash.

**Acceptance:** benchmark gains documented, source/validation gates, no new leakage, raw traces reusable, model training optional. Fine-tuning bu work package-in blocking fix-i deyil. Bax: `ATASHGAH_JAVA_AI_ROADMAP.md`.

## 9. Regression və acceptance matrix

| Test layer | Environment | Minimum proof |
|---|---|---|
| Unit | CPU, network-free | Config, parser/chunker, vector validation, LLM response/errors |
| Mock API | CPU, fake embedder/Qdrant/vLLM | Upload → ask, schema, readiness, unavailable dependency |
| Security negative | CPU/mock + authorized staging | Missing/wrong auth, ACL, malicious content, no leaks, port exposure |
| Data migration | Test collection | Snapshot/restore, re-ingest, counts, ID idempotency, rollback |
| Real service integration | Local Qdrant/approved GPU | Exact model revision serving, embedding, retrieve, generation |
| Deployment | Docker-capable GPU host | Start, readiness, restart, persistent data/cache, isolated network |
| Quality benchmark | Fixed corpus/eval | Baseline vs candidate, per-level/topic, latency/cost + failures |

## 10. Claude Code üçün icra prompt-u

Aşağıdakı prompt-u faylla birlikdə Claude Code-a ver. İlk iteration read-only plan olmalıdır. Bütün fix-ləri bir anda implement etməsin. Mövcud `CLAUDE.md` ilə ziddiyyət yaranarsa əvvəl developer review-u.

```text
Read CLAUDE.md and ATASHGAH_CODE_FIX_PLAN.md in full.

Repository: Terlan14/atashgahai. Verify the actual current branch and working
tree. Treat the audit as a proposed static analysis, not verified runtime results.

For the Issue I specify:
1. Read the live GitHub Issue, relevant files, accepted ADRs, and existing PRs.
2. Map the relevant finding IDs and verify each against the current code.
   Mark findings already fixed, still valid, or needing runtime evidence.
3. Produce a scoped implementation plan: files to change, exact behavior,
   edge cases, test cases, migration/security implications, and acceptance criteria.
   Do not add unrelated features or duplicate existing Issue work.
4. STOP for developer approval before editing, committing, pushing or opening PRs.
5. After approval, create a scoped branch from the approved master baseline,
   implement only the agreed changes, and add regression tests.
6. Run CPU-only tests/lint and applicable config checks. Report actual commands,
   results, failing tests, and untested items. Do not claim GPU tests passed unless
   they were run on an authorized GPU with recorded evidence.
7. Present diff summary and a PR draft linked to the Issue for peer review.
   Never auto-merge, modify repo visibility, spend GPU credits, delete data,
   migrate production collections, or expose secrets without separate approval.

Keep the existing stack. Preserve /ask compatibility unless the approved API
contract explicitly changes it. Use public/synthetic fixtures only. Explain
technical decisions in Azerbaijani and use English code/comments/PR text.

If an Issue is missing or scope conflicts, report the conflict and propose a
minimal follow-up. Do not silently redesign the product.
```

İlk task üçün təklif: `Issue #2` config və local dev scope-u, #8 test foundation ilə koordinasiya. `Issue #3` readiness/LLM API contract, #4/#7 auth/ACL/metadata paralel design; #5 Nurkalam GPU test evidence. Real issue body scope-u üstün tutulur.

## 11. PR report template

```markdown
## Issue / Finding IDs
## Scope and approved plan
## Files changed and why
## Behavior changes / backwards compatibility
## Tests run (exact command + actual result)
## Tests not run and reason
## Security / migration / rollback
## Benchmark evidence (if applicable)
## Remaining blockers and next issue
## Peer review required
```

**Definition of done:** acceptance criteria verified, negative/regression tests pass, actual evidence linked, migration/security risks reviewed and peer approval obtained. Heç bir finding bu sənədin hazırlanması ilə fixed sayılmır.
