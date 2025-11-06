from app.schemas.user import UserCreate, UserResponse, UserLogin, Token
from app.schemas.patient import PatientCreate, PatientUpdate, PatientResponse
from app.schemas.doctor import DoctorCreate, DoctorUpdate, DoctorResponse
from app.schemas.department import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from app.schemas.staff import StaffCreate, StaffUpdate, StaffResponse
from app.schemas.appointment import AppointmentCreate, AppointmentUpdate, AppointmentResponse
from app.schemas.medical_record import MedicalRecordCreate, MedicalRecordUpdate, MedicalRecordResponse
from app.schemas.prescription import PrescriptionCreate, PrescriptionUpdate, PrescriptionResponse
from app.schemas.lab_result import LabResultCreate, LabResultUpdate, LabResultResponse

__all__ = [
    "UserCreate",
    "UserResponse",
    "UserLogin",
    "Token",
    "PatientCreate",
    "PatientUpdate",
    "PatientResponse",
    "DoctorCreate",
    "DoctorUpdate",
    "DoctorResponse",
    "DepartmentCreate",
    "DepartmentUpdate",
    "DepartmentResponse",
    "StaffCreate",
    "StaffUpdate",
    "StaffResponse",
    "AppointmentCreate",
    "AppointmentUpdate",
    "AppointmentResponse",
    "MedicalRecordCreate",
    "MedicalRecordUpdate",
    "MedicalRecordResponse",
    "PrescriptionCreate",
    "PrescriptionUpdate",
    "PrescriptionResponse",
    "LabResultCreate",
    "LabResultUpdate",
    "LabResultResponse",
]

