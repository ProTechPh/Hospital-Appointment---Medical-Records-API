from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class StaffCreate(BaseModel):
    user_id: int
    department_id: int
    first_name: str
    last_name: str
    position: str
    phone: Optional[str] = None
    email: Optional[str] = None


class StaffUpdate(BaseModel):
    department_id: Optional[int] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    position: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class StaffResponse(BaseModel):
    id: int
    user_id: int
    department_id: int
    first_name: str
    last_name: str
    position: str
    phone: Optional[str]
    email: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

