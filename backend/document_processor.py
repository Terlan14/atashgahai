import io
from pypdf import PdfReader
from docx import Document as DocxDocument


def extract_text(filename: str, file_bytes: bytes) -> str:
    """Fayl formatına görə mətni çıxarır. Hazırda PDF, DOCX, TXT/MD dəstəklənir."""
    lower = filename.lower()

    if lower.endswith(".pdf"):
        reader = PdfReader(io.BytesIO(file_bytes))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    elif lower.endswith(".docx"):
        doc = DocxDocument(io.BytesIO(file_bytes))
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)

    elif lower.endswith(".txt") or lower.endswith(".md"):
        return file_bytes.decode("utf-8", errors="ignore")

    else:
        raise ValueError(f"Dəstəklənməyən fayl formatı: {filename}")


def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """
    Uzun mətni kiçik hissələrə (chunk) bölür.
    'overlap' hissələr arasında üst-üstə düşən simvol sayıdır —
    bu, bir cümlənin iki hissə arasında bölünüb mənasını itirməsinin
    qarşısını almaq üçündür.
    """
    text = text.strip()
    if not text:
        return []

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap

    return chunks
