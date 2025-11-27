from sqlalchemy import Column, Integer, String, ForeignKey, Date
from .database import Base

class Advocate(Base):
    __tablename__ = "advocates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    license_number = Column(String, unique=True, nullable=False)
    specialization = Column(String)

class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    case_number = Column(String, unique=True, nullable=False)
    title = Column(String, nullable=False)
    status = Column(String, nullable=False)
    description = Column(String)
    date_opened = Column(Date)

class CaseAdvocate(Base):
    __tablename__ = "case_advocates"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    advocate_id = Column(Integer, ForeignKey("advocates.id"), nullable=False)
    role = Column(String, nullable=False)