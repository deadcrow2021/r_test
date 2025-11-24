from datetime import datetime
from typing import List, Optional
import re

from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field, field_validator


class AskRequest(BaseModel):
    question: str


class AskResponseDTO(BaseModel):
    answer: str
    sources: List[str]
    tokens_used: int
    processing_time: float


class DocumentResponse(BaseModel):
    message: str
    document_id: str
    filename: str


class QuestionHistoryDTO(BaseModel):
    question: str
    answer: str
    tokens_used: int
    sources: List[str]

class LLMResponseDTO(BaseModel):
    answer: str
    tokens_used: int
    sources: List[str]