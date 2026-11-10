from fastapi import FastAPI, UploadFile, File, HTTPException
from sentence_transformers import SentenceTransformer

import config
from models import AskRequest, AskResponse, SourceChunk, UploadResponse
from document_processor import extract_text, chunk_text
from vector_store import VectorStore
from llm_client import LLMClient

app = FastAPI(title="RAG Backend")

# Bu obyektlər server işə düşəndə BİR DƏFƏ yaradılır və hər sorğuda
# təkrar yüklənmir — modelin hər sorğuda yenidən yüklənməsi çox yavaş olardı
embedder = SentenceTransformer(config.EMBEDDING_MODEL_NAME)
vector_size = embedder.get_sentence_embedding_dimension()

vector_store = VectorStore(
    url=config.QDRANT_URL,
    collection_name=config.COLLECTION_NAME,
    vector_size=vector_size,
)

llm = LLMClient(base_url=config.VLLM_URL, model_name=config.LLM_MODEL_NAME)


@app.get("/health")
def health():
    """Konteynerin işlək olub-olmadığını yoxlamaq üçün sadə endpoint."""
    return {"status": "ok"}


@app.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """Sənədi qəbul edir, mətni çıxarır, hissələyir, embedding edir və Qdrant-a yazır."""
    file_bytes = await file.read()

    try:
        text = extract_text(file.filename, file_bytes)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    chunks = chunk_text(text, config.CHUNK_SIZE, config.CHUNK_OVERLAP)
    if not chunks:
        raise HTTPException(status_code=400, detail="Sənəddən mətn çıxarıla bilmədi")

    vectors = embedder.encode(chunks).tolist()
    vector_store.add_chunks(chunks, vectors, source=file.filename)

    return UploadResponse(filename=file.filename, chunks_added=len(chunks))


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    """İstifadəçi sualını qəbul edir, uyğun sənəd hissələrini tapır və LLM-dən cavab alır."""
    query_vector = embedder.encode(request.question).tolist()
    results = vector_store.search(query_vector, top_k=config.TOP_K)

    if not results:
        context = ""
        sources = []
    else:
        context = "\n\n".join(r.payload["text"] for r in results)
        sources = [
            SourceChunk(text=r.payload["text"], source=r.payload["source"], score=r.score)
            for r in results
        ]

    answer = llm.generate_answer(request.question, context)
    return AskResponse(answer=answer, sources=sources)
