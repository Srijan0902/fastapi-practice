from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# Temporary in-memory database
students = [
    {"id": 1, "name": "Rahul"},
    {"id": 2, "name": "Aman"},
    {"id": 3, "name": "Srijan"}
]


# Request model (client bhejta hai)
class StudentCreate(BaseModel):
    name: str


# Response model (server return karta hai)
class StudentResponse(BaseModel):
    id: int
    name: str


# Helper: student dhundo, na mile to 404
def find_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found"
    )


@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/students", response_model=list[StudentResponse])
def get_students():
    return students


@app.get("/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int):
    return find_student(student_id)


@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_student(student: StudentCreate):
    new_id = max((s["id"] for s in students), default=0) + 1
    new_student = {"id": new_id, "name": student.name}
    students.append(new_student)
    return new_student


@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, updated_student: StudentCreate):
    student = find_student(student_id)
    student["name"] = updated_student.name
    return student


@app.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    students.remove(find_student(student_id))