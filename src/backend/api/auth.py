from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta
from typing import List

from database import get_async_session
from models import User
from schemas import UserCreate, UserResponse, UserLogin, Token, UserResponse
from auth import (
    get_password_hash, verify_password, create_access_token,
    authenticate_user, get_current_active_user, get_current_admin_user
)
from config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreate,
    session: AsyncSession = Depends(get_async_session)
):
    """Register a new user."""
    # Check if email already exists
    result = await session.execute(select(User).where(User.email == user_data.email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(user_data.password)
    user = User(email=user_data.email, hashed_password=hashed_password)
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user


@router.post("/login", response_model=Token)
async def login(
    form_data: UserLogin,
    session: AsyncSession = Depends(get_async_session)
):
    """Login with email and password."""
    user = await authenticate_user(session, form_data.email, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(
        data={"sub": str(user.id)},
        expires_delta=timedelta(minutes=settings.access_token_expire_minutes)
    )
    return Token(access_token=access_token, token_type="bearer")


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(
    current_user: User = Depends(get_current_active_user)
):
    """Get current user info."""
    return current_user


# Admin user management
admin_router = APIRouter(prefix="/admin/users", tags=["Admin - Users"])


@admin_router.get("", response_model=List[UserResponse])
async def list_users(
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """List all users (admin only)."""
    result = await session.execute(select(User).order_by(User.created_at.desc()))
    return result.scalars().all()


@admin_router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: int,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Get a specific user (admin only)."""
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@admin_router.put("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    is_active: bool = None,
    is_admin: bool = None,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Update user status (admin only)."""
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if is_active is not None:
        user.is_active = is_active
    if is_admin is not None:
        user.is_admin = is_admin
    
    session.add(user)
    await session.commit()
    await session.refresh(user)
    return user


@admin_router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Delete a user (admin only)."""
    if user_id == admin.id:
        raise HTTPException(status_code=400, detail="Cannot delete yourself")
    
    result = await session.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    await session.delete(user)
    await session.commit()