from pydantic import BaseModel
from typing import List


class Source(BaseModel):
    file: str
    symbol: str | None = None
    symbol_type: str | None = None
    start_line: int | None = None
    end_line: int | None = None
    score: float


class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: List[Source]
