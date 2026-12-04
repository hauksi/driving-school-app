from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from typing import Optional, List
from enum import Enum


class DifficultyLevel(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


class Category(SQLModel, table=True):
    __tablename__ = "categories"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    name_icelandic: str
    question_count: int = Field(default=0)
    # How many questions of this category the real 50-question test has.
    exam_count: int = Field(default=0)
    topics: str = Field(default="")
    focus: str
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    
    # Relationships
    questions: List["Question"] = Relationship(back_populates="category")


class Question(SQLModel, table=True):
    __tablename__ = "questions"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    category_id: int = Field(foreign_key="categories.id", index=True)
    question: str
    image_ref: Optional[str] = Field(default=None)
    # For questions made from a multiple-choice question: the answer that the
    # learner judges right or wrong. None for plain true/false statements.
    proposed_answer: Optional[str] = Field(default=None)
    answer: bool
    explanation: str
    difficulty: DifficultyLevel = Field(default=DifficultyLevel.MEDIUM)
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    
    # Relationships
    category: Optional[Category] = Relationship(back_populates="questions")


class RoadSignSeries(str, Enum):
    WARNING = "100"
    PRIORITY = "200"
    PROHIBITORY = "300"
    MANDATORY = "400"
    SPECIAL_REGULATION = "500"
    INFORMATION = "600"
    DIRECTION_SERVICE = "700"
    SUPPLEMENTARY = "800"
    OTHER = "900"


class RoadSign(SQLModel, table=True):
    __tablename__ = "road_signs"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    series: str = Field(index=True)
    code: str = Field(index=True)
    name_icelandic: str
    name_en: str
    description: str
    shape: str
    colors: str
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
