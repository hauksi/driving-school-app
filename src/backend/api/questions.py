from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List
import random

from database import get_async_session
from models import Category, Question, DifficultyLevel
from schemas import CategoryResponse, QuestionResponse, QuestionListResponse

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("", response_model=List[CategoryResponse])
async def list_categories(
    session: AsyncSession = Depends(get_async_session)
):
    """Get all categories with question counts."""
    result = await session.execute(select(Category).order_by(Category.name))
    categories = result.scalars().all()

    # Single grouped aggregate instead of one COUNT per category (avoids N+1).
    counts_result = await session.execute(
        select(Question.category_id, func.count(Question.id))
        .group_by(Question.category_id)
    )
    counts = {category_id: count for category_id, count in counts_result.all()}
    for cat in categories:
        cat.question_count = counts.get(cat.id, 0)

    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    """Get a specific category by ID."""
    result = await session.execute(select(Category).where(Category.id == category_id))
    category = result.scalar_one_or_none()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    # Update question count
    count_result = await session.execute(
        select(func.count(Question.id)).where(Question.category_id == category.id)
    )
    category.question_count = count_result.scalar() or 0
    
    return category


# Question endpoints
question_router = APIRouter(prefix="/questions", tags=["Questions"])


@question_router.get("", response_model=QuestionListResponse)
async def list_questions(
    category: Optional[int] = Query(None, description="Filter by category ID"),
    difficulty: Optional[DifficultyLevel] = Query(None, description="Filter by difficulty"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    session: AsyncSession = Depends(get_async_session)
):
    """Get paginated list of questions with optional filters."""
    filters = []
    if category:
        filters.append(Question.category_id == category)
    if difficulty:
        filters.append(Question.difficulty == difficulty)

    # Get total count with a direct COUNT (no ORDER BY/subquery overhead)
    count_result = await session.execute(
        select(func.count()).select_from(Question).where(*filters)
    )
    total = count_result.scalar() or 0

    # Apply pagination
    query = select(Question).where(*filters).offset((page - 1) * page_size).limit(page_size)
    result = await session.execute(query)
    questions = result.scalars().all()
    
    return QuestionListResponse(
        questions=questions,
        total=total,
        page=page,
        page_size=page_size
    )


@question_router.get("/random", response_model=List[QuestionResponse])
async def random_questions(
    count: int = Query(10, ge=1, le=100),
    category: Optional[int] = Query(None, description="Only this category"),
    exam: bool = Query(False, description="Spread over categories like the real test"),
    session: AsyncSession = Depends(get_async_session)
):
    """Random questions. With ``exam`` (and no category) each category gets as
    many questions as it has in the real test (12 traffic signs 1, 6 traffic
    signs 2, ...); any shortfall is filled from the rest."""
    query = select(Question)
    if category:
        query = query.where(Question.category_id == category)
    questions = list((await session.execute(query)).scalars().all())
    random.shuffle(questions)

    if not exam or category:
        return questions[:count]

    quotas = {
        c.id: c.exam_count
        for c in (await session.execute(select(Category))).scalars().all()
    }
    picked, rest = [], []
    for q in questions:
        if quotas.get(q.category_id, 0) > 0:
            quotas[q.category_id] -= 1
            picked.append(q)
        else:
            rest.append(q)
    picked = (picked + rest)[:count]
    random.shuffle(picked)
    return picked


@question_router.get("/{question_id}", response_model=QuestionResponse)
async def get_question(
    question_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    """Get a specific question by ID."""
    result = await session.execute(select(Question).where(Question.id == question_id))
    question = result.scalar_one_or_none()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    return question
