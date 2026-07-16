from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from models import Clinic, Doctor, License
from schemas import ClinicCreate, DoctorCreate, DoctorUpdate


def create_clinic(db: Session, clinic_data: ClinicCreate):
    clinic = Clinic(
        clinic_name=clinic_data.clinic_name,
        specialty=clinic_data.specialty
    )

    try:
        db.add(clinic)
        db.commit()
        db.refresh(clinic)
        return clinic
    except Exception:
        db.rollback()
        raise


def get_clinic_by_id(db: Session, clinic_id: int):
    return db.query(Clinic).filter(Clinic.id == clinic_id).first()


def get_clinics(db: Session, page: int = 1, limit: int = 10, search: str = ""):
    query = db.query(Clinic)

    if search:
        query = query.filter(Clinic.clinic_name.like(f"%{search}%"))

    total = query.count()

    clinics = (
        query.offset((page - 1) * limit)
        .limit(limit)
        .all()
    )

    return {
        "total": total,
        "page": page,
        "total_pages": (total + limit - 1) // limit,
        "data": clinics
    }


def create_doctor(db: Session, doctor_data: DoctorCreate):
    clinic = db.query(Clinic).filter(
        Clinic.id == doctor_data.clinic_id
    ).first()

    if not clinic:
        raise HTTPException(status_code=400, detail="Clinic not found")

    doctor = db.query(Doctor).filter(
        Doctor.doctor_code == doctor_data.doctor_code
    ).first()

    if doctor:
        raise HTTPException(status_code=409, detail="Doctor code already exists")

    doctor = Doctor(
        doctor_code=doctor_data.doctor_code,
        salary=doctor_data.salary,
        clinic_id=doctor_data.clinic_id
    )

    try:
        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor
    except IntegrityError:
        db.rollback()
        raise
    except Exception:
        db.rollback()
        raise


def get_doctor_by_id(db: Session, doctor_id: int):
    return db.query(Doctor).filter(
        Doctor.id == doctor_id
    ).first()


def get_doctors_by_clinic(db: Session, clinic_id: int):
    return db.query(Doctor).filter(
        Doctor.clinic_id == clinic_id
    ).all()


def update_doctor(db: Session, doctor_id: int, doctor_update: DoctorUpdate):
    doctor = db.query(Doctor).filter(
        Doctor.id == doctor_id
    ).first()

    if not doctor:
        return None

    data = doctor_update.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(doctor, key, value)

    try:
        db.commit()
        db.refresh(doctor)
        return doctor
    except Exception:
        db.rollback()
        raise


def delete_license(db: Session, license_id: int):
    license = db.query(License).filter(
        License.id == license_id
    ).first()

    if not license:
        return False

    try:
        db.delete(license)
        db.commit()
        return True
    except Exception:
        db.rollback()
        raise