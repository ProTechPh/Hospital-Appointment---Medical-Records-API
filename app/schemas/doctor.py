from pydantic import BaseModel
from typing import Optional
from datetime import datetime, time


class DoctorCreate(BaseModel):
    user_id: int
    department_id: int
    first_name: str
    last_name: str
    specialization: str
    license_number: str
    phone: Optional[str] = None
    email: Optional[str] = None
    consultation_fee: Optional[int] = None
    working_hours_start: Optional[time] = None
    working_hours_end: Optional[time] = None


class DoctorUpdate(BaseModel):
    department_id: Optional[int] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    specialization: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    consultation_fee: Optional[int] = None
    working_hours_start: Optional[time] = None
    working_hours_end: Optional[time] = None


class DoctorResponse(BaseModel):
    id: int
    user_id: int
    department_id: int
    first_name: str
    last_name: str
    specialization: str
    license_number: str
    phone: Optional[str]
    email: Optional[str]
    consultation_fee: Optional[int]
    working_hours_start: Optional[time]
    working_hours_end: Optional[time]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

