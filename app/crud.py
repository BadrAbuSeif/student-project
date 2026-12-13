
from sqlalchemy.orm import Session

from app import models, schemas


# 1. Show all students
def get_all_students(db: Session):
    return db.query(models.Student).all()


# 2. Get student by ID
def get_student(db: Session, student_id: int):
    return db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()


# Get student by email
def get_student_by_email(db: Session, email: str):
    return db.query(models.Student).filter(
        models.Student.email == email
    ).first()


# 3. Add new student
def create_student(db: Session, student: schemas.StudentCreate):
    new_student = models.Student(**student.model_dump())

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# 4. Update student
def update_student(
    db: Session,
    student_id: int,
    student_data: schemas.StudentUpdate
):
    student = get_student(db, student_id)

    if student is None:
        return None

    update_data = student_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student


# 5. Delete student
def delete_student(db: Session, student_id: int):
    student = get_student(db, student_id)

    if student is None:
        return None

    db.delete(student)
    db.commit()

    return student
