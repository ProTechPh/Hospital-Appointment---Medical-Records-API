from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class RecordType(str, enum.Enum):
    DIAGNOSIS = "diagnosis"
    TREATMENT = "treatment"
    SURGERY = "surgery"
    LAB_RESULT = "lab_result"
    IMAGING = "imaging"
    OTHER = "other"


class MedicalRecord(Base):
    __tablename__ = "medical_records"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    record_type = Column(SQLEnum(RecordType), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text)
    file_path = Column(String)
    file_name = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    patient = relationship("Patient", back_populates="medical_records")
    doctor = relationship("Doctor", back_populates="medical_records")

