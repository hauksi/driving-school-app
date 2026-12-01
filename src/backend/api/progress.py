from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlmodel import select, func, and_
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import desc
from typing import Optional, List
from datetime import datetime, timezone
import uuid

from database import get_async_session
from models import User, Question, Attempt, TestSession, UserProgress, Category
from schemas import (
    AttemptCreate, AttemptResponse, SubmitAnswerRequest, SubmitAnswerResponse,
    TestSessionCreate, TestSessionUpdate, TestSessionResponse,
    UserProgressResponse, OverallProgressResponse
)
from auth import get_current_active_user

router = APIRouter(prefix="/attempts", tags=["Attempts"])


@router.post("", response_model=SubmitAnswerResponse, status_code=status.HTTP_201_CREATED)
async def submit_answer(
    request: SubmitAnswerRequest,
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Submit an answer to a question."""
    # Get the question
    q_result = await session.execute(select(Question).where(Question.id == request.question_id))
    question = q_result.scalar_one_or_none()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    is_correct = request.answer == question.answer
    
    # Create attempt record
    attempt = Attempt(
        user_id=current_user.id,
        question_id=question.id,
        session_id=request.session_id,
        answer=request.answer,
        is_correct=is_correct,
    )
    session.add(attempt)
    
    # Update test session if provided
    test_session = None
    if request.session_id:
        ts_result = await session.execute(select(TestSession).where(TestSession.id == request.session_id))
        test_session = ts_result.scalar_one_or_none()
        if test_session and test_session.user_id == current_user.id:
            test_session.questions_answered += 1
            if is_correct:
                test_session.questions_correct += 1
            session.add(test_session)
    
    # Update user progress for this category
    progress_result = await session.execute(
        select(UserProgress).where(
            and_(
                UserProgress.user_id == current_user.id,
                UserProgress.category_id == question.category_id
            )
        )
    )
    progress = progress_result.scalar_one_or_none()
    
    if not progress:
        progress = UserProgress(
            user_id=current_user.id,
            category_id=question.category_id,
            questions_answered=0,
            questions_correct=0,
            streak=0,
        )
    
    progress.questions_answered += 1
    if is_correct:
        progress.questions_correct += 1
        progress.streak += 1
    else:
        progress.streak = 0
    progress.last_answered_at = datetime.now(timezone.utc)
    session.add(progress)
    
    await session.commit()
    await session.refresh(attempt)
    await session.refresh(progress)
    
    # Get question with category for response
    await session.refresh(question)
    
    return SubmitAnswerResponse(
        is_correct=is_correct,
        correct_answer=question.answer,
        explanation=question.explanation,
        question=question,
        progress=progress
    )


@router.get("", response_model=List[AttemptResponse])
async def get_user_attempts(
    session_id: Optional[int] = Query(None, description="Filter by test session"),
    limit: int = Query(50, ge=1, le=200),
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Get user's attempt history."""
    query = select(Attempt).where(Attempt.user_id == current_user.id).order_by(desc(Attempt.timestamp))
    
    if session_id:
        query = query.where(Attempt.session_id == session_id)
    
    query = query.limit(limit)
    result = await session.execute(query)
    attempts = result.scalars().all()
    
    # Load questions for each attempt
    for attempt in attempts:
        q_result = await session.execute(select(Question).where(Question.id == attempt.question_id))
        attempt.question = q_result.scalar_one_or_none()
    
    return attempts


# Test Sessions
session_router = APIRouter(prefix="/test-sessions", tags=["Test Sessions"])


@session_router.post("", response_model=TestSessionResponse, status_code=status.HTTP_201_CREATED)
async def create_test_session(
    session_data: TestSessionCreate,
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Start a new test session."""
    # Verify category if provided
    if session_data.category_id:
        cat_result = await session.execute(select(Category).where(Category.id == session_data.category_id))
        if not cat_result.scalar_one_or_none():
            raise HTTPException(status_code=404, detail="Category not found")
    
    test_session = TestSession(
        user_id=current_user.id,
        category_id=session_data.category_id,
        language=session_data.language,
    )
    session.add(test_session)
    await session.commit()
    await session.refresh(test_session)
    return test_session


@session_router.get("", response_model=List[TestSessionResponse])
async def list_test_sessions(
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Get user's test sessions."""
    result = await session.execute(
        select(TestSession).where(TestSession.user_id == current_user.id).order_by(desc(TestSession.started_at))
    )
    return result.scalars().all()


@session_router.get("/{session_id}", response_model=TestSessionResponse)
async def get_test_session(
    session_id: int,
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Get a specific test session."""
    result = await session.execute(
        select(TestSession).where(
            and_(TestSession.id == session_id, TestSession.user_id == current_user.id)
        )
    )
    test_session = result.scalar_one_or_none()
    if not test_session:
        raise HTTPException(status_code=404, detail="Test session not found")
    return test_session


@session_router.put("/{session_id}", response_model=TestSessionResponse)
async def update_test_session(
    session_id: int,
    session_data: TestSessionUpdate,
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Complete a test session."""
    result = await session.execute(
        select(TestSession).where(
            and_(TestSession.id == session_id, TestSession.user_id == current_user.id)
        )
    )
    test_session = result.scalar_one_or_none()
    if not test_session:
        raise HTTPException(status_code=404, detail="Test session not found")
    
    update_data = session_data.model_dump(exclude_unset=True)
    if "completed_at" in update_data and update_data["completed_at"]:
        test_session.completed_at = update_data["completed_at"]
    if "questions_answered" in update_data:
        test_session.questions_answered = update_data["questions_answered"]
    if "questions_correct" in update_data:
        test_session.questions_correct = update_data["questions_correct"]
    if "score" in update_data:
        test_session.score = update_data["score"]
    if "passed" in update_data:
        test_session.passed = update_data["passed"]
    
    # Auto-calculate score and pass status if completed
    if test_session.completed_at and test_session.questions_answered > 0:
        test_session.score = int((test_session.questions_correct / test_session.questions_answered) * 100)
        test_session.passed = test_session.score >= 90  # 90% pass mark
    
    session.add(test_session)
    await session.commit()
    await session.refresh(test_session)
    return test_session


# Progress
progress_router = APIRouter(prefix="/progress", tags=["Progress"])


@progress_router.get("", response_model=OverallProgressResponse)
async def get_overall_progress(
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Get user's overall progress across all categories."""
    # Get all progress records
    result = await session.execute(
        select(UserProgress).where(UserProgress.user_id == current_user.id)
    )
    progress_list = result.scalars().all()
    
    # Get category info for each
    category_ids = [p.category_id for p in progress_list]
    cat_result = await session.execute(select(Category).where(Category.id.in_(category_ids)))
    categories = {c.id: c for c in cat_result.scalars().all()}
    
    total_answered = sum(p.questions_answered for p in progress_list)
    total_correct = sum(p.questions_correct for p in progress_list)
    overall_accuracy = (total_correct / total_answered * 100) if total_answered > 0 else 0
    
    current_streak = max((p.streak for p in progress_list), default=0)
    
    # Get best streak from all attempts
    attempt_result = await session.execute(
        select(Attempt).where(
            and_(Attempt.user_id == current_user.id, Attempt.is_correct == True)
        ).order_by(Attempt.timestamp)
    )
    attempts = attempt_result.scalars().all()
    
    best_streak = 0
    current = 0
    for a in attempts:
        current += 1
        best_streak = max(best_streak, current)
    # Note: this is simplified - in reality you'd track streaks per session
    
    return OverallProgressResponse(
        total_questions_answered=total_answered,
        total_questions_correct=total_correct,
        overall_accuracy=round(overall_accuracy, 2),
        categories=progress_list,
        current_streak=current_streak,
        best_streak=best_streak
    )


@progress_router.get("/category/{category_id}", response_model=UserProgressResponse)
async def get_category_progress(
    category_id: int,
    session: AsyncSession = Depends(get_async_session),
    current_user: User = Depends(get_current_active_user)
):
    """Get user's progress for a specific category."""
    result = await session.execute(
        select(UserProgress).where(
            and_(UserProgress.user_id == current_user.id, UserProgress.category_id == category_id)
        )
    )
    progress = result.scalar_one_or_none()
    if not progress:
        # Return zero progress
        return UserProgressResponse(
            id=0,
            user_id=current_user.id,
            category_id=category_id,
            questions_answered=0,
            questions_correct=0,
            last_answered_at=None,
            streak=0,
            created_at=datetime.now(timezone.utc),
            updated_at=datetime.now(timezone.utc),
        )
    return progress