# atashgah-ai — Two-person Team Plan

> **Original:** atashgah-ai 2 nəfərlik icra planı.docx, 08 November 2026 (6 pages).
> **Provenance:** source document text extracted for version control; table formatting may not survive conversion. This document records plans and historical assumptions, **not proof of completed work**. GitHub Issues, PRs, ADRs and verified code/tests govern current state.
> **Review status:** Pending team review in M0-10. Timeline targets are estimates.

---

atashgah-ai: 2 nəfərlik icra planı
Nov 8, 2026 · @Tərlan


Layihənin hazırki vəziyyəti
Prototip RunPod-da proseslər (tmux) şəklində qurulub və A100 80GB gözləndiyi üçün dayandırılıb;
Docker Compose, təhlükəsizlik və keyfiyyət ölçmələri hələ yoxdur. Aşağıdakı cədvəl son məlum vəziyyəti
göstərir, A100-ün indi əlçatan olub-olmadığı açıq sualdır.

Sahə    Vəziyyət    Qeyd

Backend    Qurulub    FastAPI: /health, /upload, /ask; bütün fayl strukturu
aiproject.zip-dədir

Model və serving    Qismən    Qwen3.5-27B + vLLM; enable_thinking: False;
A100-də tam konfiqurasiya sınanmayıb

Vektor bazası    Qurulub    Qdrant (binary) + bge-m3; sxemdə sənəd səviyyəli
ACL sahələri yoxdur

Deploy    Yalnız RunPod    RunPod GPU pod-da Docker işləmir, tmux istifadə
olunur; Compose müştəri hədəfidir və sınanmayıb

Azərbaycan dili keyfiyyəti    Yoxlanmayıb    Qwen3.5 üçün ölçülməyib, gold set yoxdur

Təhlükəsizlik    Yoxdur    Auth, ACL, audit log, offline paket planlaşdırılıb

Plan    Hazırdır    6 sprintlik plan tənqid edilib; paralel roadmap 3
nəfərə yazılıb, bu sənəd onu 2 nəfərə uyğunlaşdırır

Əsas blokerlər: Compose-u sınamaq üçün Docker dəstəkləyən GPU mühiti, modelin A100-də ölçülməsi
və qiymətləndirmə üçün sınaq korpusu.


İş bölgüsü: Tərlan və Nurkalam
Hər kəs öz fayl sahəsində işləyir, yığılma isə M0-da dondurulmuş müqavilələr üzrə baş verir. Tərlan
backend, təhlükəsizlik və deploy-a, Nurkalam model, RAG keyfiyyəti və ölçməyə cavabdehdir. Nurkalam
AI sahəsində daha təcrübəlidir və araşdırmaya açıqdır, buna görə nəticəsi əvvəlcədən bilinməyən işlər
(model seçimi, retrieval tənzimi) onundur.

Tərlan: backend, təhlükəsizlik, deploy    Nurkalam: model, RAG, keyfiyyət

Sahibdir    app/api/, app/auth/, app/ingest/,    app/rag/, app/llm/, eval/, scripts/
deploy/, ui/

İşi    API, auth, ingest, sənəd səviyyəli ACL,    GPU mühiti, vLLM, korpus, gold set,
Tərlan: backend, təhlükəsizlik, deploy    Nurkalam: model, RAG, keyfiyyət

audit log, Compose, offline paket    retrieval, sitat, model müqayisəsi

Qərar verir    Sxem v2, ACL qaydası, deploy forması    Model və kvantlaşdırma, chunking, hybrid
axtarış, reranker lazımdırmı

Tərlan-ın ingest işi ilə Nurkalam-ın retrieval işi eyni payload sxemindən istifadə edir, ona görə sxem M0-
da dondurulur.

Ortaq fayllar yalnız PR ilə dəyişir: docker-compose.yml, requirements.txt, OpenAPI sənədi və Qdrant
payload sxemi. Sxemdə dəyişiklik varsa iki tərəf də təsdiqləməlidir.

Həftəlik ritm: bazar ertəsi 30 dəqiqəlik planlaşdırma, cümə günü inteqrasiya demo-su. GPU hər gün lazım
deyil: Tərlan mock vLLM ilə işləyir, ona görə GPU gecikməsi onu dayandırmır.


Texnologiyalar və nəyə görə
Mövcud stek dəyişmir, yalnız üç yeni həll əlavə olunur: sənəd səviyyəli ACL, model müqayisəsi üçün eval
harness və offline paket. Reranker, OCR və LoRA ilk pilota daxil deyil.

Qat    Seçim    Niyə

LLM    Qwen3.5-27B,    27B × 2 bayt ≈ 54 GB çəki; A100-də yerli FP8 yoxdur,
A100 80GB    buna görə BF16 məhdud kontekstlə başlayır,
INT4/AWQ ehtiyatdır. Azərbaycan dili Qwen2.5 ilə
müqayisə olunmadan qərar verilmir

Serving    vLLM, test    resept vLLM ≥ 0.17.0 tələb edir; əvvəlki qeyddəki
olunmuş build    0.9.0+ köhnəlib. --reasoning-parser qwen3 istifadə
sabitlənir    olunur

Embedding    bge-m3    Bir modeldə dense, sparse və multi-vector, 8192
token, 100+ dil (model kartı); ad və sənəd nömrələri
üçün sparse hissə hybrid axtarış verir

Vektor bazası    Qdrant    Payload filtri axtarış zamanı qoyulur; ACL
allowed_groups payload-ına bağlıdır. Sənəd bunun
daxili işləyişini izah etmədir, ona görə icazəsiz
sənədlərin nəticəyə düşməməsi adversarial testlə
yoxlanır

API    FastAPI, əvvəlcə    Tərlan və Nurkalam eyni müqaviləyə görə paralel
OpenAPI    işləyir; mock vLLM eyni müqaviləni təqlid edir
müqaviləsi

Auth    API key + qrup ACL    Pilot üçün kifayət edir; OIDC müştəri tələb edərsə
sonra

Sənəd çıxarılması    Mətn PDF və DOCX OCR pilotdan sonra, çünki ayrıca keyfiyyət və sürət
Qat    Seçim    Niyə

riski yaradır

Deploy    Docker Compose,    Müştəri hədəfidir; RunPod pod-da Docker işləmədiyi
çəkilər volume-da    üçün Docker dəstəkləyən GPU VM lazımdır (RunPod
sənədi)

Keyfiyyət    pytest + eval    Model qərarı hisslə yox, ölçülən nəticəyə görə verilir
JSONL +
adversarial ACL
suite

Gold set (40 sual) yalnız modelləri sıralamaq üçündür; qəbul həddləri ayrı saxlanılan 100–150 sualluq
setdə ölçülür.


İcra planı
Plan 13 həftədir və pilota qədər iki nəfərin yerləşdiyi ilk variantdır; ilk 2 həftədən sonra real sürətə görə
yenidən hesablanır.
icra planı · 2 axın, 13 həftə, 5 qapı

Kritik yol Nurkalam-dan keçir: RAG v1 həftə 7-də, model qərarı həftə 8-də bitir. N4 T2-nin ilk işləyən
ingest versiyasını (həftə 5-in sonu) gözləyir; mock vLLM sayəsində Tərlan GPU gözləmir, G1-də mock real
modellə əvəz olunur.

Paket    Kim    Həftə    Nə edilir    Niyə

M0    ikisi    1    OpenAPI, Qdrant payload v2,    Heç kim sonradan digərini
konfiqurasiya, eval formatı,    gözləməsin; ən bahalı dəyişiklik
uyğunluq matrisi, mock vLLM,    sxem dəyişikliyidir
ADR-lər, ZIP checksum və git

T1    Tərlan    2–3    Konfiqurasiya, struktur log, API    Sonrakı hər əməl testlə
key auth, pytest bazası    yoxlanmalıdır; auth ACL-in
əsasıdır

T2    Tərlan    4–6    /upload ingest, mətn çıxarma,    Retrieval bu sxemə söykənir,
sxem v2 (document_id,    ACL sonradan əlavə olunmur
chunk_id, page_number,
allowed_groups)

T3    Tərlan    7–8    Compose, healthcheck, volume,    Müştəri hədəfi budur
Qdrant ayrı servis

T4    Tərlan    8–10    Qrup ACL filtri, audit log,    İcazəsiz sənəd LLM kontekstinə
adversarial test dəsti    düşməməlidir, düşərsə sonra
geri almaq mümkün deyil

T5    Tərlan    10–11    Offline paket (image, çəkilər,    Air-gap müştərilər internet
checksum), backup və bərpa    olmadan qura bilməlidir (G3)

T6    Tərlan    11–13    Sadə veb UI (yükləmə, sual, sitat),    Pilot istifadəçisi yalnız API ilə
inteqrasiya, səhv düzəlişi    işləyə bilməz

N1    Nurkalam    2    Docker dəstəkləyən GPU mühiti,    RunPod pod-da Docker yoxdur,
vLLM/CUDA/driver/model    Compose başqa cür sınanmaz
uyğunluq matrisi

N2    Nurkalam    3    A100-də BF16 yükləmə, kontekst    RAG real modeldə işləməsə,
və ötürmə ölçüsü, mock-u real    qalan plan boşdur (G1)
vLLM ilə əvəz etmə

N3    Nurkalam    4–5    Korpus, gold-40, ayrı saxlanılan    Model seçimi və qəbul hədləri
100–150 sual, mətn çıxarma QA    ölçüyə söykənir

N4    Nurkalam    5–7    RAG v1: səhifə səviyyəli chunking,    Hallusinasiya institusional
hybrid axtarış, sitat, “cavab    müştəri üçün əsas risqdir,
yoxdur” rejimi    cavab mənbəyə istinad
Paket    Kim    Həftə    Nə edilir    Niyə

etməlidir

N5    Nurkalam    8    Qwen3.5 və Qwen2.5 müqayisəsi,    Azərbaycan dili keyfiyyəti ən
BF16 və INT4/AWQ    böyük bilinməyəndir (G2)

N6    Nurkalam    9–10    Retrieval tənzimi gold-40    Reranker yalnız ölçmə lazım
nəticələrinə görə, reranker    olduğunu göstərsə əlavə
lazımdırmı qərarı    olunur

N7    Nurkalam    11    Ayrı saxlanılan sual setində ölçmə    Qəbul hədləri tənzimdən ayrı
sualla yoxlanır

N8    Nurkalam    12–13    UAT, demo, runbook    Pilot qərarı ölçülmüş nəticəyə
görə verilir (G4)


Qəbul meyarları və qapılar
Hər qapı ölçülən şərtlə keçilir, hisslərə görə yox. Aşağıdakı ədədi həddlər başlanğıc təklifdir və B4
əsasında realistik səviyyəyə düzəldilir.

Qapı    Həftə    Keçid şərti

G0    1    OpenAPI, payload v2, konfiqurasiya, eval formatı və mock vLLM
dondurulub; iki tərəf təsdiqləyib

G1    3    Mock real vLLM ilə əvəz olunub; A100-də /upload → /ask uçdan-uca
işləyir; BF16 kontekst həddi və gecikmə ölçülüb

G2    8    RAG v1 gold-40-da ölçülüb; sitat və “cavab yoxdur” rejimi işləyir; model
qərarı ADR kimi yazılıb

G3    11    İcazəsiz sənəd adversarial testdə nəticəyə 0 dəfə düşür; offline quraşdırma
təmiz maşında smoke testi 100% keçir; backup bərpa olunur

G4    13    Ayrı saxlanılan setdə sitat ≥ 90%, “cavab yoxdur” ≥ 85%, Recall@5 ≥ 90%;
UAT keçib; runbook var


Əsas risklər və qərarlar
Risk    Nə vaxt görünür    Plan

A100 əlçatan deyil    G1, həftə 3    Tərlan mock vLLM ilə davam edir; GPU qısa
müddətə icarəyə götürülür

Azərbaycan dili keyfiyyəti    N5, həftə 8    Qwen2.5 ilə müqayisə; prompt və chunking
zəifdir    tənzimi; LoRA yalnız pilotdan sonra

Sxem və ya API dəyişir    İstənilən vaxt    M0-dan sonra dəyişiklik yalnız ADR və iki təsdiqlə
Risk    Nə vaxt görünür    Plan

Docker dəstəkləyən GPU    N1, həftə 2    Compose əvvəl GPU-suz mock ilə yoxlanır, GPU
mühiti yoxdur    hissəsi ayrıca

T2 gecikir, N4 gözləyir    Həftə 5–6    N4 əvvəlcə sadə skriptlə PDF/DOCX yükləyir, T2
sonra onu əvəz edir

Tərlan-ın yükü həftə 8–11    Həftə 8–11    UI sadə qalır, OCR pilotdan çıxarılır; lazım olsa
arası yüksəkdir (Compose,    Nurkalam test yazmaqda kömək edir
ACL, offline paket üst-üstə
düşür)

Planı dəqiqləşdirmək üçün qərar lazım olan məsələlər:

- ☐ Hər iki nəfərin həftədə neçə saat ayıra bilməsi və planın başlama tarixi
- ☐ İlk pilot müştəri, sənəd növləri və real korpusdan istifadə icazəsi
- ☐ Hədəf hardware: A100 80GB, yoxsa müştərinin öz GPU-su
- ☐ Docker dəstəkləyən GPU mühiti (VM, server və ya başqa provayder)
- ☐ Auth: API key + qrup ACL pilot üçün kifayətdirmi, yoxsa OIDC tələb olunur


Mənbələr
- vLLM resepti: Qwen3.5-27B
- Qwen3.5-27B-FP8 model kartı
- BGE-M3 model kartı
- Qdrant: filtering
- RunPod: Docker-in-Docker
- Paralel roadmap (3 nəfərlik variant)

A100-də yerli FP8 dəstəyinin olmaması ümumi biliydən götürülmüşdür və ayrıca səhifədən yoxlanmayıb.
Layihənin hazırki vəziyyəti əvvəlki seanslardan götürülmüşdür və plana başlamazdan əvvəl
təsdiqlənməlidir.
