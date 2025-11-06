from datetime import datetime, time, timedelta
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from app.models.appointment import Appointment, AppointmentStatus
from app.models.doctor import Doctor
from fastapi import HTTPException


async def check_doctor_availability(
    db: AsyncSession,
    doctor_id: int,
    appointment_date: datetime,
    exclude_appointment_id: Optional[int] = None
) -> bool:
    doctor_result = await db.execute(select(Doctor).where(Doctor.id == doctor_id))
    doctor = doctor_result.scalar_one_or_none()
    
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    
    if doctor.working_hours_start and doctor.working_hours_end:
        appointment_time = appointment_date.time()
        if appointment_time < doctor.working_hours_start or appointment_time > doctor.working_hours_end:
            return False
    
    query = select(Appointment).where(
        and_(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date == appointment_date,
            Appointment.status.in_([AppointmentStatus.SCHEDULED, AppointmentStatus.COMPLETED])
        )
    )
    
    if exclude_appointment_id:
        query = query.where(Appointment.id != exclude_appointment_id)
    
    result = await db.execute(query)
    existing_appointment = result.scalar_one_or_none()
    
    return existing_appointment is None


async def get_doctor_available_slots(
    db: AsyncSession,
    doctor_id: int,
    date: datetime
) -> list[datetime]:
    doctor_result = await db.execute(select(Doctor).where(Doctor.id == doctor_id))
    doctor = doctor_result.scalar_one_or_none()
    
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")
    
    if not doctor.working_hours_start or not doctor.working_hours_end:
        return []
    
    start_time = doctor.working_hours_start
    end_time = doctor.working_hours_end
    
    booked_slots_query = select(Appointment.appointment_date).where(
        and_(
            Appointment.doctor_id == doctor_id,
            Appointment.appointment_date >= date.replace(hour=0, minute=0, second=0),
            Appointment.appointment_date < date.replace(hour=23, minute=59, second=59),
            Appointment.status.in_([AppointmentStatus.SCHEDULED, AppointmentStatus.COMPLETED])
        )
    )
    
    booked_result = await db.execute(booked_slots_query)
    booked_slots = {slot.time() for slot in booked_result.scalars().all()}
    
    available_slots = []
    current_time = datetime.combine(date.date(), start_time)
    end_datetime = datetime.combine(date.date(), end_time)
    
    while current_time < end_datetime:
        if current_time.time() not in booked_slots:
            available_slots.append(current_time)
        current_time = current_time + timedelta(minutes=30)
    
    return available_slots

