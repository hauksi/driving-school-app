from pydantic import BaseModel, EmailStr, Field, field_validator, ConfigDict
from datetime import datetime
from typing import Optional, List
from enum import Enum
import json


class DifficultyLevel(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class CategoryBase(BaseModel):
    name: str
    name_icelandic: str
    topics: List[str] = []
    focus: str


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    name_icelandic: Optional[str] = None
    topics: Optional[List[str]] = None
    focus: Optional[str] = None


class CategoryResponse(CategoryBase):
    id: int
    question_count: int
    created_at: datetime
    updated_at: datetime
    
    @field_validator('topics', mode='before')
    @classmethod
    def parse_topics(cls, v):
        if isinstance(v, str):
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                return []
        return v or []
    
    model_config = ConfigDict(from_attributes=True)


class QuestionBase(BaseModel):
    category_id: int
    question: str
    image_ref: Optional[str] = None
    answer: bool
    explanation: str
    difficulty: DifficultyLevel = DifficultyLevel.MEDIUM


class QuestionCreate(QuestionBase):
    pass


class QuestionUpdate(BaseModel):
    category_id: Optional[int] = None
    question: Optional[str] = None
    image_ref: Optional[str] = None
    answer: Optional[bool] = None
    explanation: Optional[str] = None
    difficulty: Optional[DifficultyLevel] = None


class QuestionResponse(QuestionBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class QuestionListResponse(BaseModel):
    questions: List[QuestionResponse]
    total: int
    page: int
    page_size: int


class RoadSignBase(BaseModel):
    series: str
    code: str
    name_icelandic: str
    name_en: str
    description: str
    shape: str
    colors: str


class RoadSignCreate(RoadSignBase):
    pass


class RoadSignUpdate(BaseModel):
    series: Optional[str] = None
    code: Optional[str] = None
    name_icelandic: Optional[str] = None
    name_en: Optional[str] = None
    description: Optional[str] = None
    shape: Optional[str] = None
    colors: Optional[str] = None


class RoadSignResponse(RoadSignBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class RoadSignListResponse(BaseModel):
    signs: List[RoadSignResponse]
    total: int
    page: int
    page_size: int


# Auth schemas
class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(min_length=8)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None


class UserResponse(UserBase):
    id: int
    is_admin: bool
    is_active: bool
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Progress schemas
class UserProgressBase(BaseModel):
    category_id: int
    questions_answered: int = 0
    questions_correct: int = 0
    streak: int = 0


class UserProgressCreate(UserProgressBase):
    pass


class UserProgressUpdate(BaseModel):
    questions_answered: Optional[int] = None
    questions_correct: Optional[int] = None
    last_answered_at: Optional[datetime] = None
    streak: Optional[int] = None


class UserProgressResponse(UserProgressBase):
    id: int
    user_id: int
    last_answered_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class OverallProgressResponse(BaseModel):
    total_questions_answered: int
    total_questions_correct: int
    overall_accuracy: float
    categories: List[UserProgressResponse]
    current_streak: int
    best_streak: int


# Test Session schemas
class TestSessionBase(BaseModel):
    category_id: Optional[int] = None
    language: str = "en"


class TestSessionCreate(TestSessionBase):
    pass


class TestSessionUpdate(BaseModel):
    completed_at: Optional[datetime] = None
    questions_answered: Optional[int] = None
    questions_correct: Optional[int] = None
    score: Optional[int] = None
    passed: Optional[bool] = None


class TestSessionResponse(TestSessionBase):
    id: int
    user_id: int
    started_at: datetime
    completed_at: Optional[datetime]
    questions_answered: int
    questions_correct: int
    score: int
    passed: bool
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Attempt schemas
class AttemptBase(BaseModel):
    question_id: int
    answer: bool


class AttemptCreate(AttemptBase):
    session_id: Optional[int] = None


class AttemptResponse(AttemptBase):
    id: int
    user_id: int
    session_id: Optional[int]
    is_correct: bool
    timestamp: datetime
    question: Optional[QuestionResponse] = None
    
    model_config = ConfigDict(from_attributes=True)


class SubmitAnswerRequest(BaseModel):
    question_id: int
    answer: bool
    session_id: Optional[int] = None


class SubmitAnswerResponse(BaseModel):
    is_correct: bool
    correct_answer: bool
    explanation: str
    question: QuestionResponse
    progress: UserProgressResponse


# Pagination
class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)