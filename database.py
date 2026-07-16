from sqlalchemy.orm import Session,sessionmaker 
from sqlalchemy import create_engine 
from sqlalchemy.ext.declarative import declarative_base

DATABASE_URL = "mysql+pymysql:root:123456@localhost:3306/hospital_db"
engine= create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base

# Vòng đời phiên làm việc

def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()
        
