from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query, UploadFile, File, Form
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.database import get_db
from app.models.lab_result import LabResult, LabResultStatus
from app.models.patient import Patient
from app.models.doctor import Doctor
from app.models.user import User, UserRole
from app.schemas.lab_result import LabResultCreate, LabResultUpdate, LabResultResponse
from app.dependencies import get_current_active_user, require_doctor_or_admin
from app.utils.file_upload import save_uploaded_file, delete_file
from pathlib import Path

router = APIRouter()


@router.post("/", response_model=LabResultResponse, status_code=status.HTTP_201_CREATED)
async def create_lab_result(
    patient_id: int = Form(...),
    doctor_id: int = Form(...),
    test_name: str = Form(...),
    test_type: str = Form(...),
    result_value: Optional[str] = Form(None),
    reference_range: Optional[str] = Form(None),
    notes: Optional[str] = Form(None),
    file: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_doctor_or_admin)
):
    if current_user.role == UserRole.DOCTOR:
        doctor_result = await db.execute(
            select(Doctor).where(Doctor.user_id == current_user.id)
        )
        doctor = doctor_result.scalar_one_or_none()
        if not doctor or doctor.id != doctor_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Doctors can only create lab results for themselves"
            )
    
    patient_result = await db.execute(
        select(Patient).where(Patient.id == patient_id)
    )
    patient = patient_result.scalar_one_or_none()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    doctor_result = await db.execute(
        select(Doctor).where(Doctor.id == doctor_id)
    )
    doctor = doctor_result.scalar_one_or_none()
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    
    file_path = None
    file_name = None
    
    if file:
        file_path, file_name = await save_uploaded_file(file)
    
    result_data = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "test_name": test_name,
        "test_type": test_type,
        "result_value": result_value,
        "reference_range": reference_range,
        "notes": notes,
        "file_path": file_path,
        "file_name": file_name,
        "status": LabResultStatus.PENDING
    }
    
    new_result = LabResult(**result_data)
    db.add(new_result)
    await db.commit()
    await db.refresh(new_result)
    
    return new_result


@router.get("/", response_model=List[LabResultResponse])
async def get_lab_results(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    patient_id: Optional[int] = None,
    doctor_id: Optional[int] = None,
    status: Optional[LabResultStatus] = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    query = select(LabResult)
    
    if current_user.role == UserRole.PATIENT:
        patient_result = await db.execute(
            select(Patient).where(Patient.user_id == current_user.id)
        )
        patient = patient_result.scalar_one_or_none()
        if patient:
            query = query.where(LabResult.patient_id == patient.id)
        else:
            return []
    elif current_user.role == UserRole.DOCTOR:
        doctor_result = await db.execute(
            select(Doctor).where(Doctor.user_id == current_user.id)
        )
        doctor = doctor_result.scalar_one_or_none()
        if doctor:
            query = query.where(LabResult.doctor_id == doctor.id)
        else:
            return []
    
    if patient_id and current_user.role == UserRole.ADMIN:
        query = query.where(LabResult.patient_id == patient_id)
    
    if doctor_id and current_user.role in [UserRole.ADMIN, UserRole.DOCTOR]:
        query = query.where(LabResult.doctor_id == doctor_id)
    
    if status:
        query = query.where(LabResult.status == status)
    
    query = query.offset(skip).limit(limit).order_by(LabResult.created_at.desc())
    result = await db.execute(query)
    lab_results = result.scalars().all()
    
    return lab_results


@router.get("/{lab_result_id}", response_model=LabResultResponse)
async def get_lab_result(
    lab_result_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    result = await db.execute(
        select(LabResult).where(LabResult.id == lab_result_id)
    )
    lab_result = result.scalar_one_or_none()
    
    if not lab_result:
        raise HTTPException(status_code=404, detail="Lab result not found")
    
    if current_user.role == UserRole.PATIENT:
        patient_result = await db.execute(
            select(Patient).where(Patient.user_id == current_user.id)
        )
        patient = patient_result.scalar_one_or_none()
        if not patient or lab_result.patient_id != patient.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this lab result"
            )
    elif current_user.role == UserRole.DOCTOR:
        doctor_result = await db.execute(
            select(Doctor).where(Doctor.user_id == current_user.id)
        )
        doctor = doctor_result.scalar_one_or_none()
        if not doctor or lab_result.doctor_id != doctor.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this lab result"
            )
    
    return lab_result


@router.put("/{lab_result_id}", response_model=LabResultResponse)
async def update_lab_result(
    lab_result_id: int,
    lab_result_data: LabResultUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_doctor_or_admin)
):
    result = await db.execute(
        select(LabResult).where(LabResult.id == lab_result_id)
    )
    lab_result = result.scalar_one_or_none()
    
    if not lab_result:
        raise HTTPException(status_code=404, detail="Lab result not found")
    
    if current_user.role == UserRole.DOCTOR:
        doctor_result = await db.execute(
            select(Doctor).where(Doctor.user_id == current_user.id)
        )
        doctor = doctor_result.scalar_one_or_none()
        if not doctor or lab_result.doctor_id != doctor.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this lab result"
            )
    
    update_data = lab_result_data.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(lab_result, field, value)
    
    await db.commit()
    await db.refresh(lab_result)
    
    return lab_result


@router.delete("/{lab_result_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_lab_result(
    lab_result_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(require_doctor_or_admin)
):
    result = await db.execute(
        select(LabResult).where(LabResult.id == lab_result_id)
    )
    lab_result = result.scalar_one_or_none()
    
    if not lab_result:
        raise HTTPException(status_code=404, detail="Lab result not found")
    
    if current_user.role == UserRole.DOCTOR:
        doctor_result = await db.execute(
            select(Doctor).where(Doctor.user_id == current_user.id)
        )
        doctor = doctor_result.scalar_one_or_none()
        if not doctor or lab_result.doctor_id != doctor.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this lab result"
            )
    
    if lab_result.file_path:
        delete_file(lab_result.file_path)
    
    db.delete(lab_result)
    await db.commit()
    
    return None


@router.get("/{lab_result_id}/download")
async def download_lab_result_file(
    lab_result_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    result = await db.execute(
        select(LabResult).where(LabResult.id == lab_result_id)
    )
    lab_result = result.scalar_one_or_none()
    
    if not lab_result:
        raise HTTPException(status_code=404, detail="Lab result not found")
    
    if not lab_result.file_path or not Path(lab_result.file_path).exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    if current_user.role == UserRole.PATIENT:
        patient_result = await db.execute(
            select(Patient).where(Patient.user_id == current_user.id)
        )
        patient = patient_result.scalar_one_or_none()
        if not patient or lab_result.patient_id != patient.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to download this file"
            )
    elif current_user.role == UserRole.DOCTOR:
        doctor_result = await db.execute(
            select(Doctor).where(Doctor.user_id == current_user.id)
        )
        doctor = doctor_result.scalar_one_or_none()
        if not doctor or lab_result.doctor_id != doctor.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to download this file"
            )
    
    return FileResponse(
        lab_result.file_path,
        filename=lab_result.file_name or "lab_result",
        media_type="application/octet-stream"
    )

