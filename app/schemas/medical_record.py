from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.medical_record import RecordType


class MedicalRecordCreate(BaseModel):
    patient_id: int
    doctor_id: int
    record_type: RecordType
    title: str
    description: Optional[str] = None


class MedicalRecordUpdate(BaseModel):
    record_type: Optional[RecordType] = None
    title: Optional[str] = None
    description: Optional[str] = None


class MedicalRecordResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    record_type: RecordType
    title: str
    description: Optional[str]
    file_path: Optional[str]
    file_name: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

