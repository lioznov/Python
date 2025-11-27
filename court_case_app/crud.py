from sqlalchemy.orm import Session
from . import models, schemas

def get_advocates(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Advocate).offset(skip).limit(limit).all()

def get_advocate_by_license(db: Session, license_number: str):
    return db.query(models.Advocate).filter(models.Advocate.license_number == license_number).first()

def create_advocate(db: Session, advocate: schemas.AdvocateCreate):
    db_advocate = models.Advocate(**advocate.dict())
    db.add(db_advocate)
    db.commit()
    db.refresh(db_advocate)
    return db_advocate

def get_cases(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Case).offset(skip).limit(limit).all()

def get_case_by_number(db: Session, case_number: str):
    return db.query(models.Case).filter(models.Case.case_number == case_number).first()

def create_case(db: Session, case: schemas.CaseCreate):
    db_case = models.Case(**case.dict())
    db.add(db_case)
    db.commit()
    db.refresh(db_case)
    return db_case

def get_case_advocates(db: Session, case_id: int):
    return db.query(models.CaseAdvocate).filter(models.CaseAdvocate.case_id == case_id).all()

def create_case_advocate(db: Session, link: schemas.CaseAdvocateCreate):
    db_link = models.CaseAdvocate(**link.dict())
    db.add(db_link)
    db.commit()
    db.refresh(db_link)
    return db_link