from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional, List

from database import get_async_session
from models import RoadSign, User
from schemas import (
    RoadSignResponse, RoadSignCreate, RoadSignUpdate, RoadSignListResponse
)
from auth import get_current_admin_user

router = APIRouter(prefix="/road-signs", tags=["Road Signs"])


SERIES_NAMES = {
    "100": "Warning Signs",
    "200": "Priority Signs",
    "300": "Prohibitory Signs",
    "400": "Mandatory Signs",
    "500": "Special Regulation Signs",
    "600": "Information Signs",
    "700": "Direction & Service Signs",
    "800": "Supplementary Panels",
    "900": "Other Signs",
}


@router.get("", response_model=RoadSignListResponse)
async def list_road_signs(
    series: Optional[str] = Query(None, description="Filter by series (e.g., '100')"),
    code: Optional[str] = Query(None, description="Filter by exact code (e.g., '100.1')"),
    search: Optional[str] = Query(None, description="Search in name or description"),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    session: AsyncSession = Depends(get_async_session)
):
    """Get paginated list of road signs with optional filters."""
    filters = []
    if series:
        filters.append(RoadSign.series == series)
    if code:
        filters.append(RoadSign.code == code)
    if search:
        search_term = f"%{search}%"
        filters.append(
            (RoadSign.name_icelandic.ilike(search_term)) |
            (RoadSign.name_en.ilike(search_term)) |
            (RoadSign.description.ilike(search_term))
        )

    # Get total count with a direct COUNT (no ORDER BY/subquery overhead)
    count_result = await session.execute(
        select(func.count()).select_from(RoadSign).where(*filters)
    )
    total = count_result.scalar() or 0

    # Apply pagination
    query = (
        select(RoadSign)
        .where(*filters)
        .order_by(RoadSign.series, RoadSign.code)
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    result = await session.execute(query)
    signs = result.scalars().all()
    
    return RoadSignListResponse(
        signs=signs,
        total=total,
        page=page,
        page_size=page_size
    )


@router.get("/series", response_model=List[dict])
async def get_series():
    """Get all sign series with names."""
    return [{"code": k, "name": v} for k, v in SERIES_NAMES.items()]


@router.get("/{sign_id}", response_model=RoadSignResponse)
async def get_road_sign(
    sign_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    """Get a specific road sign by ID."""
    result = await session.execute(select(RoadSign).where(RoadSign.id == sign_id))
    sign = result.scalar_one_or_none()
    if not sign:
        raise HTTPException(status_code=404, detail="Road sign not found")
    return sign


@router.post("", response_model=RoadSignResponse, status_code=status.HTTP_201_CREATED)
async def create_road_sign(
    sign: RoadSignCreate,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Create a new road sign (admin only)."""
    db_sign = RoadSign(**sign.model_dump())
    session.add(db_sign)
    await session.commit()
    await session.refresh(db_sign)
    return db_sign


@router.put("/{sign_id}", response_model=RoadSignResponse)
async def update_road_sign(
    sign_id: int,
    sign: RoadSignUpdate,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Update a road sign (admin only)."""
    result = await session.execute(select(RoadSign).where(RoadSign.id == sign_id))
    db_sign = result.scalar_one_or_none()
    if not db_sign:
        raise HTTPException(status_code=404, detail="Road sign not found")
    
    update_data = sign.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_sign, key, value)
    
    session.add(db_sign)
    await session.commit()
    await session.refresh(db_sign)
    return db_sign


@router.delete("/{sign_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_road_sign(
    sign_id: int,
    session: AsyncSession = Depends(get_async_session),
    admin: User = Depends(get_current_admin_user)
):
    """Delete a road sign (admin only)."""
    result = await session.execute(select(RoadSign).where(RoadSign.id == sign_id))
    sign = result.scalar_one_or_none()
    if not sign:
        raise HTTPException(status_code=404, detail="Road sign not found")
    
    await session.delete(sign)
    await session.commit()