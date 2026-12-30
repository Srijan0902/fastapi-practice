from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from sqlalchemy.orm import Session
from database import SessionLocal, Student

router = APIRouter(prefix="/students", tags=["Students"])

class StudentCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str = Field(min_length=2, max_length=50)

class StudentUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
    name: str | None = Field(default=None, min_length=2, max_length=50)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def find_student(student_id: int, db: Session):
    student = db.get(Student, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.post("", status_code=201)
def add_student(data: StudentCreate, db: Session = Depends(get_db)):
    s = Student(name=data.name)
    db.add(s)
    db.commit()
    db.refresh(s)
    return {"id": s.id, "name": s.name}

@router.get("")
def get_students(db: Session = Depends(get_db)):
    return [{"id": s.id, "name": s.name} for s in db.scalars(select(Student)).all()]

@router.get("/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    s = find_student(student_id, db)
    return {"id": s.id, "name": s.name}

@router.patch("/{student_id}")
def update_student(student_id: int, data: StudentUpdate, db: Session = Depends(get_db)):
    s = find_student(student_id, db)
    if data.name is not None:
        s.name = data.name
    db.commit()
    return {"id": s.id, "name": s.name}

@router.delete("/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db.delete(find_student(student_id, db))
    db.commit()