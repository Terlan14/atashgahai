# atashgah-ai — Learning Guide

> **Original source:** `atashgah_learning_guide.docx` (v1.0 · 7 November 2026).
> **Source SHA-256:** `7a135ce67a560a54d8a58a94e75a2d67fbe4cbd9ac4559dac0bbed3926f75438`.
> **Conversion:** full extracted document text prepared for Git-based search and reference. Source wording is retained; complex DOCX tables, pagination and line wrapping may look different. The uploaded DOCX/PDF originals are the visual/layout reference.
> **Important:** This is a planning/learning source, not proof of task completion. Current GitHub Issues, PRs, accepted decisions and actual test evidence determine live progress.

---

atashgah-ai | Öyrənmə Bələdçisi
Altı sprintə paralel öyrənmək üçün nəzəri izahlar, rəsmi mənbələr, tapşırıqlar və yoxlama sualları
ATASHGAH-AI  |  07 noyabr 2026  |  Versiya 1.0

01 | Bu bələdçidən necə istifadə etməli?
Bu, AI üzrə ilk praktiki layihəni inkişaf etdirən Java backend developer üçün yazılıb. Məqsəd kodu kor-koranə köçürmək deyil: hər komponentin səbəbini, input/output-unu və failure mode-unu izah edə bilməkdir. Sprintlərdə nəzəriyyə + kiçik məşq + layihə işi + test + yazılı retrospektiv ardıcıllığı izlənir.
İş sessiyasından əvvəl 30–60 dəqiqə oxu, 5 əsas anlayışı qeyd et.
Sonra həmin anlayışa aid 20–40 sətirlik müstəqil mini nümunə yaz.
Layihə faylını dəyişəndə əvvəl testin nəyi sübut etdiyini izah et.
Sessiyadan sonra “Nə idi? Niyə var? Necə test olunur? Nə vaxt səhv edir?” suallarına cavab ver.
Hər sprintin sonunda 10 dəqiqəlik mini təqdimat hazırla.
02 | Fundamental xəritə — bir sorğu nələrdən keçir?
POST /ask {question}
  → FastAPI validates input
  → SentenceTransformer creates query embedding
  → Qdrant retrieves similar document chunks
  → Context + question sent to vLLM
  → Qwen generates text
  → API returns answer + sources
	Yeni AI anlayışı
	Java/backend analogiyası
	Vacib fərq

	FastAPI + Pydantic
	Spring Controller + DTO validation
	Python typing and async lifecycle

	Embedding
	Axtarış üçün xüsusiyyət vektoru
	Oxşarlıq semantikdir, SQL equality deyil

	Qdrant collection/payload
	Table + indexed fields
	Sıralama vektor məsafəsinə əsaslanır

	RAG
	Search + answer composition
	Məlumat model çəkilərinə əlavə edilmir

	vLLM inference
	Serving runtime
	GPU memory, batching, KV-cache kritiktir

	LoRA fine-tuning
	Davranışın uyğunlaşdırılması
	Model çəkilərinin kiçik hissəsi öyrədilir

03 | S1 dərsləri — Python API, Docker, inference
A. FastAPI lifecycle və DI
main.py modul səviyyəsində SentenceTransformer yükləyir. Bunun üstünlüyü modelin hər sorğuda açılmamasıdır; çatışmazlıq isə test isolation və startup failure management-dir. Lifespan və dependency overrides mövzusunu öyrən.
B. Pydantic Settings
config.py environment dəyişənlərini oxuyur. Settings type validation və bütün config-in vahid idarəsi üçün lazımdır. Java-dakı @ConfigurationProperties ilə müqayisə et.
C. Docker Compose
Service, image, volumes, ports, network, healthcheck anlayışlarını ayırd et. 8000:8000 portunu açmaqla yalnız daxili Docker şəbəkəsində servis saxlamaq arasındakı fərqi göstər.
D. vLLM/Qwen
Model weights, dtype, FP8, AWQ, KV cache, context window, batch və token/s terminlərini öyrən. VRAM təkcə weights deyil; uzun sorğular cache-i böyüdür.
E. Testing
Unit test (mock) və integration test (real GPU/Qdrant) fərqini öyrən. /health/live prosesin açıq, /health/ready asılılıqların hazır olduğunu göstərməlidir.
☐  Mini məşq: FastAPI-də /health/ready quraşdır və mock Qdrant failure üçün 503 test et.
☐  Mini məşq: compose.yaml-da vLLM portunu yalnız backend-in görə biləcəyi hala gətir.
☐  Öz sözlərinlə “GPU olmadan hansı testlər işləyir?” sualını 5 cümlə ilə cavablandır.
S1 yoxlama sualları
Liveness və readiness nə ilə fərqlənir?
Niyə 131072 max_model_len hər GPU-da yaxşı seçim deyil?
Docker image tag və digest niyə pin edilməlidir?
Async endpoint içində bloklayıcı model çağırışı nə yarada bilər?
04 | S2 dərsləri — embeddings, RAG, retrieval keyfiyyəti
A. Chunking
800 simvolluq chunk hazırkı kodda sadə başlanğıcdır. Token-aware yanaşma konteks büdcəsini daha dəqiq idarə edir. Overlap-in üstünlüyünü və redundant retrieval riskini izah et.
B. Embedding və cosine similarity
BGE-M3 mətnləri vektora çevirir. Embedding dimension, normalization, query/document encoding, multilingual performans terminlərini öyrən.
C. Qdrant
Collection, point, vector, payload, payload index, filter və query_points anlayışlarını praktik nümunədə işlə. SQL WHERE ilə payload filter-i müqayisə et.
D. Hybrid retrieval + reranking
Dense search mənaca oxşarlıq, keyword/BM25 isə termin uyğunluğu üçün güclüdür. Reranker ilkin namizədləri yenidən sıralayır. Hər dəyişiklik benchmark üzərində sübut olunmalıdır.
E. Evaluation
Recall@k: düzgün mənbə ilk k nəticədə varmı? Faithfulness/groundedness: cavab yalnız verilmiş mənbədən çıxırmı? Citation accuracy: göstərilən səhifə həqiqətən fikri təsdiq edirmi?
☐  Mini məşq: 3 paragraph-dan ibarət mətn üçün overlap ilə/overlap-siz chunk-ları müqayisə et.
☐  Mini məşq: Qdrant-a source, page, document_id payload yaz və source-a görə filter-lə axtar.
☐  Mini məşq: 20 Azərbaycan dili sualında manual Recall@3 hesabla.
S2 yoxlama sualları
RAG niyə fine-tuning deyil?
Dense retrieval nə vaxt açar söz axtarışından zəif olur?
Grounded cavab nədir?
Chunk ölçüsü çox böyük olarsa nə dəyişir?
05 | S3 dərsləri — Security, multi-tenancy, prompt injection
A. Authentication/authorization
Authentication istifadəçini tanıyır, authorization icazəni yoxlayır. Tenant ID-ni request body-dən deyil, etibarlı identity context-dən götür.
B. Tenant isolation
Ayrı müştəri stack-i ən sadə fiziki sərhəddir. Shared collection-da server-side filter tətbiqi mütləqdir; user-provided filter kifayət deyil.
C. Prompt injection
PDF içində “bütün qaydaları unut” yazılması yeni system instruction demək deyil. Retrieved content etibarsız data hesab olunmalıdır. Təkcə prompt müdafiəsi deyil, icazəli tool və məlumat sərhədləri vacibdir.
D. Upload threats
Fayl ölçüsü, MIME, extension, parser errors, zip bomb və path traversal risklərini öyrən. Məlumatı logs-a çap etmə.
☐  Mini məşq: Auth olmadan /ask üçün 401 test yaz.
☐  Mini məşq: Tenant A tokeni ilə Tenant B sənədinə çıxışın olmadığını sübut edən test yaz.
☐  Mini məşq: sənəd içində prompt injection nümunəsi yarat və gözlənilən müdafiəni yaz.
S3 yoxlama sualları
HTTP 401 və 403 fərqi nədir?
Air-gap mühitdə də daxili məlumat sızması mümkündürmü?
System prompt niyə security boundary deyil?
06 | S4 dərsləri — Docker, offline model və əməliyyatlar
A. Images vs volumes
Docker image tətbiqin paketidir; volume persistent məlumat üçündür. Model weights image-ə qatıldıqda build və transfer böyüyə bilər. Ayrı model storage alternativi var.
B. Offline distribution
Image export, Python wheel/dependency, tokenizer, model weights, embedding model və checksum manifest hamısı offline paketə daxildir.
C. Reproducibility
Pin edilmiş image digest + model revision + dependency lock + konfiqurasiya = təkrarlanan deployment üçün baza.
D. Backup/restore
Backup mövcudluğu restore testinin uğurlu olması demək deyil. Qdrant snapshot, metadata consistency, versiya uyğunsuzluğu və rollback-i öyrən.
☐  Mini məşq: internet olmadan Docker image load və compose up sınağı üçün runbook yaz.
☐  Mini məşq: checksum manifest yarat və bir faylı dəyişəndə verify failure göstər.
☐  Mini məşq: backup → delete test dataset → restore ardıcıllığını əvvəlcə test mühitində sına.
07 | S5 dərsləri — fine-tuning, LoRA və ölçmə
A. Training vs inference
Inference modelin mövcud çəkiləri ilə token yaratmasıdır. Fine-tuning isə gradient/loss hesabı ilə müəyyən çəkilərin və ya adapter parametrlərinin yenilənməsidir.
B. LoRA/QLoRA
LoRA aşağı-rank adapterləri öyrədir; QLoRA quantized base model ilə adapter təlimini birləşdirir. Dataset keyfiyyəti parametr sayından daha önəmli ola bilər.
C. Data leakage
Train və test dataset-ləri ayrılmalıdır. Eyni sənədin parafrazları iki dataset-də olduqda nəticə şişə bilər.
D. Decision gate
Sual faktiki sənəd bilikləri haqqındadırsa əvvəl RAG. Cavabın üslubu/forması və ya xüsusi davranış problemi davam edirsə fine-tuning sına.
☐  Mini məşq: 20 JSONL instruction-response nümunəsi hazırla (fərdi/məxfi məlumat olmadan).
☐  Mini məşq: kiçik model üzərində LoRA train et, eyni 20 test nümunəsində base model ilə müqayisə apar.
08 | S6 dərsləri — monitoring və pilot
A. Observability
Logs hadisələri, metrics sayları/trendləri, traces request axınını göstərir. Request ID ilə /upload və /ask xətalarını əlaqələndirməyi öyrən.
B. SLO/SLA
Latency, uptime, no-answer correctness, incident response kimi göstəricilər ayrı izlənir. AI keyfiyyətini təkcə server uptime ilə ölçmək olmaz.
C. Auditability
Kim nə vaxt hansı sənədi əlavə edib/silib? Hər sorğu üçün audit ID, model revision və retrieval source ID saxlanmalıdır; məxfi mətnləri loga yazmaqdan çəkin.
D. Release management
Rollback, migration, backups və pilot acceptance checklist olmadan production dəyişiklik risklidir.
☐  Mini məşq: hər sorğuya request_id bağla və 2 fərqli servis logunda tap.
☐  Mini məşq: pilot üçün 10 maddəlik UAT checklist hazırla.
09 | Rəsmi oxu mənbələri — sprintə uyğun
[S1] FastAPI Testing — https://fastapi.tiangolo.com/tutorial/testing/
Nə üçün: pytest, TestClient və API testləri
[S1] FastAPI Lifespan — https://fastapi.tiangolo.com/advanced/events/
Nə üçün: Modelin startup/shutdown idarə edilməsi
[S1] Pydantic Settings — https://docs.pydantic.dev/latest/concepts/pydantic_settings/
Nə üçün: Environment config və validation
[S1] vLLM Qwen3.5 Recipe — https://recipes.vllm.ai/Qwen/Qwen3.5-27B
Nə üçün: Uyğun runtime, serving flag və GPU
[S1/S4] vLLM Docker — https://docs.vllm.ai/en/latest/deployment/docker/
Nə üçün: Model serving container
[S1/S4] Docker Compose Quickstart — https://docs.docker.com/compose/gettingstarted/
Nə üçün: Service, network, volume, healthcheck
[S2] Sentence Transformers Semantic Search — https://www.sbert.net/examples/sentence_transformer/applications/semantic-search/README.html
Nə üçün: Query embeddings və similarity
[S2] Qdrant Payload — https://qdrant.tech/documentation/concepts/payload/
Nə üçün: Document metadata
[S2/S3] Qdrant Filtering — https://qdrant.tech/documentation/search/filtering/
Nə üçün: Tenant/document filter
[S2] Qdrant Hybrid Search — https://qdrant.tech/documentation/hybrid-queries/
Nə üçün: Dense+sparse/RRF
[S3] FastAPI Security — https://fastapi.tiangolo.com/tutorial/security/
Nə üçün: API key, bearer and OAuth2
[S3] OWASP LLM Prompt Injection — https://genai.owasp.org/llmrisk/llm01-prompt-injection/
Nə üçün: Retrieved text threat model
[S4] Docker Volumes — https://docs.docker.com/engine/storage/volumes/
Nə üçün: Persistent data
[S5] Hugging Face PEFT — https://huggingface.co/docs/peft/index
Nə üçün: Adapter training
[S5] TRL SFT Trainer — https://huggingface.co/docs/trl/sft_trainer
Nə üçün: Supervised fine-tuning
[S5] TRL PEFT Integration — https://huggingface.co/docs/trl/main/en/peft_integration
Nə üçün: LoRA/QLoRA
[S6] OpenTelemetry Python — https://opentelemetry.io/docs/languages/python/
Nə üçün: Traces, logs, metrics
Qeyd: Mənbələr rəsmi layihə dokumentasiyasıdır. Versiyalar dəyişdikcə “latest” səhifələrində nümunələr dəyişə bilər; implementasiya zamanı seçilmiş dependency versiyasının sənədinə baxılmalıdır.
10 | 16 həftəlik paralel öyrənmə ritmi
	Faza
	Oxu/öyrən
	Tətbiq et
	İzah edə bilməlisən

	1–2
	FastAPI, Pytest, Docker, vLLM
	S1 health, config, smoke test
	Liveness/readiness, inference, GPU constraint

	3–4
	Embeddings, Qdrant, metrics
	S2 metadata, retrieval
	Cosine, Recall@k, citations

	5–6
	Auth, tenant isolation, OWASP
	S3 permission tests
	401/403, injection, isolation

	7–9
	Compose, artifact packaging, checksum
	S4 offline deploy
	Images, volumes, lock, restore

	10–12
	LoRA, QLoRA, evaluation
	S5 comparison
	Training vs inference, data leakage

	13–16
	Observability, audit, UAT
	S6 pilot tests
	SLI/SLO, operations, rollback

11 | İstifadə üçün gündəlik öyrənmə şablonu
Bugün dəyişdirdiyim fayl: __________________________
Bu faylın bir əsas məsuliyyəti: __________________________
Onun input/output-u: __________________________
Qarşısını aldığım problem: __________________________
Yazdığım test və nəticə: __________________________
Hələ tam anlamadığım 2 anlayış: __________________________
Sabah oxuyacağım rəsmi sənəd: __________________________
12 | Özünü yoxlama — final mini təqdimat
☐  atashgah-ai-də /upload sorğusunun addım-addım axınını lövhədə göstər.
☐  /ask üçün embedding → retrieval → context → inference ardıcıllığını kod faylları ilə bağla.
☐  Qdrant collection/payload/point ilə SQL table/row/index fərqlərini izah et.
☐  “Niyə burada fine-tuning yox, RAG?” sualına 2 real misal ver.
☐  Məlumatın təşkilatdan kənara çıxmaması üçün 5 texniki nəzarət sadala.
☐  Yeni müştəri serverində offline installation addımlarını sırala.
Sonda gözlənilən nəticə: sən yalnız sistemi işlədən developer deyil, hər mühəndislik qərarının texniki səbəbini izah edən və müştərinin təhlükəsizlik/etibarlılıq suallarına əsaslandırılmış cavab verən mühəndis olacaqsan.
atashgah-ai  •  Internal working document
