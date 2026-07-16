from sqlalchemy.orm import Column,String,Float,Integer ,FOREIGNKEY
from database import Base 

class Clinic(Base):
    __tablename__ ="Clinic"
    id = Column(Integer,primary_key=True,unique=True,autoincrement=True)
    clinic_name = Column(String(100),nullable=False)
    specialty = Column(String(100),nullable=False)

class Doctor(Base):
    __tablename__ ="doctor"
    id = Column(Integer,primary_key=True,unique=True,autoincrement=True)
    doctor_code = Column(String(20),nullable=False,unique=True)
    salary = Column(Float,nullable=False)
    clinic_id = Column(Integer,FOREIGNKEY("clinics.id"))

class License(Base):
    __tablename__ ="Base"
    id = Column(Integer,primary_key=True,unique=True,autoincrement=True)
    license_number = Column(String(30),nullable=False,unique=True)
    issue_by = Column(String(100),nullable=False)
    doctor_id = Column(Integer,FOREIGNKEY("clinics.id"))

