from datetime import datetime

from sqlalchemy import (
    JSON,
    Column,
    Integer,
    DateTime,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from src.infrastructure.drivers.db.base import Base


class QuestionHistory(Base):
    __tablename__ = "question_history"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    answer: Mapped[str] = mapped_column(Text, nullable=False)
    tokens_used = Column(Integer, default=0, nullable=False)
    sources = Column(JSON, default=[])
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())
