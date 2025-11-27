from pydantic import BaseModel
from typing import Optional
from datetime import date

class AdvocateBase(BaseModel):
    name: str
    license_number: str
    specialization: Optional[str] = None

class AdvocateCreate(AdvocateBase):
    pass

class Advocate(AdvocateBase):
    id: int

    class Config:
        from_attributes = True  # Для SQLAlchemy 2.0+

class CaseBase(BaseModel):
    case_number: str
    title: str
    status: str
    description: Optional[str] = None
    date_opened: Optional[date] = None

class CaseCreate(CaseBase):
    pass

class Case(CaseBase):
    id: int

    class Config:
        from_attributes = True

class CaseAdvocateBase(BaseModel):
    case_id: int
    advocate_id: int
    role: str

class CaseAdvocateCreate(CaseAdvocateBase):
    pass

class CaseAdvocate(CaseAdvocateBase):
    id: int

    class Config:
        from_attributes = True