import os

# vLLM və Qdrant servislərinin ünvanları — docker-compose.yml-dəki
# "environment" bölməsindən gəlir (servis adları şəbəkə daxilində DNS kimi işləyir)
QDRANT_URL = os.getenv("QDRANT_URL", "http://qdrant:6333")
VLLM_URL = os.getenv("VLLM_URL", "http://vllm:8000")

# İstifadə olunan modellərin adları
LLM_MODEL_NAME = os.getenv("LLM_MODEL_NAME", "Qwen/Qwen3.5-27B-FP8")
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "BAAI/bge-m3")

# Qdrant-da sənədlərin saxlanacağı "collection" (cədvələ bənzəyir) adı
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "documents")

# Chunking parametrləri: sənəd neçə simvoldan ibarət hissələrə bölünsün
# və hissələr arasında neçə simvol üst-üstə düşsün (kontekstin qırılmaması üçün)
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "100"))

# Sual verildikdə Qdrant-dan neçə ən uyğun parça çəkilsin
TOP_K = int(os.getenv("TOP_K", "3"))
