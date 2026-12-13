
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.database import engine, get_db, Base

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="Student Management API",
    description="Student CRUD Operations",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# Show all students
@app.get("/students", response_model=list[schemas.StudentResponse])
def show_students(db: Session = Depends(get_db)):
    return crud.get_all_students(db)


# Get student by ID
@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student(db, student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# Add new student
@app.post(
    "/students",
    response_model=schemas.StudentResponse,
    status_code=201
)
def add_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    if crud.get_student_by_email(db, student.email):
        raise HTTPException(status_code=400, detail="Email already exists")

    return crud.create_student(db, student)


# Update student
@app.patch("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(
    student_id: int,
    student_data: schemas.StudentUpdate,
    db: Session = Depends(get_db)
):
    if crud.get_student(db, student_id) is None:
        raise HTTPException(status_code=404, detail="Student not found")

    if student_data.email is not None:
        existing = crud.get_student_by_email(db, student_data.email)

        # The student may keep their own email
        if existing and existing.id != student_id:
            raise HTTPException(status_code=400, detail="Email already exists")

    return crud.update_student(db, student_id, student_data)


# Delete student
@app.delete("/students/{student_id}")
def remove_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.delete_student(db, student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
