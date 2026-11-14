# atashgah-ai — Sprint Implementation Plan

> **Original source:** `atashgah_sprint_plan.docx` (v1.0 · 7 November 2026).
> **Source SHA-256:** `cf9c972381363d32d969e9c4619c5821325c10569bd5ad4da720d7241e5ce7ff`.
> **Conversion:** full extracted document text prepared for Git-based search and reference. Source wording is retained; complex DOCX tables, pagination and line wrapping may look different. The uploaded DOCX/PDF originals are the visual/layout reference.
> **Important:** This is a planning/learning source, not proof of task completion. Current GitHub Issues, PRs, accepted decisions and actual test evidence determine live progress.

---

atashgah-ai | Sprint İcra Planı
Mövcud Local LLM + RAG kod bazası əsasında fayl-fayl development roadmap
ATASHGAH-AI  |  07 noyabr 2026  |  Versiya 1.0

01 | Məqsəd və əhatə
Məqsəd: dövlət qurumları və şirkətlər üçün on-premises, audit edilə bilən, məxfi sənədləri xaricə ötürməyən LLM + RAG platformasını mərhələli şəkildə pilot səviyyəsinə çatdırmaq. İlk release-də tam air-gap quraşdırma ssenarisi hədəflənir.
Mənbə bölgüsü: “Mövcud vəziyyət” aiproject.zip içindəki real koddan; biznes və deployment məqsədi isə 07.11.2026 tarixli dörd səhifəlik ümumi layihə PDF-indəndir. Sprint müddətləri və qəbul meyarları təklifdir; real icra/test statusu deyil.
02 | Baseline — ZIP-də nə mövcuddur?
	Fayl
	Mövcud imkan
	Əsas çatışmazlıq

	backend/main.py
	/health, /upload, /ask; embedder və servislərin startda yaradılması
	Real readiness, upload limitləri, authentication və ayrılmış service layer yoxdur

	backend/config.py
	Env URL-ləri, model adı, chunk 800/100, TOP_K=3
	Centralized validation və runtime config yox

	backend/document_processor.py
	PDF, DOCX, TXT/MD extract; simvol əsaslı chunk
	Səhifə metadata-sı və token-aware chunking yoxdur

	backend/llm_client.py
	OpenAI-compatible vLLM chat client
	Timeout, observability, düşünmə rejimi yoxlaması yoxdur

	backend/vector_store.py
	Collection yaradılması, upsert, dense similarity
	tenant/document metadata, filter, delete/migration yoxdur

	backend/models.py
	Request/response schemas
	Document ID, citation/page metadata və validation genişlənməlidir

	backend/requirements.txt
	8 pinlənmiş Python paketi
	Test/security/config üçün dependency-lər və lock strategiyası yoxdur

	docker-compose.yml
	vLLM, Qdrant, backend xidmətləri
	latest images, uzun 131072 konteks, exposed ports, healthcheck yoxdur

	backend/Dockerfile
	Python 3.11 build və Uvicorn
	Non-root, resource/health hardening tələb olunur

03 | Texniki qərarlar və guardrail-lər
İlkin mərhələdə Java/Spring Boot əlavə edilmir: custom FastAPI pipeline qorunur.
Qwen3.5-27B-FP8, A100 80GB və vLLM uyğunluğu canlı mühitdə təsdiqlənməlidir; sənəddəki konfiqurasiya işləklik zəmanəti deyil.
Start kontekst limiti 8192 token kimi sınaqdan keçirilir; 131072 yalnız VRAM, concurrency və keyfiyyət sınaqlarından sonra artırıla bilər.
RunPod test mühitində tmux istifadə oluna bilər; müştərinin on-prem serverində Docker Compose ayrıca yoxlanmalıdır.
Köhnə Qdrant documents collection silinmir; metadata sxemi üçün yeni collection + migration/rollback hazırlanır.
Pilotdan əvvəl auth və network isolation məcburidir; RAG strict-mode prompting təkbaşına təhlükəsizlik təmin etmir.
Qeyd: model ID, image tag, GPU konfiqurasiyası və lisenziya faktiki build vaxtı ayrıca təsdiqlənməlidir.
S1 | Stabilizasiya və end-to-end doğrulama
Prioritet: P0  |  Təxmini müddət: 1–2 həftə
	Fayl
	Dəyişiklik / implementasiya

	backend/config.py
	Pydantic Settings; chunk_overlap < chunk_size; timeout, max_upload, max_context, model revision

	backend/llm_client.py
	Timeout, retry, empty response, bounded error handling, enable_thinking parametri və latency

	backend/main.py
	/health/live, /health/ready; bounded upload read; startup dependency injection

	docker-compose.yml
	Digest/tag pin; konteks 8192 ilə başlanğıc; GPU/cache volumes; private ports

	backend/requirements.txt
	Dependency compatibility audit; pytest, httpx, pydantic-settings

	backend/tests/test_api.py
	Liveness, readiness=503, invalid upload, mocked /ask

	scripts/smoke_test.sh [yeni]
	Bir sənəd upload → ask → source və response test

Definition of Done / Keçid şərti
☐  Unit testlər GPU-suz işləyir
☐  Qdrant + vLLM + backend canlı smoke test keçir
☐  GPU VRAM, token/s, p50/p95 latency və error log qeyd olunur
Sprint çıxışları
☐  Pull request və kod review qeydi
☐  Test nəticələri və ölçmə logu
☐  README / dəyişiklik jurnalı (decision log)
☐  Növbəti sprintə keçid qərarı
S2 | RAG və Azərbaycan dili keyfiyyəti
Prioritet: P1  |  Təxmini müddət: 2 həftə
	Fayl
	Dəyişiklik / implementasiya

	backend/document_processor.py
	Səhifə nömrəsi və heading/paragraph strukturu ilə extract

	backend/chunker.py [yeni]
	Token-aware, sentence-aware chunk; 256/512/768 sınaqları

	backend/embeddings.py [yeni]
	BGE-M3 reusable encode, batch, dimension, normalization

	backend/vector_store.py
	documents_v2, document_id, page, hash, payload indeks, delete

	backend/retriever.py [yeni]
	Filtered dense retrieval; sonradan hybrid + rerank

	backend/rag_service.py [yeni]
	Context budget, citation mapping, no-answer behavior

	backend/models.py
	SourceChunk-a document_id və page_number əlavə et

	benchmarks/az_questions.jsonl [yeni]
	100–150 sual, ground truth, source və abstention cases

	benchmarks/evaluate.py [yeni]
	Recall@k, citation accuracy, groundedness, no-answer accuracy

Definition of Done / Keçid şərti
☐  Orijinal baseline ilə A/B nəticələri sənədləşdirilir
☐  Mənbə və səhifə göstərilir
☐  Sənəddə olmayan cavabların uydurulması azaldılır; hədəf hədləri əvvəlcədən təyin edilir
Sprint çıxışları
☐  Pull request və kod review qeydi
☐  Test nəticələri və ölçmə logu
☐  README / dəyişiklik jurnalı (decision log)
☐  Növbəti sprintə keçid qərarı
S3 | Təhlükəsizlik və məlumat izolə edilməsi
Prioritet: P1  |  Təxmini müddət: 2 həftə
	Fayl
	Dəyişiklik / implementasiya

	backend/security.py [yeni]
	API key və ya müəssisə IdP ilə auth, RBAC, user context

	backend/main.py
	Protected endpoints, upload limits, content-type və extension yoxlanması

	backend/vector_store.py
	tenant_id filter server-side; tenant-scoped delete

	backend/models.py
	Tenant/document auth metadata; idempotent IDs

	backend/llm_client.py
	Untrusted document delimiters, structured prompt, injection evaluations

	docker-compose.yml
	Qdrant və vLLM yalnız private network; secret injection

	backend/tests/test_security.py [yeni]
	Unauthorized, cross-tenant, oversized upload, injection tests

Definition of Done / Keçid şərti
☐  Cross-tenant testləri 100% keçməlidir
☐  Auth olmadan /upload və /ask 401/403
☐  Məxfi sənəd məzmunu tətbiq loguna yazılmır
Sprint çıxışları
☐  Pull request və kod review qeydi
☐  Test nəticələri və ölçmə logu
☐  README / dəyişiklik jurnalı (decision log)
☐  Növbəti sprintə keçid qərarı
S4 | Offline deployment və reproducibility
Prioritet: P1  |  Təxmini müddət: 2–3 həftə
	Fayl
	Dəyişiklik / implementasiya

	backend/Dockerfile
	Non-root, fixed runtime, immutable builds

	backend/.dockerignore
	Models, secrets, env, git, test caches istisna

	docker-compose.yml
	Healthcheck, restart, volume və network, pin edilmiş image

	.env.example [yeni]
	Secrets olmayan config şablonu

	deployment/install.sh [yeni]
	Offline import/load + compose up

	deployment/verify-assets.sh [yeni]
	SHA256 manifest, model checksum, image provenance

	deployment/backup.sh [yeni]
	Qdrant snapshot + restore yoxlaması

	docs/install.md [yeni]
	Runbook, minimum GPU/hardware, rollback

	README.md [yeni]
	Developer quickstart, architecture, env settings

Definition of Done / Keçid şərti
☐  Təmiz on-prem GPU serverdə internet olmadan qalxır
☐  Snapshot restore və rollback test edilib
☐  GPU/no-internet və model license acceptance sənədləşdirilib
Sprint çıxışları
☐  Pull request və kod review qeydi
☐  Test nəticələri və ölçmə logu
☐  README / dəyişiklik jurnalı (decision log)
☐  Növbəti sprintə keçid qərarı
S5 | Model evaluation və seçimli fine-tuning
Prioritet: P2  |  Təxmini müddət: 2–3 həftə
	Fayl
	Dəyişiklik / implementasiya

	benchmarks/evaluate.py
	Qwen 3.5 vs Qwen 2.5, with/without RAG

	training/prepare_dataset.py [yeni]
	Train/dev/test ayırımı, PII sanitization, dedup

	training/train_lora.py [yeni]
	Kiçik modeldə ilkin QLoRA; checkpoint/seed tracking

	training/compare_models.py [yeni]
	Base vs adapter, accuracy/latency regression

	training/config.yaml [yeni]
	LoRA rank, batch, learning rate, max tokens

	training/README.md [yeni]
	GPU run, logs, reproducibility and adapter deploy

Definition of Done / Keçid şərti
☐  Fine-tuning yalnız eval ilə əsaslandırılır
☐  Test dataset təlimə qarışmır
☐  Adapter modeldən pisdirsə deploy edilmir
Sprint çıxışları
☐  Pull request və kod review qeydi
☐  Test nəticələri və ölçmə logu
☐  README / dəyişiklik jurnalı (decision log)
☐  Növbəti sprintə keçid qərarı
S6 | Pilot və support əməliyyatları
Prioritet: P2  |  Təxmini müddət: 2–3 həftə
	Fayl
	Dəyişiklik / implementasiya

	monitoring/ [yeni]
	Latency, errors, token usage, GPU metrics

	audit/ [yeni]
	Sorğu ID, sənəd əməliyyatı, istifadəçi və dəyişiklik audit izi

	deployment/rollback.sh [yeni]
	Pinned image + config rollback

	docs/security.md [yeni]
	Data flows, threat model, key management

	docs/operations.md [yeni]
	SLA, backup, restore, maintenance, incident

	docs/pilot-acceptance.md [yeni]
	Customer UAT and signoff checklist

Definition of Done / Keçid şərti
☐  Pilot UAT və qəbul protokolu tamamlanıb
☐  Monitoring/alerts əməliyyat komandasına təqdim edilib
☐  Backup və incident tabletop məşqi keçirilir
Sprint çıxışları
☐  Pull request və kod review qeydi
☐  Test nəticələri və ölçmə logu
☐  README / dəyişiklik jurnalı (decision log)
☐  Növbəti sprintə keçid qərarı
04 | Prioritetlər və asılılıqlar
	Ardıcıllıq
	Şərt
	Qeyd

	S1 → S2
	E2E RAG + stabil runtime
	GPU çatışmazlığı olarsa mock və kiçik model fallback

	S2 → S3
	Baseline benchmark və metadata sxemi
	Müştəri datasından əvvəl tenant/security dizaynı

	S3 → S4
	Auth, filter və port izolə edilməsi
	Public pilot deployment yox

	S4 → S5
	Deploy reproducible, eval mövcud
	Fine-tuning məhsulun bloklayıcısı deyil

	S5 → S6
	Keyfiyyət regression yoxdur
	LoRA optional; baza model kifayət edə bilər

05 | Risk reyestri
	Risk
	Təsir
	Azaltma

	A100 80GB əlçatan deyil
	Yüksək
	Smoke testləri GPU-suz/kiçik modeldə; FP8 uyğunluğu ayrıca təsdiq

	Qwen/vLLM versiya uyğunsuzluğu
	Yüksək
	Official recipe, pin, GPU integration test

	Azərbaycan dili nəticəsi zəifdir
	Yüksək
	Gold dataset, retrieval tuning, A/B

	Sənəd cavabında hallüsinasiya
	Yüksək
	No-answer, citation checks, eval

	Müştəri məlumatı qarışır
	Kritik
	Per-tenant isolation, access tests

	Offline aktivlər çatışmır
	Yüksək
	Manifest, checksums, dry-run

	GPU hesabı artır
	Orta
	Job budget, auto-shutdown, checkpoints

06 | İlk iş sessiyası — konkret başlanğıc
Git branch: feat/sprint-1-stabilization yaradılır; göndərilən ZIP təmiz baseline kimi saxlanır.
Runtime compatibility matrix tərtib edilir (GPU, driver, CUDA, vLLM, model ID, quantization).
config.py settings refaktoru + unit tests edilir.
llm_client.py thinking/timeout/error handling və mock test edilir.
main.py health/readiness/upload validation edilir; lokal pytest çalışdırılır.
RunPod üzərində E2E smoke test yalnız bundan sonra icra olunur; nəticələr README-yə yazılır.
Təhlükəsizlik: RunPod Network Volume-dakı /workspace/aiproject, /workspace/qdrant_bin və /workspace/qdrant_data qovluqlarının üzərində köhnə datanı silən əmrlər icra edilmir. Snapshot/backup alınmadan migration edilmir.
atashgah-ai  •  Internal working document
