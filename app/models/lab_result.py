from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.database import Base


class LabResultStatus(str, enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    ABNORMAL = "abnormal"
    NORMAL = "normal"


class LabResult(Base):
    __tablename__ = "lab_results"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable=False)
    test_name = Column(String, nullable=False)
    test_type = Column(String, nullable=False)
    result_value = Column(String)
    reference_range = Column(String)
    status = Column(SQLEnum(LabResultStatus), default=LabResultStatus.PENDING)
    notes = Column(Text)
    file_path = Column(String)
    file_name = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    patient = relationship("Patient", back_populates="lab_results")
    doctor = relationship("Doctor", back_populates="lab_results")

