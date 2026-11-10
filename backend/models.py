from pydantic import BaseModel
from typing import List


class AskRequest(BaseModel):
    """/ask endpoint-inə göndəriləcək sorğunun forması"""
    question: str


class SourceChunk(BaseModel):
    """Cavabın hansı sənəd hissəsindən gəldiyini göstərmək üçün"""
    text: str
    source: str
    score: float


class AskResponse(BaseModel):
    """/ask endpoint-inin qaytaracağı cavabın forması"""
    answer: str
    sources: List[SourceChunk]


class UploadResponse(BaseModel):
    """/upload endpoint-inin qaytaracağı cavabın forması"""
    filename: str
    chunks_added: int
