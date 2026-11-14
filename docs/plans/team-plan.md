# atashgah-ai — Two-person Team Plan

> **Original source:** `atashgah_team_plan.docx` (v2.0 · 8 November 2026).
> **Source SHA-256:** `932ddde3fc457a5ddb4f00b1760d0ac949c590df3b0a4b6348b9e87a0a3dfe37`.
> **Conversion:** full extracted document text prepared for Git-based search and reference. Source wording is retained; complex DOCX tables, pagination and line wrapping may look different. The uploaded DOCX/PDF originals are the visual/layout reference.
> **Important:** This is a planning/learning source, not proof of task completion. Current GitHub Issues, PRs, accepted decisions and actual test evidence determine live progress.

---

atashgah-ai – 2 nəfərlik icra planı, yenilənmiş

ATASHGAH-AI  /  TEXNİKİ İCRA PLANI
ATASHGAH-AI
İki nəfərlik icra planı
GitHub, texnologiyalar və deployment
YENİLƏNMİŞ VERSİYA 2.0  •  8 NOYABR 2026
Mövcud Local LLM + RAG prototipindən pilot üçün idarə edilə bilən on-premises AI platformasına keçid.

	Komanda
	Əsas məsuliyyət

	Tərlan
	Backend, security, ingest, deployment, UI

	Nurkalam
	Model, vLLM/GPU, RAG, evaluation və retrieval

Bu versiyada nə dəyişdi?
GitHub private repository, PR/review qaydası, CI, gitignore və CODEOWNERS əlavə edildi.
Mövcud ZIP-də Compose faylının olduğu, lakin GPU serverdə təsdiqlənmədiyi qeyd edildi.
Plan mövcud backend/*.py fayllarından yeni modul strukturuna mərhələli refaktorinq kimi quruldu.
Model müqayisəsi erkən mərhələyə (5–6-cı həftə) keçirildi; LoRA pilot yolundan çıxarıldı.
G1 üçün prototip smoke test və S2 üçün yeni ingest pipeline ayrıca müəyyən edildi.
ACL sxemi, offline təhlükəsizlik, müştəri məlumatları və proqram kodu ayrıldı.
Texnologiya/versiya reyestri, cihaz və proqram qurulum siyahısı, ilk həftənin checklist-i əlavə edildi.
Əsas material: 08.11.2026 tarixli 6 səhifəlik “atashgah-ai: 2 nəfərlik icra planı”; status yoxlaması: aiproject.zip daxilindəki kod və docker-compose.yml. Bu sənəd roadmap-dır, tamamlanmış implementasiya hesabatı deyil.


1. Məqsəd, sərhədlər və təsdiqlənmiş başlanğıc
Məqsəd: dövlət və korporativ müştərilər üçün lokal/on-premises LLM + RAG qurğusu; məlumat suverenliyi, izaholunan mənbələr, giriş hüquqları, offline installation və təkrarlana bilən deployment. İlk pilotda tam multimodal sistem, OCR platforması və LoRA tələb olunmur; sənəd tipləri pilot korpusuna görə seçilir.
1.1. Faktiki ZIP auditindən başlanğıc vəziyyəti
	Sahə
	Arxivdə fakt
	Qalan iş

	Kod
	FastAPI: /health, /upload, /ask; config.py, document_processor.py, vector_store.py, llm_client.py, models.py
	API kontraktı, test, auth, validation, mənbə metadata

	Embedding
	SentenceTransformer("BAAI/bge-m3")
	Hazırda yalnız dense embedding; hybrid üçün ayrıca sparse pipeline

	Retrieval
	Qdrant documents collection; payload: text, source
	document_id, ACL, page_number, filtered query; v2 migration

	Deployment
	docker-compose.yml VAR; vLLM və Qdrant :latest, GPU runtime; açıq portlar
	GPU VM test, pin/digest, secrets, internal networks, offline image-lər

	Model
	Kodda Qwen3.5-27B-FP8; real A100 BF16/AWQ deployment təsdiqlənməyib
	GPU/format/model compatibility matrix və smoke test

	Test və UI
	ZIP-də test faylı və frontend yoxdur
	CPU-only CI, mini UI, streaming və UAT

Başlanğıc arxiv checksum (SHA-256): 844ae6a45e5f6df00d62d9ffe1fdbcee100477f65cce613574786b8907298d6b
1.2. Dəyişməz məhsul prinsipləri
Kodun GitHub-da private saxlanması, müştəri sənədlərinin isə GitHub-a və RunPod-a göndərilməsi demək deyil.
RunPod yalnız icazəli/sintetik/açıq data ilə development testləri üçündür; real müştəri məlumatları üçün ayrıca hüquqi və texniki icazə lazımdır.
Sənədə giriş hüququ retrieval-dən əvvəl server tərəfində tətbiq edilir; strict prompting təhlükəsizlik tədbiri deyil.
Model checkpoint-i və deployment versiyaları sabitləşdirilir; offline qurğu üçün runtime internet tələbi olmamalıdır.
2. Komanda qaydası və qərar mexanizmi
	Mövzu
	Tərlan
	Nurkalam
	Birləşmə/razılıq

	API + autentifikasiya
	Owner
	Reviewer
	OpenAPI PR

	Ingest + metadata
	Owner
	Consumer/reviewer
	Schema-v2 PR

	Embedding + retrieval
	Reviewer
	Owner
	Eyni schema-v2 ilə

	vLLM + GPU
	Consumer
	Owner
	Release matrisi

	Compose + offline
	Owner
	GPU acceptance
	Birgə smoke

	Evaluation + model
	Consumer
	Owner
	ADR + benchmark

	UI + UAT
	Owner
	Cavab keyfiyyəti
	Birgə demo

Həftəlik iş rejimi: bazar ertəsi 30 dəq plan; cümə 30–45 dəq integration demo; gündəlik asynchronous issue/PR statusu. Mübahisəli seçimlər ADR ilə həll edilir. Açıq bloklayıcı məsələ 1 iş günü ərzində issue-da göstərilir.


3. GitHub: iki nəfər üçün iş axını
Bir private GitHub repository (atashgah-ai) və hər əməkdaşın öz hesabı ilə giriş hüququ. Kod orada saxlanılır; modellər, checkpoint-lər, qdrant_data, .env, API key, müşahidə logları və müştəri sənədləri repoya daxil edilmir. Proqramın məxfi şərtləri varsa self-hosted Git alternativi ayrıca qiymətləndirilir.
3.1. İlk gün quraşdırılacaq GitHub obyektləri
Private repository + iki collaborator; mümkün olduqda organization-owned repository və 2FA.
main — həmişə yoxlanmış qol; feature/* və fix/* — qısaömürlü iş qolları; ayrıca develop branch ilk mərhələdə lazım deyil.
Issues + GitHub Projects board: Backlog / Ready / In progress / Review / Done; M0, T1–T6, N1–N8 labels.
Pull Request template: məqsəd, dəyişən fayllar, test sübutu, migration, data riski, rollback.
Branch protection/ruleset: main üçün PR, digər əməkdaşdan 1 review, required CI checks, force-push qadağası (hesab planının imkanlarını yoxlayın).
CODEOWNERS tövsiyə edilir, amma iki nəfərlik komandada kod sahibinin öz PR-ını təsdiqləməsi mümkün olmadığı üçün “digər şəxsdən review” qaydası ayrıca tələb edilir.
GitHub Actions CPU-only: ruff format/lint, pytest unit, dependency audit, Docker Compose config; GPU testi ayrıca manual/staging serverdə.
Dependabot və ya müntəzəm security updates; secret scanning mümkün olduqda aktiv.
3.2. Git iş axını — hər tapşırıq üçün
	git clone <PRIVATE_REPO_URL>
cd atashgah-ai
git switch -c feature/T1-config-validation
# kod + testlər
git add .
git commit -m "feat(config): validate runtime settings"
git push -u origin feature/T1-config-validation
# GitHub-da PR açılır → CI → digər əməkdaş review → squash merge

GitHub private branch protection və CODEOWNERS imkanları abunəlik/hesab növünə görə dəyişə bilər; qoruma aktiv olmasa belə PR review komanda qaydası kimi tətbiq edilir.
3.3. Minimum repository sənədləri
	Fayl
	Nə üçün lazımdır

	README.md
	Quraşdırma, arxitektura, local/test/production işə salınması

	.gitignore və .dockerignore
	Secrets, model çəkiləri, cache və runtime data-nın xaric edilməsi

	.env.example
	Secrets olmadan konfiqurasiya şablonu

	.github/workflows/ci.yml
	PR üçün CPU-only avtomatik yoxlamalar

	.github/PULL_REQUEST_TEMPLATE.md
	Eyni test və review checklist-i

	.github/CODEOWNERS
	Sahiblik və reviewer təyinatı

	docs/api/openapi.yaml və docs/adr/
	Ortaq API müqaviləsi və texniki qərarlar

	docs/security/threat-model.md
	Threat model, trust boundaries, data axınları

	pyproject.toml və lock/constraints
	Ruff/pytest parametrləri və təkrarlana bilən dependency siyahısı

4. Lokal və GPU mühitində nə quraşdırılmalıdır?
	Mühit
	Zəruri alətlər
	Qeyd

	Hər iki developer PC-si
	Git; VS Code/PyCharm; Python 3.11 (mövcud Dockerfile bazası); virtualenv/uv; Docker Engine/Desktop + Compose plugin
	Windows üçün WSL2 tövsiyə; virtualizasiya və komanda lisenziyasını yoxlayın

	Local tests
	pytest; Ruff; pre-commit (istəyə bağlı); curl/HTTPie; Qdrant + mock LLM Docker Compose
	GPU-suz testlər məcburidir; real model lazım deyil

	AI/Model developer
	Hugging Face CLI; PyTorch; vLLM; sentence-transformers / FlagEmbedding; benchmark runner
	Konkret versiyalar GPU testindən sonra pin olunur

	GPU server
	NVIDIA driver; CUDA compatibility; NVIDIA Container Toolkit; Docker + Compose plugin; yeterli disk/RAM
	RunPod pod tmux testindən ayrı; GPU access docker compose ilə təsdiqlənir

	Offline müştəri
	Bütün model + embed weights; container image tar/OCI; wheels/lockfile; install/verify scripts
	Heç bir runtime download və ya dış telemetry tələb olunmamalıdır

4.1. İlk quraşdırma yoxlama komandaları
	git --version
python --version
docker --version
docker compose version
# GPU hostda:
nvidia-smi
docker run --rm --gpus all <PINNED_CUDA_TEST_IMAGE> nvidia-smi

Son komanda yalnız NVIDIA driver + container toolkit hazır olan GPU hostda işləməlidir. Test image konkret versiya/digest ilə seçilməlidir.


5. Texnologiya reyestri və versiya siyasəti
Sənəddə istifadə olunan bütün əsas texnologiyalar qeyd olunmalıdır; lakin həm hazır istifadədə olanları, həm namizədləri, həm də gələcək opsiyaları fərqləndirməliyik. “Latest” versiyasını production siyasəti kimi yazmırıq.
	Lay / texnologiya
	Status
	Versiyalaşdırma və qərar

	Python + FastAPI + Pydantic
	Mövcud
	Python 3.11 baseline; FastAPI/Pydantic vahid requirements/lock ilə

	Uvicorn + OpenAI-compatible client
	Mövcud
	vLLM lokal endpoint; timeout, retry, streaming

	Qwen3.5-27B / Qwen2.5 və alternativ
	Namizəd
	BF16/AWQ/FP8 variantları hardware testindən sonra seçilir

	vLLM
	Mövcud/yenilənəcək
	Qwen3.5 recipe minimum ≥0.17.0; praktik pinned build testlə seçilir

	BGE-M3 + sentence-transformers
	Mövcud dense
	Hybrid istənərsə FlagEmbedding sparse çıxışı ayrıca implementasiya

	Qdrant
	Mövcud
	V2 payload + ACL filter + index + snapshot/migration

	PyPDF, python-docx
	Mövcud
	PDF/DOCX/TXT/MD; page metadata və extraction QA

	Docker + Compose + NVIDIA Toolkit
	Compose hazır, test yoxdur
	GPU-host install və offline release

	Git / GitHub Issues + PR + Actions
	Yeni, M0
	Private repo; required CPU tests; GPU staging manual

	pytest, Ruff, pip-audit
	Yeni, M0/T1
	Test, lint, dependency CVE checks; CI

	UI: Streamlit və ya React
	Qərar lazımdır
	Mini pilot UI; streaming, sənəd mənbə və səhifə

	OCR: Tesseract/PaddleOCR və s.
	Pilotdan kənar, risk əsaslı
	Pilot skan PDF tələb edərsə prioritet yenilənir

	LoRA/QLoRA + PEFT/TRL
	İxtiyari, pilotdan sonra
	Yalnız eval əsaslandırarsa; ayrıca GPU və data qaydası

5.1. Qwen və GPU barədə düzəliş
Model adındakı “27B × 2 bayt = 54 GB” yalnız çox kobud çəki təxminidir; tam checkpoint və serving yaddaşı bununla məhdudlaşmır. Rəsmi vLLM resepti BF16 üçün fərqli hardware və yaddaş şərtləri göstərir. A100 80GB-da BF16, FP8 və kvantlaşdırılmış variantlar “hazır işləyir” kimi yox, test ediləcək hipotezlər kimi qeyd olunur. İlk test 4K/8K kontekst, 1 paralel sorğu, sonra 2 və 4 paralel sorğu ilə ölçüləcək.
Qwen reseptindəki minimum versiya başlanğıcdır; model kartı ilə ziddiyyət olduqda konkret image + model revision + driver + CUDA kombinasiyası test edilərək pin olunur. “--language-model-only” kimi seçimlər istifadə olunan model build-i dəstəklədikdə tətbiq edilir.
5.2. RAG üçün texniki dəqiqləşdirmə
BGE-M3 dense, sparse və multi-vector imkanlarına malikdir. Lakin mövcud kod SentenceTransformer.encode() çağırışı ilə yalnız dense vektor yaradır. “Hybrid search hazırdır” demək düzgün deyil; sparse vektor/lexical output, Qdrant named vectors və fusion/reranking ayrıca inkişaf tapşırığıdır.


6. Kod xəritəsi: mövcud fayldan hədəf modula
	Mövcud ZIP
	İlk dəyişiklik
	Gələcək yerləşmə / owner

	backend/main.py
	API split etmədən validation, readiness, auth, test; sonra routes
	backend/api/routes/ — Tərlan

	backend/config.py
	Pydantic Settings, timeout, model seçimi, safe defaults
	backend/core/config.py — Tərlan

	backend/models.py
	OpenAPI, source/page, user claims, document metadata
	backend/api/schemas.py — Tərlan + Nurkalam review

	backend/document_processor.py
	DocumentPage, page metadata, NFC, error handling
	backend/ingest/processor.py — Tərlan

	backend/vector_store.py
	documents_v2, payload index, pre-search ACL filter
	backend/storage/qdrant.py — Tərlan + Nurkalam review

	backend/llm_client.py
	Model/timeout/reasoning/streaming, structured errors
	backend/llm/client.py — Nurkalam

	backend/requirements.txt
	Lock və audit; optional extras ayırmaq
	backend/requirements*.txt — hər ikisi

	docker-compose.yml
	:latest sil, internal network, GPU reservations, healthcheck
	deployment/compose.yaml — Tərlan

	Yeni: eval/, tests/, ui/
	Gold/held-out, CI, pilot UI
	Nurkalam: eval; Tərlan: tests+UI

Migration prinsipi: bütün app/* paketlərinə bir dəfəyə köçmə yoxdur. Hər modul ayrı PR, import dəyişiklikləri və unit testlər ilə dəyişdirilir; mövcud MVP heç bir mərhələdə nəzarətsiz “sındırılmır”.
6.1. Qdrant payload v2 — bir dəfə razılaşdırılacaq müqavilə
	{
  "document_id": "doc-...", "chunk_id": "chk-...",
  "source": "policy.pdf", "page_number": 7,
  "content_hash": "sha256:...",
  "department_id": "hr",
  "allowed_groups": ["hr", "management"],
  "classification": "internal",
  "text": "..."
}

Sənəd icazəsini sorğunun body-si deyil, yoxlanılmış identity claims təyin edir. Query zamanı Qdrant filter məcburi olmalıdır: authorized groups + classification + müvafiq bölmə. ACL metadata olmayan sənədlər default-deny; açıq sənəd üçün ayrıca public statusu lazımdır. ACL dəyişikliyi və silmə əməliyyatları index-də sinxron yenilənməlidir.
6.2. API müqaviləsi (M0 nəticəsi)
POST /upload: auth, format/ölçü validation, document_id qaytarma, page/chunk sayı, icazə metadata.
POST /ask: auth claims → ACL-filtered retrieval → model → answer + citations (document_id, page_number, chunk_id).
GET /health/live və /health/ready: liveness/readiness fərqi; dependency timeout.
Gələcəkdə GET /documents və DELETE /documents/{id}; audit və ownership yoxlaması.
UI üçün streaming protokolu: SSE və ya uyğun HTTP streaming; fallback adi /ask.
7. İcra ritmi və 13 həftəlik plan
13 həftə təqvimi ilkin ssenaridir, iki şəxsin həftədə təxminən 15–20 saat ayırdığı fərz edilir. Real başlanğıc tarixi, iş saatları, GPU və pilot korpusu təsdiqlənməyibsə müddət “öhdəlik” sayılmır; 2-ci həftənin sonunda velocity ilə yenilənir.
	Həftə
	Tərlan — backend/deploy
	Nurkalam — AI/RAG
	Gate

	1
	Git repo, OpenAPI, v2 ACL schema, threat model, mock
	Model shortlist, GPU mühit planı, eval formatı
	G0

	2–3
	Settings, auth minimumu, pytest/CI, readiness
	GPU BF16/format smoke; VRAM/latency
	G1

	3–4
	Ingest v2 + page metadata və ACL fields
	Gold-40 seed + ayrı holdout korpusu
	—

	5–6
	Upload v2, migration/rollback, UI skeleton
	Qwen model müqayisəsi + ADR; RAG baseline
	G2

	7–8
	GPU Compose, mini UI + streaming, API contract
	Chunking, dense retrieval, citations və no-answer
	—

	9–10
	Tam auth/ACL, audit, adversarial test
	Retrieval tune və keyfiyyət ölçmələri
	G3

	11–12
	Offline release, clean GPU host, backup/restore
	Held-out test, throughput 1/2/4 sorğu
	G4

	13
	Pilot UAT, runbook, bug fixes
	UAT, model report və go/no-go
	G5

7.1. Bağımlılıqlar və paralellik
G1-də mövcud prototipin /upload → /ask smoke testi aparılır; yeni T2 ingest refaktorinqindən asılı deyil.
Nurkalam N4/RAG təkmilləşdirməsini Tərlanın yeni ingest kodunu gözləmədən müqaviləyə uyğun fixture/mocks ilə başlayır.
Model A/B qərarı G2-də çıxır; yeni model seçilərsə UI və offline paket düzülməzdən əvvəl sabitləşdirilir.
Compose GPU testi üçün Docker dəstəkləyən host M0-dan təşkil edilir; RunPod tmux testi onun əvəzi sayılmır.
LoRA pilot kritik yolunda deyil; əvvəl ayrıca model keyfiyyəti müqayisəsi və data icazələri tələb olunur.


8. Ölçülə bilən gate-lər və keyfiyyət
	Gate
	Vaxt
	Obyektiv keçid şərtləri

	G0
	Həftə 1
	Private repo + iki əməkdaş; ZIP checksum/snapshot; OpenAPI, ACL v2, gold formatı, threat model, CI skeleton, ADR-001–003 iki nəfər tərəfindən qəbul olunub.

	G1
	Həftə 3
	Mövcud prototip real GPU-da /upload→/ask smoke keçir; model+vLLM+CUDA matrix, BF16/kvant kontekst və VRAM/latency qeydə alınıb; unit CI yaşıl.

	G2
	Həftə 6
	Qwen namizədləri eyni 40 sual və eyni retrieval ilə müqayisə edilib; model seçimi ADR-dir; ingest v2 metadata və migration planı təsdiqlənib.

	G3
	Həftə 10
	Citations/no-answer və ACL testləri var; 0 test edilmiş icazəsiz sənəd sızması; UI əsas axını işləyir; security review keçir.

	G4
	Həftə 12
	GPU Docker hostda offline install, smoke, backup/restore və rollback testləri keçir; image/model manifest SHA-256 və pin-lər tamdır.

	G5
	Həftə 13
	Ayrı holdout-da citation correctness ≥90%, no-answer ≥85%, Recall@5 ≥90% (ilkin hədəf); UAT qəbul edilib, runbook var.

Bu faizlər institusional normativ deyil, komandanın ilkin hədəfləridir. Gold-40 model seçimi üçün; holdout 100–150 nümunə acceptance üçündür. Korpusun təsnifatı, qeydiyyat qaydaları və qiymətləndirmə meyarları G0-da yazılmalıdır.
8.1. Ölçüləcək metrikalar
Accuracy: citation correctness, no-answer, factual faithfulness; sənəd və səhifə dəqiqliyi ayrıca.
Retrieval: Recall@5, MRR/nDCG (istəyə bağlı), yanlış şöbə sənədinin retrieved olması = kritik xəta.
Serving: TTFT, p50/p95 latency, output token/s, VRAM peak, context length, concurrency 1/2/4.
Operasiya: offline installation success, restore test, disk həcmi, CPU/GPU RAM və müşahidə olunan xəta faizi.
Data: OCR/mətn çıxarma səhv nümunələri, Azərbaycan I/İ/ı/i və NFC testləri, multilingual korpus keyfiyyəti.
9. Təhlükəsizlik və məlumat qaydası
Threat model M0-da başlanır, S3/T4-də testlə genişlənir
Assets: müştəri sənədləri, embeddings və payload, model asset-ləri, auth credentials, audit logları.
Trust boundaries: browser→API, API→Qdrant, API→vLLM, on-prem server→internet, developer→GitHub.
Risks: prompt injection, icazəsiz retrieval, server portlarının açılması, fayl upload istifadəsi, logda həssas mətn, data exfiltration.
Controls: default deny, filter-before-retrieval, internal-only ports, no raw document logging, upload limits, auditing, secret rotation, offline network egress yoxlaması.
M0 qaydası: real müştəri sənədləri və müşahidə logları GitHub/RunPod-a yüklənmir; synthetic/public test materialları istifadə olunur.
9.1. GitHub-a göndərilməyəcək məlumatlar
	# .gitignore üçün nümunə (əhatə dairəsi genişləndiriləcək)
.env
.env.*
!.env.example
models/
qdrant_data/
__pycache__/
.venv/
*.safetensors
*.gguf
*.pt
*.ckpt
*.log
customer_data/
checkpoints/

Şifrə səhvən push olunarsa yalnız faylı silmək kifayət deyil: credential revoke/rotate və Git tarixçəsinin təhlükəsiz təmizlənməsi proseduru var. GitHub private repo məxfi müştəri sənədləri üçün saxlama sistemi deyil.
10. M0 — ilk iş həftəsinin konkret checklist-i
	Gün / məsul
	İcra addımı
	Nəticə (artifact)

	Gün 1 / hər ikisi
	ZIP SHA-256, RunPod volume snapshot/backup, secret scan; GitHub private repo yaratmaq
	README + “baseline” commit + issue list

	Gün 1 / Tərlan
	Repo .gitignore, .env.example, branch rules, PR template, CODEOWNERS
	Repo hygiene və review qaydası

	Gün 2 / Tərlan
	OpenAPI v1, models.py şeması və mock vLLM kontraktı
	docs/api/openapi.yaml + mock service

	Gün 2 / Nurkalam
	GPU matrix: GPU, VRAM, CUDA, driver, vLLM, model revision, precision
	docs/gpu-compatibility.md

	Gün 3 / hər ikisi
	Qdrant v2 ACL, document/page/chunk ID, security default-deny
	docs/schema-v2.md + ADR-001

	Gün 4 / Nurkalam
	Gold JSONL formatı, 40 seed case və 100+ held-out üçün plan
	eval/schema.json + seed set

	Gün 4 / Tərlan
	pytest/ruff/CI skeleton, health tests, CPU mock
	CI status checks

	Gün 5 / hər ikisi
	Threat model review; first PRs; G0 acceptance və H2 plan
	G0 checklist imzalanır

10.1. Tələb olunan ilk qərarlar (qərar jurnalı)
Komandanın hər həftə real saatı və başlayacağı tarix.
GitHub repository owner: şəxsi hesab, yoxsa organization; private branch-protection imkanları.
Pilot müştəri tipi və sənəd korpusu: mətn PDF/DOCX kifayətdirmi, skan sənədlər çoxdurmu?
GPU test hostu: A100 mütləqdirmi, yoxsa digər uyğun GPU ilə test mümkündür?
Auth: API key (yalnız servis identity) + istifadəçi qrup iddiasının etibarlı mənbəyi; pilot üçün OIDC tələb olunurmu?
Pilot UI seçimi: Streamlit və ya React; security, offline və streaming tələbləri.
Offline policy: imzalanmış image/asset manifest, on-prem hardening və sonradan update proseduru.
11. Risklər və alternativ plan
	Risk
	Təsir
	Fəaliyyət

	GPU əlçatanlığı gecikir
	G1/G4 uzanır
	CPU mocks davam; qısa GPU slotu və başqa provayder GPU VM planı

	Model Azərbaycan dilində zəifdir
	RAG optimizasiya boşa gedir
	G2 erkən A/B; eyni retrieval, alternativ model

	Yeni schema ilə köhnə collection
	Qarışıq metadata / məlumat itkisi
	documents_v2 + snapshot + migrate + rollback + deny old unknown ACL

	Security və UI yükü Tərlana düşür
	Sprint gecikməsi
	UI minimum, test yazımı paylaşılır; kritik təhlükəsizlik öndə

	Skan PDF tələb olunur
	Cavab keyfiyyəti zəifdir
	Korpus QA-da əhatə ölç; OCR ehtiyac yaranarsa scope change

	Məlumat təsadüfən cloud/GitHub-a keçir
	Məxfilik pozuntusu
	M0 data policy, secret scan, audit, rapid revoke/rotate

	Qwen/VM driver və build ziddiyyəti
	Startup və inference xətası
	Pin edilmiş compatibility manifest, BF16/INT4 sınağı, fallback planı

12. Rəsmi mənbələr (8 noyabr 2026 baxışı)
GitHub protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
GitHub CODEOWNERS: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
GitHub secret remediation: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
Docker Compose GPU support: https://docs.docker.com/compose/how-tos/gpu-support/
vLLM Qwen3.5 recipe: https://recipes.vllm.ai/Qwen/Qwen3.5-27B
BGE-M3 / FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding/blob/master/research/BGE_M3/README.md
Qdrant filtering: https://qdrant.tech/documentation/search/filtering/
FastAPI docs: https://fastapi.tiangolo.com/
GitHub Actions: https://docs.github.com/en/actions
Pytest: https://docs.pytest.org/
Sənədin əsası: istifadəçinin 08.11.2026 tarixli 2 nəfərlik icra planı + təqdim edilmiş aiproject.zip. Əlavə qərarlar tövsiyədir; RunPod və GPU uyğunluğu real testlə təsdiqlənməlidir.
Məxfi işçi sənəd  •  08.11.2026  •  səhifə
