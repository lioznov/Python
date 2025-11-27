from fastapi import FastAPI, Depends, Form, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from . import crud, models, schemas, database, xml_handler
from fastapi import UploadFile, File
from datetime import datetime
from pathlib import Path

app = FastAPI()

# Путь к шаблонам
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

# Startup для init_db (как в лекции FastAPI)
@app.on_event("startup")
def startup_event():
    database.init_db()

# Зависимость для БД
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints Advocates
@app.get("/advocates/", response_model=list[schemas.Advocate])
def read_advocates(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_advocates(db, skip=skip, limit=limit)

@app.post("/advocates/", response_model=schemas.Advocate)
def create_advocate(
    name: str = Form(...),
    license_number: str = Form(...),
    specialization: str = Form(None),
    db: Session = Depends(get_db)
):
    if crud.get_advocate_by_license(db, license_number):
        raise HTTPException(status_code=400, detail="Advocate exists")
    advocate = schemas.AdvocateCreate(name=name, license_number=license_number, specialization=specialization)
    return crud.create_advocate(db, advocate)

# Endpoints Cases
@app.get("/cases/", response_model=list[schemas.Case])
def read_cases(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_cases(db, skip=skip, limit=limit)

@app.post("/cases/", response_model=schemas.Case)
def create_case(
    case_number: str = Form(...),
    title: str = Form(...),
    status: str = Form(...),
    description: str = Form(None),
    date_opened: str = Form(None),
    db: Session = Depends(get_db)
):
    parsed_date = None
    if date_opened:
        try:
            parsed_date = datetime.strptime(date_opened, '%Y-%m-%d').date()
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid date: YYYY-MM-DD")
    if crud.get_case_by_number(db, case_number):
        raise HTTPException(status_code=400, detail="Case exists")
    case = schemas.CaseCreate(case_number=case_number, title=title, status=status, description=description, date_opened=parsed_date)
    return crud.create_case(db, case)

# Endpoints CaseAdvocates
@app.get("/cases/{case_id}/advocates/", response_model=list[schemas.CaseAdvocate])
def read_case_advocates(case_id: int, db: Session = Depends(get_db)):
    links = crud.get_case_advocates(db, case_id)
    if not links:
        raise HTTPException(status_code=404, detail="No advocates")
    return links

@app.post("/case_advocates/", response_model=schemas.CaseAdvocate)
def create_case_advocate(
    case_id: int = Form(...),
    advocate_id: int = Form(...),
    role: str = Form(...),
    db: Session = Depends(get_db)
):
    link = schemas.CaseAdvocateCreate(case_id=case_id, advocate_id=advocate_id, role=role)
    return crud.create_case_advocate(db, link)

# HTML форма (как в лекции Jinja)
@app.get("/", response_class=HTMLResponse)
async def get_form(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

# XML endpoints
@app.get("/export_advocates_xml/")
def export_advocates_xml(db: Session = Depends(get_db)):
    xml_str = xml_handler.export_advocates_to_xml(db)
    return HTMLResponse(content=xml_str, media_type="application/xml")

@app.post("/import_advocates_xml/")
async def import_advocates_xml(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()
    xml_handler.import_advocates_from_xml(db, content.decode("utf-8"))
    return {"message": "Imported successfully"}