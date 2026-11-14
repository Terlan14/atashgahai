# atashgah-ai — Master Project Plan

> **Original:** atashgah_ai_master_project_plan.docx, version 1.0, 08 November 2026 (14 pages).
> **Provenance:** source document text extracted for version control; table formatting may not survive conversion. This document records plans and historical assumptions, **not proof of completed work**. GitHub Issues, PRs, ADRs and verified code/tests govern current state.
> **Review status:** Pending team review in M0-10. Timeline targets are estimates.

---



STRATEGIYA · ARXITEKTURA · İCRA · PILOT · İSTISMAR


atashgah-ai
Master Project Plan
Layihənin başlanğıcdan kommersiya istismarına qədər ümumi iş planı

İki nəfərlik komanda
Tərlan — backend, təhlükəsizlik, deployment və məhsul inteqrasiyası. Nurkalam — LLM, RAG, evaluation
və GPU performansı.

Versiya: 1.0 | Tarix: 8 noyabr 2026 | Status: qərar və təsdiq gözləyən master plan

Əhatə dairəsi: on-premises / air-gapped LLM + RAG platforması, private GitHub repo, pilot, production,
müştəriyə təhvil və davamlı dəstək.

Bu sənədin rolu
Bu master plan “nəyi, nə üçün, kim, nə vaxt və hansı sübutla tamamlayır?” suallarını bütün məhsul həyat
dövrü üzrə cavablandırır. 13 həftəlik iki nəfərlik icra planı isə bunun yalnız MVP/pilot üçün taktiki alt-
planıdır.

MƏNBƏ VƏ DOĞRULAMA ETIKETI

Mövcud vəziyyət: təqdim edilən aiproject.zip, “Local LLM+RAG layihəsi: ümumi sənəd” PDF-i və “2
nəfərlik icra planı v2.0” DOCX-i. Aşağıdakı yeni mərhələlər, kriteriyalar, sənədlər və müddətlər tövsiyədir;
real deployment və GPU nəticəsi kimi təqdim edilmir.

Mündəricat / İş xəritəsi
- 1. Layihə sərhədləri və tamamlanmış sayılma səviyyələri
- 2. Mövcud vəziyyət, boşluqlar və qərar reyestri
- 3. Məhsul tələbləri və qəbul göstəriciləri
- 4. Arxitektura, məlumat axını və texnologiya reyestri
- 5. İnsanlar, GitHub və komanda idarəetməsi
- 6. Mühitlər və ilkin quraşdırma
- 7. Master yol xəritəsi: 11 iş paketi (M0–M10)
- 8. Sprintlər, asılılıqlar və mərhələ qapıları
- 9. Test, təhlükəsizlik, keyfiyyət və audit
- 10. İnfrastruktur, resurs və xərc planı
- 11. Pilot, production, təhvil və müştəri dəstəyi
- 12. Risklər, dəyişikliklər və qərar mexanizmi
- 13. İlk 10 iş günü: iki nəfərin praktiki başlanğıcı
- 14. Şablonlar, sənəd siyahısı və rəsmi mənbələr

Təsdiq qaydası
Hər “Gate” üçün faktiki test sübutu, məsul şəxs və hər iki komanda üzvünün razılığı tələb olunur.
Proqnozlaşdırılan tarixlər qərar və resurs mövcudluğundan asılı olaraq dəyişdirilə bilər.

## 1. Layihə sərhədləri və tamamlanmış sayılma səviyyələri
1.1. Məqsəd
atashgah-ai dövlət qurumları və korporativ təşkilatlara məlumatları üçüncü tərəf AI API-lərinə
göndərmədən, onların öz GPU serverində və tələb olduqda internetsiz mühitdə işləyən sənəd əsaslı AI
köməkçi təqdim etməyi hədəfləyir. Məhsulun dəyəri lokal nəzarət, rol əsaslı sənəd icazələri, mənbəli
cavablar və təkrarlanan deployment-dir.

1.2. “Layihə bitdi” ifadəsinin dörd səviyyəsi

Səviyyə    Nəticə    Nəyi sübut edir?


Bir PDF daxil edilir, RAG cavab qaytarır,
L0 · Texniki PoC    Pipeline əsasən işləyir; təhlükəsiz production deyil.
mənbə görünür.

Auth/ACL, mini UI, evaluation, GPU testi, ilk
L1 · Pilot MVP    Seçilmiş pilot ssenarisi üzrə istifadə oluna bilir.
UAT.

Offline paket, backup/restore, security
L2 · Müştəriyə təhvil    İdarə olunan müştəri mühitində istismar edilə bilir.
hardening, runbook, təhvil aktı.

L3 · Təkrarlana bilən    Versiyalı release, bir neçə uyğun hardware
Yeni müştərilər üçün məhsullaşdırılmış təklifdir.
məhsul    profili, dəstək prosesi, yeniləmə siyasəti.

1.3. İlkin MVP sərhədləri
Daxildir: mətn PDF/DOCX/TXT/MD qəbul edilməsi, sənəd indeksi, Azərbaycan dilində sual-cavab,
sənəd/səhifə sitatları, “məlumat yoxdur” davranışı, istifadəçi girişi və məcburi retrieval ACL, sadə UI,
local/offline deployment.

Sonrakı imkanlar: OCR və cədvəl parsing-in geniş miqyası, LoRA, multimodal axtarış, çox-müştərili SaaS,
agentic tool execution və ERP inteqrasiyaları. Bunlar pilot korpusunun tələbi olmadıqca kritik yola daxil
edilmir.


## 2. Mövcud vəziyyət, boşluqlar və qərar reyestri
Komponent    Mövcud kod / sənəd sübutu    Düzəldiləcək məsələ


FastAPI    /health, /upload, /ask mövcuddur.    Readiness, auth, streaming, validation, error handling.

RAG    BGE-M3 dense embedding və Qdrant axtarışı.    Chunking, metadata/ACL, citation, benchmark.

LLM    vLLM client və Qwen konfiqurasiya niyyəti.    GPU/model/checkpoint uyğunluğu real ölçülməyib.

Docker    docker-compose.yml arxivdə mövcuddur.    Docker işləyən GPU hostda integration təsdiqi yoxdur.

Təhlükəsizlik    Pilot üçün mexanizm planlaşdırılıb.    Auth, document-level ACL, audit və threat model.

Komanda    İki nəfərin rolu razılaşdırılıb.    GitHub repo, CI, issue və release prosesi.

Kommersiya    Hədəf müştəri və dəyər təklifi məlumdur.    Pilot razılaşması, qiymət, SLA, IP/lisenziya şərtləri.

M0-DA VERILMƏLI QƏRARLAR

- Müştəri tipi və pilot sənəd formatları; real sənəd icazələrinin hüquqi və informasiya təhlükəsizliyi
şərtləri.
- Private repository sahibi və kodun IP hüquqları: şəxsi hesab yox, mümkün olduqda təşkilat repo-su.
- Auth mənbəyi: ilkin servis API key və istifadəçi identikliyi üçün OIDC/AD və ya pilotda idarə olunan
təhlükəsiz identifikasiya.
- GPU və hədəf konfiqurasiyalar: model shortlist; 24/48/80GB profillər üzrə hansı səviyyə
dəstəklənəcək?
- Air-gap tələb edən pilot varmı; model və dependency-lər üçün offline paket siyasəti.
- Həftəlik real iş saatı, GPU büdcəsi və pilot tarixinin təsdiqi.


## 3. Məhsul tələbləri və qəbul göstəriciləri
3.1. Funksional tələblər (FR)

ID    Tələb    Qəbul sübutu


FR-01    Sənəd yükünü format/ölçü yoxlaması ilə qəbul etmək.    Etibarlı sənəd indekslənir; səhv fayl 4xx qaytarır.

FR-02    Sənəd və səhifə metadata-sını itirmədən chunk yaratmaq.    Citation source + page + chunk testində düz gəlir.

İstifadəçinin qrup və sənəd icazəsini retrieval-dən əvvəl    Adversarial ACL testində icazəsiz məzmun LLM-ə
FR-03
tətbiq etmək.    düşmür.

FR-04    Azərbaycan dilində suallara sənədə bağlı cavab vermək.    Holdout qiymətləndirmədə məqsəd metrikaları.

FR-05    Sənəddə cavab yoxdursa bunu düzgün bildirmək.    No-answer test dəsti keçir.

FR-06    UI-da yükləmə, axtarış/chat və mənbəni göstərmək.    Pilot UAT sessiyasının qeydləri.

FR-07    Sənədi silmək və ACL dəyişikliklərini indeksə tətbiq etmək.    Silinmiş/bağlanmış sənəd axtarışdan çıxır.

FR-08    Sistemi offline serverdə quraşdırmaq və bərpa etmək.    Təmiz server install + restore protokolu.

3.2. Qeyri-funksional tələblər (NFR)

Kateqoriya    İlkin hədəf    Qeyd


Müştəri datasının icazəsiz xarici ötürülməsi: 0; raw
Məxfilik    Şəbəkə yoxlaması və threat model əsasında.
sənəd loglanmır.

Citation correctness ≥90%, no-answer ≥85%, Recall@5    Layihədaxili başlanğıc hədəflər; holdout
Keyfiyyət
≥90%.    korpusunda ölçülür.

Testlər təhlükəsizliyə zəmanət deyil; ayrıca
Təhlükəsizlik    Yetkisiz retrieval exposure: 0 məlum hal.
review lazımdır.

Rəqəm GPU profilinə görə benchmark-dan
Performans    TTFT, p95 latency, throughput, VRAM, concurrency 1/2/4.
sonra.

Müştəri RPO/RTO tələbi ayrıca
Etibarlılıq    Backup/restore sınağı və abort/rollback addımları.
razılaşdırılmalıdır.

Təkrarlanma    Version-pinned model/image/dependencies və manifest.    Təmiz hostda eyni release quraşdırılır.

24×7 SLA yalnız ayrıca resursla
Əlçatanlıq    Pilot üçün razılaşdırılan test pəncərəsi.
götürülməlidir.

## 4. Arxitektura, məlumat axını və texnologiya reyestri
4.1. Hədəf məlumat axını

Browser / UI → Authenticated FastAPI → RAG service → ACL-filtered Qdrant
↑    ↓    ↓
Citations    Audit / Metrics    BGE-M3 embeddings
↑    ↓
└────────────── vLLM / local Qwen model

Ingest: File upload → Parse → Normalize → Chunk → Embed → Qdrant + metadata
Update: Document ACL change / deletion → reindex / invalidate → audit

İcazə mənbəyi identifikasiya sistemi olmalıdır. İstifadəçidən gələn sərbəst tenant_id və ya allowed_groups
tələbə uyğunluq yoxlamasının əvəzi sayılmır. Prompt mətnində “yalnız icazəli sənədlər” yazmaq
təhlükəsizlik tədbiri deyil.

4.2. Tam texnologiya reyestri

Lay / alət    Status    Kim / qərar


Python 3.x, FastAPI, Pydantic Settings    Mövcud + sərtləşdiriləcək    Tərlan; konkret versiya lockfile-da.

Pytest, Ruff, pre-commit    Qurulacaq    İki nəfər; CPU-only CI.

Git + GitHub private + Issues/Projects/Actions    Qurulacaq    İki nəfər; repository organization qərarı.

Qwen3.5 / Qwen2.5 shortlist    Namizəd    Nurkalam; model A/B gate.

vLLM    Mövcud niyyət; build təsdiqlənəcək    Nurkalam; driver/CUDA ilə pin.

BGE-M3 + FlagEmbedding imkanları    Dense mövcuddur; sparse namizəd    Nurkalam; hybrid ayrıca hazırlanacaq.

Qdrant    Mövcud    Tərlan + Nurkalam payload/ACL müqaviləsi.

Docker Engine, Compose, NVIDIA Container
Compose hədəf; host testi gözlənilir    Tərlan; GPU hostun idarəsi ortaq.
Toolkit

Lay / alət    Status    Kim / qərar


RunPod, tmux    İlkin test mühiti    Nurkalam; yalnız açıq/sintetik məlumat.

UI: Streamlit vs React    Qərar gözləyir    Tərlan; pilot ssenarisi və offline tələbi.

Auth: API key + istifadəçi OIDC/AD inteqrasiyası    Qərar gözləyir    Tərlan; müştərinin security tələbi.

Observability: JSON logs, metrics, tracing    Qurulacaq    Tərlan; tool seçimi sadə saxlanılır.

OCR / Docling / Tesseract və s.    Opsional; korpusdan asılı    Nurkalam extraction QA ilə qərar.

PEFT/TRL/QLoRA    Opsional; pilotdan sonra    Nurkalam; base model uyğunluğu yoxlanır.

4.3. Versiya və hüquqi yoxlama siyasəti
“latest” və ya “nightly” production siyasəti deyil. Hər release manifestində container digest, model
revision, tokenizer, embedding model revision, Python package lock, NVIDIA driver/CUDA, deployment
şərtləri və hash-lər saxlanılır. Qwen/bge-m3/serving/container lisenziyaları konkret seçilmiş versiya üzrə
hüquqi yoxlanır; məxfi və dövlət məlumatları üçün ayrıca müqavilə tələb oluna bilər.

Qwen3.5-27B üçün vLLM-in cari rəsmi resepti minimum 0.17.0 versiyasını göstərir. A100 üzərində FP8-
nin nativ dəstəyi yoxdur; hardware/model/quantization seçimi əvvəlcədən yoxlanmadan dəstəklənən
kimi elan edilmir.


## 5. İnsanlar, GitHub və komanda idarəetməsi
5.1. Məsuliyyət və qərar bölgüsü

Sahə    Tərlan    Nurkalam    Qəbul / ortaq


API / auth / UI    Owner    Reviewer    OpenAPI + UI müqaviləsi

Ingest / metadata / ACL    Owner    Reviewer    Qdrant payload v2, privacy

Model / GPU / quantization    Reviewer    Owner    Benchmark + hardware qərarı

RAG / retrieval / evaluation    Reviewer    Owner    Citation contract + ölçmələr

Compose / offline / backup    Owner    Reviewer    Clean-host installation

GitHub / CI / release    Owner    Co-owner    Hər PR-a qarşılıqlı baxış

Pilot UAT / qəbul    Co-owner    Co-owner    Müştəri ilə təsdiq

5.2. GitHub siyasəti
- Private repo, iki fərdi hesab, 2FA; mümkün olduqda təşkilata məxsus repository və code ownership
yazılı qərarı.
- main sabitdir; feature/*, fix/* və docs/* qısaömürlü branch-lər; birbaşa main push yoxdur.
- Hər dəyişiklik: Issue → branch → kod + test → PR → digər şəxsin review-u → CI → squash merge.
- CI minimum: syntax/lint, unit tests, secret scan (imkan varsa), dependency check, compose config;
GPU integration ayrıca mərhələdir.
- CODEOWNERS, CONTRIBUTING.md, PR/issue template, .gitignore, .env.example, SECURITY.md, ADR-
lər və CHANGELOG.
- Model çəkiləri, real müştəri faylları, cache və qdrant_data GitHub-a qoyulmur; Git LFS yalnız lazımi
və lisenziyalı kiçik asset-lər üçün qiymətləndirilir.

- Qəza planı: secret yanlış push olarsa dərhal revoke/rotate; history cleanup ayrıca aparılır.

5.3. Komanda ritualı
Bazar ertəsi 30 dəq planning; cümə 30–45 dəq integration demo; hər PR üçün digər şəxsin review-u;
blocker 1 iş günü ərzində issue-da göstərilir. Ümumi texniki qərarlar ADR ilə saxlanılır. İki nəfərin
həftəlik real vaxtı ayrıca capacity sheet-də qeydə alınır.


## 6. Mühitlər və ilkin quraşdırma
Mühit    Lazım olan qurğu/alət    Yoxlama


Git, Python, uv/venv, editor, pytest, Ruff, Docker
Developer laptop    Testlər GPU olmadan keçir; mock vLLM.
Desktop/Engine, SSH client.

SSH, Network Volume, tmux, vLLM, Qdrant, FastAPI,    GPU benchmark və model keyfiyyəti;
RunPod experiment
test datası.    Docker iç-içə işləməsi şərt deyil.

Docker-capable GPU    Linux VM/server, NVIDIA driver + Container Toolkit,    Tam compose + GPU passthrough +
host    Docker Compose.    concurrency.

İnternetsiz host, image tar/OCI, model çəkiləri, offline
Air-gapped staging    Şəbəkə egress sıfır; clean-install və rollback.
Python wheelhouse, checksum manifest.

Customer    Təsdiqlənmiş server profili, storage, backup, auth/AD,
UAT, risk qəbul sənədi, runbook və support.
pilot/production    monitoring.

6.1. Təhlükəsiz repo importundan əvvəl
- Arxiv faylının SHA-256 checksum-u hesablanır; mənbə ZIP read-only saxlanır.
- Network Volume/Qdrant snapshot alınır; yalnız sonra migration başlanır.
- .env, token, password, API key, model cache və müştəri faylları repoya salınmazdan əvvəl yoxlanır.
- Paketlər və image-lər seçilmiş version/digest ilə dondurulur; gizli internet dependency-lər yazılır.

## 7. Master yol xəritəsi: bütün həyat dövrü
M0–M10 mərhələləri layihənin tam dövrünü göstərir. M0–M6 ilkin pilot; M7–M8 müştəriyə hazır
production; M9–M10 kommersiya və davamlı inkişaf üçündür. M5 və M6-da bəzi tapşırıqlar paralel edilə
bilər; LoRA opsional alt-proqramdır.

Mərhələ / Owner    İş və çıxış    Gate


Müştəri ssenarisi, PRD, data qaydası, threat model v0, GitHub, ADR,    G0: scope və müqavilələr
M0 · Scope / ikisi
budget & GPU planı.    təsdiq.

M1 · Engineering foundation /    Settings, CI, tests, auth minimumu, health, mock vLLM, repo struktur
G1a: CPU test və CI keçir.
Tərlan    planı.

M2 · GPU/model validation /    G1b: canlı model smoke +
vLLM pin, GPU matrisi, BF16/quantized sınaqları, ilkin model A/B.
Nurkalam    profil.

Sənəd emalı, payload v2, ACL metadata, retrieval, citations, eval seed,    G2: model/RAG qərarı
M3 · Document/RAG / hər ikisi
extraction QA.    sübutlu.

RBAC/ACL, audit, upload yoxlamaları, streaming və pilot UI, adversarial
M4 · Security & UI / Tərlan    G3: ACL/UX tests keçir.
suite.

M5 · Offline productization /    Docker GPU host, offline images/models, dependency manifest,    G4: clean-host install +
Tərlan    backup/restore, rollback.    restore.

M6 · Pilot UAT / ikisi    Holdout test, real istifadəçi ssenarisi, risk və limitlər, qəbul protokolu.    G5: pilot qəbul / no-go.

M7 · Production hardening /    Monitoring, alerts, update/patch, load test, capacity sizing, security review,
G6: production readiness.
ikisi    runbooks.

Müştəri deploy, data migration, access, training, handover, go-live,
M8 · Customer rollout / Tərlan    G7: müştəri təhvil-təsdiq.
hypercare.

M9 · Commercial operations /    G8: təkrarlanan satış
Təklif, qiymət modeli, müqavilə, SLA, dəstək və məsuliyyət sərhədləri.
hər ikisi    paketi.

Releases, security patches, feedback, yeni GPU, OCR/LoRA opsiyaları,
M10 · Evolution / ikisi    Davamlı release cadence.
roadmap vNext.

7.1. M0 — Discovery, idarəetmə və hazırlıq

ID / sahibi    Tapşırıq    Çıxış / qəbul sübutu


Pilot təşkilat tipi, 3–5 use-case, sənəd tipləri, məlumat
M0-01 · ikisi    docs/PRD.md + use-case cədvəli
həssaslığı.

GitHub private repo, branch rules, CI skeleton, issue
M0-02 · Tərlan    Repository checklist + ilk PR
board.

OpenAPI, Qdrant payload v2, ACL prinsipi, evaluation
M0-03 · ikisi    docs/contracts/ v1 + iki review
schema.

Model/GPU shortlist, RunPod və Docker GPU host
M0-04 · Nurkalam    docs/gpu-matrix.md + eksperiment planı
variantı.

M0-05 · Tərlan    Threat model v0; hansı data RunPod-a çıxa bilər.    docs/threat-model.md + test-data policy

Arxiv checksum, snapshot, IP/license qərarları, ilk
M0-06 · ikisi    Manifest + docs/decisions ADR-0001..
budget.

7.2. M1 — Engineering foundation

ID / sahibi    Tapşırıq    Çıxış


config.py → validated settings; env example və startup
M1-01 · Tərlan    Config unit tests
checks.

M1-02 · Tərlan    /health/live və /health/ready; timeouts/retries.    Dependency failure tests

Minimal API key, input limits, structured logs, request
M1-03 · Tərlan    Security smoke tests
IDs.

Mock vLLM və Qdrant fixtures; pytest + lint + PR
M1-04 · ikisi    CPU-only CI yaşıl
checks.

M1-05 · Tərlan    Mövcud main.py böyük refaktora keçmədən sabitlənir.    Golden-path smoke test

7.3. M2 — Model və GPU qərarı

ID / sahibi    Tapşırıq    Çıxış


M2-01 · Nurkalam    Driver/CUDA/vLLM/model rev pin; hardware profiling.    Compatibility manifest

BF16/INT4/uyğun FP8 yalnız supported hostda
M2-02 · Nurkalam    VRAM, TTFT, p95, token/s cədvəli
benchmark.

M2-03 · Nurkalam    30–50 suallıq Azərbaycan dili seed; 2–3 model A/B.    Model ranking + ADR

M2-04 · ikisi    Mövcud upload→ask E2E real modeldə; 4K/8K context.    GPU smoke logs

24/48/80GB profillərdə dəstəklənən model
M2-05 · Nurkalam    Supported hardware draft
variantlarını ayırmaq.

7.4. M3 — Sənəd və RAG keyfiyyəti

ID / sahibi    Tapşırıq    Çıxış


PDF/DOCX/TXT/MD extraction, Unicode NFC, page
M3-01 · Tərlan    Parsing test corpus
metadata.

Payload v2: document_id, chunk_id, page,
M3-02 · Tərlan    Schema + migration rollback
classification, ACL.

M3-03 · Nurkalam    Token-aware chunking, dense retrieval, sitat formatı.    Ablation tests

M3-04 · Nurkalam    BGE-M3 sparse/hybrid ehtiyacını test etmək.    Baseline vs hybrid results

M3-05 · Nurkalam    “Cavab yoxdur” və prompt/context siyasəti.    Gold set metrics

M3-06 · ikisi    Skan PDF / cədvəl payı ölçülür; OCR qərarı verilir.    Extraction QA + OCR ADR

M3-07 · ikisi    Data silmə, ACL update, duplicate handling.    State transition tests

7.5. M4 — Security və UI

ID / sahibi    Tapşırıq    Çıxış


M4-01 · Tərlan    User identity və document ACL; fail-closed filter.    Unauthorized retrieval=0 test

ID / sahibi    Tapşırıq    Çıxış


Audit event, rate limit, upload hardening, secret
M4-02 · Tərlan    Threat model update
handling.

M4-03 · Tərlan    Minimal UI: upload, chat, citation, errors, logout.    UAT mock walkthrough

SSE/streaming contract; long-running request
M4-04 · ikisi    Streaming integration test
cancellation.

Prompt-injection və source contamination adversarial
M4-05 · Nurkalam    Security eval report
suite.

M4-06 · ikisi    Security review: exposed portlar və inter-service auth.    Findings + risk owner

7.6. M5 — Offline və production paketləmə

ID / sahibi    Tapşırıq    Çıxış


M5-01 · Tərlan    Docker Compose GPU hostda test; fixed images.    Clean GPU host run log

OCI image, model tokenizer, embedding və
M5-02 · Tərlan    SBOM/manifest + checksum
wheelhouse offline paket.

M5-03 · Tərlan    Qdrant snapshot/restore, version compatibility.    Restore drill report

M5-04 · Tərlan    Install/upgrade/rollback scripts; egress test.    Offline clean-install report

Storage sizing, concurrency profiles, incident
M5-05 · ikisi    Capacity report v1
playbook.

7.7. M6 — Pilot, qərar və qəbul

ID / sahibi    Tapşırıq    Çıxış


M6-01 · Nurkalam    Holdout 100–150 sual; mənbə və factual evaluation.    eval/report.md; raw metrics

M6-02 · Tərlan    Pilot UAT ssenariləri, UI və ACL acceptance.    UAT sign-off / defect list

Risklər, məhdudiyyətlər, model davranışı müştəriyə
M6-03 · ikisi    Known limitations document
izah edilir.

M6-04 · ikisi    GO/NO-GO və pilot bağlanışına dair qərar.    G5 signed decision

7.8. M7–M10 — Pilotdan sonrakı tam məhsul dövrü

İş paketi    Detallar    Təhvil veriləcək artifact


Load/soak test, patching, log retention, metrics/alerts, security
M7 Production    production-readiness-checklist.md
review, SLA-yə uyğun kapasite.

Server qəbul, offline quraşdırma, SSO/ACL, data import,
M8 Customer rollout    handover pack + acceptance report
admin təlimi, rollback pəncərəsi, hypercare.

İP/lisenziya, NDA/DPA, qiymət və support paketi, təklif sənədi,
M9 Business    commercial-offer + contract checklist
məsuliyyət bölgüsü, SLA.

Feedback backlog, model refresh, qırılma testi, yeni müştəri
M10 Evolution    release notes + quarterly roadmap
deploy, OCR/LoRA ayrıca qərar.

## 8. Sprintlər, asılılıqlar və mərhələ qapıları
Əvvəlki 13 həftəlik plan M0–M6 üçün ilkin koordinasiya ssenarisi kimi qalır; yuxarıdakı master planın
M7–M10 mərhələləri onun xaricindədir. Həftələr yalnız iki nəfərin təxminən 15–20 saat/həftə işləyə
bilməsi, GPU və pilot korpusu əlçatan olduğu halda mümkün orientirdir. Birinci iki həftədən sonra issue
velocity və blokerlərə əsasən yenidən hesablanmalıdır.

Gate    Təxmini mərhələ    Keçid üçün sübut


G0    M0    PRD, API/payload contract, data policy, GitHub/CI və ADR-lər təsdiq.

G1a    M1    CPU-only unit/integration tests; minimal auth/health; linter, CI pass.

G1b    M2    Real vLLM E2E smoke, compatible model/GPU manifest, VRAM/latency.

G2    M3    Model A/B ADR; citation və no-answer işləyir; extraction QA nəticəsi.

G3    M4    Document ACL adversarial testlərində 0 aşkarlanmış exposure; UI UAT əsas axını.

G4    M5    Offline clean-host install, restore, rollback, şəbəkə yoxlaması.

G5    M6    Holdout metrikaları; pilot UAT; qəbul/no-go protokolu.

G6    M7    Security/operational readiness; capacity, alerting, backup drill.

G7    M8    Müştəri serverində go-live və təhvil sənədləri.

G8    M9    Təkrarlanan satış/supported configs və dəstək paketi.

8.1. Kritik asılılıqlar
- M3 payload v2 layihəsi M0-da təsdiq edilir; sonra migration yalnız snapshot + rollback ilə.
- Model müqayisəsi M2-də başlayır; offline asset paketi (M5) model seçimi dondurulmadan
hazırlanmaz.
- M4-da ACL-in faktiki icrası M3 schema metadata-sına və M0 identity contract-ına əsaslanır.
- UI M4-də qurulur, amma API/citation formatı M0-da müəyyən edilir.
- M6 pilotdan M8 production-a avtomatik keçid yoxdur: M7 security/operations gate tələb olunur.
- LoRA yalnız müqayisə və məlumat istifadəsi icazəsi əsasında ayrıca iş axınıdır.


## 9. Test, təhlükəsizlik, keyfiyyət və audit
9.1. Test piramidası

Səviyyə    Mühit / owner    Ölçülən şey


Validation, parsing, ACL filter builder, chunking, citation
Unit    Laptop + GitHub CI / ikisi
format.

Contract    Mock vLLM/Qdrant / ikisi    OpenAPI, payload schema, error and streaming format.

Integration    Docker + test DB / Tərlan    Upload→store→retrieve; auth and deletion state.

GPU benchmark    RunPod / GPU host / Nurkalam    VRAM, context, TTFT, p95, throughput, concurrency.

Default-deny ACL, prompt-injection, upload abuse, exposed
Security    Staging / ikisi
ports.

Səviyyə    Mühit / owner    Ölçülən şey


Evaluation    Frozen holdout corpus / Nurkalam    Citation, groundedness, no-answer, retrieval recall.

Offline recovery    Air-gap / Tərlan    Install/upgrade/rollback, restore, hash, no egress.

UAT/Production    Müştəri pilotu / ikisi    Use-case acceptance, admin operation, support readiness.

9.2. Data governance
Dataset sinifləri: (A) açıq/sintetik — lokal və RunPod development üçün; (B) daxili test data — yalnız
icazəli infrastrukturda; (C) məxfi müştəri datası — müştəri razılaşması və təsdiqlənmiş mühit olmadan
heç vaxt GitHub, RunPod və ya xarici servislərə göndərilmir. Dataset versiyası, mənbə, icazə, retention və
silmə qaydası qeyd edilir.

9.3. Audit event-lər və qeydlərin hüdudu
İstifadəçi kimliyi, əməliyyat tipi, vaxt, document_id, qərar (allow/deny), model və release versiyası,
latency və error code audit üçün faydalıdır. Məxfi mətn və tam prompt default olaraq loglara
yazılmamalıdır; istifadəçi məxfilik siyasəti tələb olunduqda log retention ayrıca razılaşdırılır.


## 10. İnfrastruktur, resurs və xərc planı
Xərc qrupu    Necə planlanır?    Owner


GPU eksperiment    GPU saatı × cloud saatlıq qiymət; idle pod söndürülür.    Nurkalam

Storage / transfer    Model, vektor indeksi, snapshot, dataset, offline disk həcmi.    Tərlan

Müştəri hardware profili: 24GB, 48GB, 80GB; təsdiqlənmiş model variantına
Server / GPU CAPEX    İkisi
görə.

Developer əməyı    İki nəfərin real saatı × mərhələ; ayrıca QA/dəstək rezervi.    İkisi

Security/legal/compliance    Müştəri sektoru üzrə ayrıca review və müqavilə xərci.    Məhsul sahibi

Support/maintenance    İllik patch, incident response, backup, model update, GPU service.    Məhsul sahibi

A100/FP8 və ya 24GB/INT4 üzrə “tam dəstək” yalnız mənbə və test nəticəsinə əsasən bəyan edilir. Qiymət
hesablamasında model lisenziyası, data sahiblik hüquqları və hardware alış/servis xərcləri ayrıca
sətirlərdə olmalıdır.

10.1. Təxmini resurs ssenarisi
İlkin iki nəfərlik pilot planının 13 həftəlik ssenarisi: hər biri 15–20 saat/həftə → ümumi 390–520 insan-
saat. Bu, kommersiya məhsulunun tam tamamlanma zəmanəti deyil. M7–M10 üçün müştəri tələblərinə
əsaslanan ayrıca büdcə, security review və dəstək saatları planlaşdırılır.


## 11. Pilot, production, təhvil və müştəri dəstəyi
11.1. Pilotdan əvvəl müştəri ilə razılaşdırılacaq məqamlar
- Pilot məqsədi və uğur meyarları: hansı şöbə, hansı sənəd və hansı cavablar.
- Məlumat mülkiyyəti, icazəli istifadə, retention, deletion və şəbəkə sərhədləri.
- Hardware, elektrik/soyutma, disk, backup və sistem admin məsuliyyəti.

- Giriş hüquqları: SSO/AD inteqrasiyası və classification qaydaları.
- Ölçmələr, təlim, UAT, məhdudiyyət və risk qəbul qaydası.

11.2. Production go-live checklist
- Release image/model manifest imzalanıb və hash yoxlanıb.
- Offline model, embedding və container image-lər local storage-dadır; internet tələb olunmur.
- Qdrant snapshot və restore drill icra olunub; rollback versiyası saxlanılıb.
- Auth, ACL, firewall, admin access, audit və log retention qaydaları yoxlanıb.
- Test metrikaları, load profili və məlum məhdudiyyətlər müştəriyə verilib.
- Admin təlimi, incident contact, support window və handover protokolu tamamlanıb.

11.3. Go-live sonrası xidmət
İlk 1–2 həftə hypercare; sonra müştəri ilə razılaşdırılan support pəncərəsi. Hər incident üçün severity,
owner, response, recovery və postmortem qaydası olmalıdır. Monthly health check, versiya/cve patch
planı, snapshot bərpasının dövri yoxlanması və modeli yenidən qiymətləndirmək üçün regression set
saxlanılır. SLA və RPO/RTO rəqəmləri yalnız müştəri resursu və müqaviləyə uyğun təsdiqləndikdə
götürülür.


## 12. Risklər, dəyişikliklər və qərar mexanizmi
Risk    İlk əlamət    Qarşı tədbir / owner


GPU uyğun deyil    Model OOM, latency kritik.    Kiçik context və alternativ checkpoint; Nurkalam.

Mətn çıxarılması zəif    Boş səhifə, cədvəl/sənəd nömrəsi itir.    Extraction QA və OCR qərarı; ikisi.

İcazəsiz sənəd görünür    Filter bypass, yanlış group claim.    Fail-closed ACL, adversarial tests, release block; Tərlan.

İstifadəçi keyfiyyəti zəif    Holdout metrikası və UAT problem.    Model A/B, retrieval və prompt təhlili; Nurkalam.

Runtime download və ya qeyri-pin
Offline install işləmir    Wheelhouse/images/manifest; Tərlan.
dependency.

İki nəfərdən biri bloklanır    API/schema dəyişib, PR gözləyir.    M0 müqavilələri, mocks, gündəlik issue; ikisi.

Məlumat hüquqi riski    Müştəri materialının cloud-a köçməsi.    Data policy, formal approval, egress audit; ikisi.

Kommersiya riski    Müştəri go-live sonrası dəstək gözləyir.    Written SLA + operation scope + capacity; məhsul sahibi.

12.1. Dəyişiklik nəzarəti
Scope/change request GitHub Issue kimi açılır: məqsəd, risk, təsirlənən modul, qəbul şərti, estimate,
security/data impact. API, ACL, Qdrant schema, model, GPU və deployment üzrə böyük dəyişikliklər ADR
tələb edir. Müştəriyə verilmiş release yalnız ChangeLog və rollback planı ilə yenilənir.


## 13. İlk 10 iş günü — praktik iş planı
Gün    Tərlan    Nurkalam    Günün çıxışı


Repository init + baseline
1    Repo owner, clone, .gitignore, SHA/backup.    ZIP struktur və model inventory.
manifest

2    Branch rules, PR/Issue templates.    GPU və model shortlist.    G0 qərar siyahısı

3    API/OpenAPI müqaviləsi.    Eval JSONL schema, gold-40 kateqoriyaları.    Contracts v1

Gün    Tərlan    Nurkalam    Günün çıxışı


4    Payload v2/ACL contract.    Qdrant retrieval fixture razılaşması.    Schema v2 design

5    Pytest/Ruff/CI skeleton.    Mock vLLM responses.    İlk yaşıl CI

6    Settings + health refaktoru.    vLLM/CUDA/driver compatibility audit.    ADR + unit testlər

7    API key, upload limits, request ID.    GPU test pod və model smoke.    Security baseline + GPU log

8    Mock integration E2E.    Azərbaycan dili seed test 10–20 sual.    Demo + ilkin model nəticələri

Compose config, offline dependency
9    VRAM/context/concurrency ölçməsi.    Benchmark v0
inventory.

10    Review, issue refinement, plan adjustment.    Model shortlist qərarını yazmaq.    G0/G1a audit + real velocity

İlk iki həftə üçün prioritet layihənin sürətini ölçmək və blocker-ləri erkən üzə çıxarmaqdır; bu cədvəl
dəqiq gün öhdəliyi deyil.


## 14. Şablonlar, sənəd siyahısı və rəsmi mənbələr
14.1. Repo daxilində yaşayan sənədlər

Fayl / qovluq    Nə üçün?


README.md / docs/PRD.md    Məhsul məqsədi, scope, başlama və quraşdırma.

docs/architecture.md + diagrams/    Şəbəkə, komponentlər, API/data flow.

docs/decisions/ADR-*.md    Seçilmiş arxitektura və alternativlərin əsaslandırılması.

docs/contracts/ + openapi.yaml    İki developer üçün dəyişməz API/payload müqaviləsi.

docs/security/threat-model.md    Risk, trust boundaries, həssas data qaydası.

docs/operations/runbook.md    Installation, maintenance, incident, backup, restore.

eval/datasets/README.md + reports/    Dataset provenance, metrikalar, model qərarları.

.github/workflows/, CODEOWNERS, templates    CI, code review, pull request nizamı.

CHANGELOG.md + releases/manifest/    Model/image versiyası, hash və rollback tarixçəsi.

Müştəri təklifləri, support scope və razılaşma şablonları; həssas
docs/commercial/
məlumat reposuz saxlanır.

14.2. Issue / PR / ADR mini-şablonları
TASK / ISSUE

ID: M3-02 | Owner: Tərlan | Priority: P0
Niyə: sənəd metadata + ACL olmadığı üçün icazəsiz retrieval riski
Scope: payload v2 design + migration test
Definition of Done: schema test, snapshot, rollback, review, docs
Dependencies: M0 identity contract, Qdrant snapshot
Evidence: PR link, pytest output, migration test log

PULL REQUEST

Məqsəd / Issue ID: ...
Dəyişən fayllar: ...
Testlər: ... | Security/data təsiri: ...
Schema/model dəyişib? ADR: ...
Deployment, backup, rollback: ...
Reviewer: digər developer

ARCHITECTURE DECISION RECORD

ADR-000X · Mövzu: ... · Status: Proposed / Accepted / Superseded
Kontekst: ... Alternativlər: ...
Qərar: ...    Trade-offs: ...
Test sübutu: ... Təsdiq: Tərlan + Nurkalam

14.3. Mənbələr və texniki doğrulama
- Layihə mənbələri: 1) təqdim edilən aiproject.zip, 2) Local LLM+RAG layihəsi PDF-i, 3) 2 nəfərlik icra
planı DOCX-i və yenilənmiş v2.0.
- GitHub protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-
in-your-repository/managing-protected-branches/about-protected-branches
- GitHub Actions: https://docs.github.com/en/actions
- vLLM Qwen3.5-27B recipe: https://recipes.vllm.ai/Qwen/Qwen3.5-27B
- Qdrant snapshots: https://qdrant.tech/documentation/operations/snapshots/
- Qdrant filtering/indexing: https://qdrant.tech/documentation/manage-data/indexing/
- FastAPI: https://fastapi.tiangolo.com/
- Docker Compose GPU: https://docs.docker.com/compose/how-tos/gpu-support/
- OWASP LLM risk mapping: https://owasp.org/www-project-top-10-for-large-language-model-
applications/
- NIST AI RMF: https://www.nist.gov/itl/ai-risk-management-framework

Son qərar
Bu sənəd layihənin tam iş xəritəsidir; sürətlə dəyişən model/GPU parametrləri, müştərinin hüquqi şərtləri
və faktiki iş saatları M0-da və hər release-dən əvvəl yenidən təsdiqlənməlidir.


