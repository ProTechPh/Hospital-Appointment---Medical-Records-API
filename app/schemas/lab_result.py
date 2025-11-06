from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.lab_result import LabResultStatus


class LabResultCreate(BaseModel):
    patient_id: int
    doctor_id: int
    test_name: str
    test_type: str
    result_value: Optional[str] = None
    reference_range: Optional[str] = None
    notes: Optional[str] = None


class LabResultUpdate(BaseModel):
    test_name: Optional[str] = None
    test_type: Optional[str] = None
    result_value: Optional[str] = None
    reference_range: Optional[str] = None
    status: Optional[LabResultStatus] = None
    notes: Optional[str] = None


class LabResultResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    test_name: str
    test_type: str
    result_value: Optional[str]
    reference_range: Optional[str]
    status: LabResultStatus
    notes: Optional[str]
    file_path: Optional[str]
    file_name: Optional[str]
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True

