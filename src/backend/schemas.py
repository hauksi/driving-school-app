from pydantic import BaseModel, Field, field_validator, ConfigDict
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


class CategoryResponse(CategoryBase):
    id: int
    question_count: int
    exam_count: int = 0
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
    proposed_answer: Optional[str] = None
    answer: bool
    explanation: str
    difficulty: DifficultyLevel = DifficultyLevel.MEDIUM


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


# Pagination
class PaginationParams(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=20, ge=1, le=100)
