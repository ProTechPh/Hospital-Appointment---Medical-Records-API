from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import (
    auth,
    patients,
    doctors,
    departments,
    staff,
    appointments,
    medical_records,
    prescriptions,
    lab_results,
)
import subprocess
import sys


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        result = subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            capture_output=True,
            text=True,
            check=True
        )
        print("Migrations applied successfully")
    except subprocess.CalledProcessError as e:
        print(f"Migration error: {e.stderr}")
        print("Attempting fallback: creating tables directly...")
        try:
            async with engine.begin() as conn:
                await conn.run_sync(Base.metadata.create_all)
            print("Tables created successfully")
        except Exception as db_error:
            print(f"Database connection error: {db_error}")
            print("Please check your DATABASE_URL in .env file")
            print("Expected format: postgresql://user:password@host:port/database")
            raise
    yield
    await engine.dispose()


app = FastAPI(
    title="Hospital Appointment & Medical Records API",
    description="Comprehensive hospital management system API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(patients.router, prefix="/api/patients", tags=["Patients"])
app.include_router(doctors.router, prefix="/api/doctors", tags=["Doctors"])
app.include_router(departments.router, prefix="/api/departments", tags=["Departments"])
app.include_router(staff.router, prefix="/api/staff", tags=["Staff"])
app.include_router(appointments.router, prefix="/api/appointments", tags=["Appointments"])
app.include_router(medical_records.router, prefix="/api/medical-records", tags=["Medical Records"])
app.include_router(prescriptions.router, prefix="/api/prescriptions", tags=["Prescriptions"])
app.include_router(lab_results.router, prefix="/api/lab-results", tags=["Lab Results"])


@app.get("/")
async def root():
    return {"message": "Hospital Appointment & Medical Records API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

