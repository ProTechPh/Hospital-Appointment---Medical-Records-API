from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.staff import Staff
from app.models.department import Department
from app.models.user import User, UserRole
from app.schemas.staff import StaffCreate, StaffUpdate, StaffResponse
from app.dependencies import get_current_active_user, require_admin

router = APIRouter()


@router.post("/", response_model=StaffResponse, status_code=status.HTTP_201_CREATED)
async def create_staff(
    staff_data: StaffCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    result = await db.execute(
        select(Staff).where(Staff.user_id == staff_data.user_id)
    )
    existing_staff = result.scalar_one_or_none()
    
    if existing_staff:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Staff already exists for this user"
        )
    
    department_result = await db.execute(
        select(Department).where(Department.id == staff_data.department_id)
    )
    department = department_result.scalar_one_or_none()
    
    if not department:
        raise HTTPException(status_code=404, detail="Department not found")
    
    new_staff = Staff(**staff_data.model_dump())
    db.add(new_staff)
    await db.commit()
    await db.refresh(new_staff)
    
    return new_staff


@router.get("/", response_model=List[StaffResponse])
async def get_staff(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    department_id: Optional[int] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = select(Staff)
    
    if department_id:
        query = query.where(Staff.department_id == department_id)
    
    query = query.offset(skip).limit(limit).order_by(Staff.created_at.desc())
    result = await db.execute(query)
    staff_list = result.scalars().all()
    
    return staff_list


@router.get("/{staff_id}", response_model=StaffResponse)
async def get_staff_member(
    staff_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    result = await db.execute(
        select(Staff).where(Staff.id == staff_id)
    )
    staff = result.scalar_one_or_none()
    
    if not staff:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    return staff


@router.put("/{staff_id}", response_model=StaffResponse)
async def update_staff(
    staff_id: int,
    staff_data: StaffUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    result = await db.execute(
        select(Staff).where(Staff.id == staff_id)
    )
    staff = result.scalar_one_or_none()
    
    if not staff:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    if staff_data.department_id:
        department_result = await db.execute(
            select(Department).where(Department.id == staff_data.department_id)
        )
        department = department_result.scalar_one_or_none()
        
        if not department:
            raise HTTPException(status_code=404, detail="Department not found")
    
    update_data = staff_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(staff, field, value)
    
    await db.commit()
    await db.refresh(staff)
    
    return staff


@router.delete("/{staff_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_staff(
    staff_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    result = await db.execute(
        select(Staff).where(Staff.id == staff_id)
    )
    staff = result.scalar_one_or_none()
    
    if not staff:
        raise HTTPException(status_code=404, detail="Staff member not found")
    
    db.delete(staff)
    await db.commit()
    
    return None

