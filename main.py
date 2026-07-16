from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi.responses import JSONResponse

from database import Base, engine, get_db
from schemas import *
from services import *

app = FastAPI(title="Clinic Management API")

Base.metadata.create_all(bind=engine)

@app.exception_handler(IntegrityError)
async def integrity_exception_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={
            "detail": str(exc.orig)
        }
    )


@app.post("/clinics", response_model=ClinicResponse, status_code=201)
def create_new_clinic(
    clinic: ClinicCreate,
    db: Session = Depends(get_db)
):
    return create_clinic(db, clinic)


@app.get("/clinics")
def get_all_clinics(
    page: int = Query(1),
    limit: int = Query(10),
    search: str = Query(""),
    db: Session = Depends(get_db)
):
    return get_clinics(db, page, limit, search)


@app.get("/clinics/{clinic_id}", response_model=ClinicDetailResponse)
def get_clinic(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    clinic = get_clinic_by_id(db, clinic_id)

    if not clinic:
        raise HTTPException(status_code=404, detail="Clinic not found")

    return clinic


@app.post("/doctors", response_model=DoctorResponse, status_code=201)
def create_new_doctor(
    doctor: DoctorCreate,
    db: Session = Depends(get_db)
):
    return create_doctor(db, doctor)


@app.get("/doctors/{doctor_id}", response_model=DoctorResponse)
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db)
):
    doctor = get_doctor_by_id(db, doctor_id)

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return doctor


@app.get("/doctors")
def get_doctors(
    clinic_id: int,
    db: Session = Depends(get_db)
):
    return get_doctors_by_clinic(db, clinic_id)


@app.patch("/doctors/{doctor_id}", response_model=DoctorResponse)
def update_one_doctor(
    doctor_id: int,
    doctor: DoctorUpdate,
    db: Session = Depends(get_db)
):
    result = update_doctor(db, doctor_id, doctor)

    if not result:
        raise HTTPException(status_code=404, detail="Doctor not found")

    return result


@app.delete("/licenses/{license_id}")
def delete_one_license(
    license_id: int,
    db: Session = Depends(get_db)
):
    result = delete_license(db, license_id)

    if not result:
        raise HTTPException(status_code=404, detail="License not found")

    return {
        "message": "Deleted"
    }