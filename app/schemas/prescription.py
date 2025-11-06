from pydantic import BaseModel
from typing import Optional
from datetime import date, datetime


class PrescriptionCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int] = None
    medication_name: str
    dosage: str
    frequency: str
    duration: str
    instructions: Optional[str] = None
    prescribed_date: date


class PrescriptionUpdate(BaseModel):
    medication_name: Optional[str] = None
    dosage: Optional[str] = None
    frequency: Optional[str] = None
    duration: Optional[str] = None
    instructions: Optional[str] = None


class PrescriptionResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_id: Optional[int]
    medication_name: str
    dosage: str
    frequency: str
    duration: str
    instructions: Optional[str]
    prescribed_date: date
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

