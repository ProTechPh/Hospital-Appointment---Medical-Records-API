# Hospital Appointment & Medical Records API

A comprehensive FastAPI-based hospital management system with PostgreSQL database, JWT authentication, appointment scheduling, and medical records management.

## Features

- **User Management**: Role-based access control (Patient, Doctor, Admin)
- **Appointment Scheduling**: Full appointment management with availability checking
- **Medical Records**: Complete medical records management with file attachments
- **Prescriptions**: Prescription management linked to appointments
- **Lab Results**: Laboratory test results tracking with file support
- **Department & Staff Management**: Hospital departments and staff management
- **JWT Authentication**: Secure token-based authentication
- **File Upload/Download**: Support for medical records and lab result files

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **PostgreSQL**: Relational database
- **SQLAlchemy 2.0**: Async ORM
- **Pydantic v2**: Data validation
- **Alembic**: Database migrations
- **JWT**: Authentication tokens
- **Bcrypt**: Password hashing

## Project Structure

```
hospital_api/
├── app/
│   ├── main.py                 # FastAPI app initialization
│   ├── config.py               # Configuration
│   ├── database.py             # Database connection
│   ├── dependencies.py         # FastAPI dependencies
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas
│   ├── routers/                # API routes
│   ├── utils/                  # Utility functions
│   └── static/                 # Static files
├── alembic/                    # Database migrations
├── requirements.txt            # Python dependencies
└── .env                        # Environment variables
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Update the `.env` file with your database connection string:

```env
DATABASE_URL=postgresql://user:password@host:port/database
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
UPLOAD_DIR=app/static/medical_records
MAX_UPLOAD_SIZE=10485760
```

### 3. Run Database Migrations

```bash
# Create initial migration (if not already created)
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 4. Start the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## Docker Deployment

### Pull from Docker Hub

```bash
docker pull jericko134/hospital-management-api
```

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get access token
- `GET /api/auth/me` - Get current user info

### Patients
- `GET /api/patients` - List patients
- `GET /api/patients/{id}` - Get patient details
- `POST /api/patients` - Create patient (Admin only)
- `PUT /api/patients/{id}` - Update patient
- `DELETE /api/patients/{id}` - Delete patient (Admin only)

### Doctors
- `GET /api/doctors` - List doctors
- `GET /api/doctors/{id}` - Get doctor details
- `POST /api/doctors` - Create doctor (Admin only)
- `PUT /api/doctors/{id}` - Update doctor
- `DELETE /api/doctors/{id}` - Delete doctor (Admin only)

### Appointments
- `GET /api/appointments` - List appointments
- `GET /api/appointments/{id}` - Get appointment details
- `POST /api/appointments` - Create appointment
- `PUT /api/appointments/{id}` - Update appointment
- `DELETE /api/appointments/{id}` - Delete appointment
- `GET /api/appointments/doctor/{doctor_id}/available-slots` - Get available time slots

### Medical Records
- `GET /api/medical-records` - List medical records
- `GET /api/medical-records/{id}` - Get medical record details
- `POST /api/medical-records` - Create medical record (with file upload)
- `PUT /api/medical-records/{id}` - Update medical record
- `DELETE /api/medical-records/{id}` - Delete medical record
- `GET /api/medical-records/{id}/download` - Download medical record file

### Prescriptions
- `GET /api/prescriptions` - List prescriptions
- `GET /api/prescriptions/{id}` - Get prescription details
- `POST /api/prescriptions` - Create prescription
- `PUT /api/prescriptions/{id}` - Update prescription
- `DELETE /api/prescriptions/{id}` - Delete prescription

### Lab Results
- `GET /api/lab-results` - List lab results
- `GET /api/lab-results/{id}` - Get lab result details
- `POST /api/lab-results` - Create lab result (with file upload)
- `PUT /api/lab-results/{id}` - Update lab result
- `DELETE /api/lab-results/{id}` - Delete lab result
- `GET /api/lab-results/{id}/download` - Download lab result file

### Departments
- `GET /api/departments` - List departments
- `GET /api/departments/{id}` - Get department details
- `POST /api/departments` - Create department (Admin only)
- `PUT /api/departments/{id}` - Update department (Admin only)
- `DELETE /api/departments/{id}` - Delete department (Admin only)

### Staff
- `GET /api/staff` - List staff
- `GET /api/staff/{id}` - Get staff details
- `POST /api/staff` - Create staff (Admin only)
- `PUT /api/staff/{id}` - Update staff (Admin only)
- `DELETE /api/staff/{id}` - Delete staff (Admin only)

## Authentication

Most endpoints require authentication. Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-access-token>
```

## Role-Based Access Control

- **Patient**: Can view and manage their own data
- **Doctor**: Can view and manage their assigned patients' data
- **Admin**: Full access to all resources

## File Upload

Medical records and lab results support file uploads. Allowed file types:
- PDF (`.pdf`)
- Images (`.jpg`, `.jpeg`, `.png`)
- Documents (`.doc`, `.docx`, `.txt`)

Maximum file size: 10MB (configurable in `.env`)

## Development

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black .
isort .
```

## License

This project is licensed under the MIT License.

