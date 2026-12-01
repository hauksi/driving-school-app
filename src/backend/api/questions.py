from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import or_
from typing import Optional, List
from datetime import datetime, timezone
import json

from database import get_async_session
from models import Category, Question, DifficultyLevel, User
from schemas import (
    CategoryResponse, CategoryCreate, CategoryUpdate,
    QuestionResponse, QuestionCreate, QuestionUpdate, QuestionListResponse,
    PaginationParams
)
from auth import get_current_admin_user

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


@router.post("", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    category: CategoryCreate,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Create a new category (admin only)."""
    db_category = Category(
        name=category.name,
        name_icelandic=category.name_icelandic,
        topics=json.dumps(category.topics),
        focus=category.focus,
    )
    session.add(db_category)
    await session.commit()
    await session.refresh(db_category)
    return db_category


@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: int,
    category: CategoryUpdate,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Update a category (admin only)."""
    result = await session.execute(select(Category).where(Category.id == category_id))
    db_category = result.scalar_one_or_none()
    if not db_category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    update_data = category.model_dump(exclude_unset=True)
    if "topics" in update_data:
        update_data["topics"] = json.dumps(update_data["topics"])
    
    for key, value in update_data.items():
        setattr(db_category, key, value)
    
    db_category.updated_at = datetime.now(timezone.utc)
    session.add(db_category)
    await session.commit()
    await session.refresh(db_category)
    return db_category


@router.delete("/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(
    category_id: int,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Delete a category (admin only)."""
    result = await session.execute(select(Category).where(Category.id == category_id))
    category = result.scalar_one_or_none()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    await session.delete(category)
    await session.commit()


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


@question_router.post("", response_model=QuestionResponse, status_code=status.HTTP_201_CREATED)
async def create_question(
    question: QuestionCreate,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Create a new question (admin only)."""
    # Verify category exists
    cat_result = await session.execute(select(Category).where(Category.id == question.category_id))
    if not cat_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Category not found")
    
    db_question = Question(**question.model_dump())
    session.add(db_question)
    await session.commit()
    await session.refresh(db_question)
    return db_question


@question_router.put("/{question_id}", response_model=QuestionResponse)
async def update_question(
    question_id: int,
    question: QuestionUpdate,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Update a question (admin only)."""
    result = await session.execute(select(Question).where(Question.id == question_id))
    db_question = result.scalar_one_or_none()
    if not db_question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Verify category if provided
    if question.category_id:
        cat_result = await session.execute(select(Category).where(Category.id == question.category_id))
        if not cat_result.scalar_one_or_none():
            raise HTTPException(status_code=404, detail="Category not found")
    
    update_data = question.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_question, key, value)
    
    db_question.updated_at = datetime.now(timezone.utc)
    session.add(db_question)
    await session.commit()
    await session.refresh(db_question)
    return db_question


@question_router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_question(
    question_id: int,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Delete a question (admin only)."""
    result = await session.execute(select(Question).where(Question.id == question_id))
    question = result.scalar_one_or_none()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    await session.delete(question)
    await session.commit()