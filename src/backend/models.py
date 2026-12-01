from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime, timezone
from typing import Optional, List
from enum import Enum
import uuid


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
    answer: bool
    explanation: str
    difficulty: DifficultyLevel = Field(default=DifficultyLevel.MEDIUM)
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    
    # Relationships
    category: Optional[Category] = Relationship(back_populates="questions")
    attempts: List["Attempt"] = Relationship(back_populates="question")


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


class User(SQLModel, table=True):
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    is_admin: bool = Field(default=False)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    
    # Relationships
    progress: List["UserProgress"] = Relationship(back_populates="user")
    attempts: List["Attempt"] = Relationship(back_populates="user")
    sessions: List["TestSession"] = Relationship(back_populates="user")


class UserProgress(SQLModel, table=True):
    __tablename__ = "user_progress"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    category_id: int = Field(foreign_key="categories.id", index=True)
    questions_answered: int = Field(default=0)
    questions_correct: int = Field(default=0)
    last_answered_at: Optional[datetime] = Field(default=None)
    streak: int = Field(default=0)
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    
    # Relationships
    user: Optional[User] = Relationship(back_populates="progress")
    category: Optional[Category] = Relationship()


class TestSession(SQLModel, table=True):
    __tablename__ = "test_sessions"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    category_id: Optional[int] = Field(foreign_key="categories.id", index=True, default=None)
    started_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: Optional[datetime] = Field(default=None)
    questions_answered: int = Field(default=0)
    questions_correct: int = Field(default=0)
    score: int = Field(default=0)
    passed: bool = Field(default=False)
    language: str = Field(default="en")
    created_at: datetime = Field(default_factory=now_utc)
    updated_at: datetime = Field(default_factory=now_utc)
    
    # Relationships
    user: Optional[User] = Relationship(back_populates="sessions")
    category: Optional[Category] = Relationship()
    attempts: List["Attempt"] = Relationship(back_populates="session")


class Attempt(SQLModel, table=True):
    __tablename__ = "attempts"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id", index=True)
    question_id: int = Field(foreign_key="questions.id", index=True)
    session_id: Optional[int] = Field(foreign_key="test_sessions.id", index=True, default=None)
    answer: bool
    is_correct: bool
    timestamp: datetime = Field(default_factory=now_utc)
    
    # Relationships
    user: Optional[User] = Relationship(back_populates="attempts")
    question: Optional[Question] = Relationship(back_populates="attempts")
    session: Optional[TestSession] = Relationship(back_populates="attempts")