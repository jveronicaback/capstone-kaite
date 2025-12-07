# backend/routes/students.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db, Student
from models import StudentCreate, StudentResponse

router = APIRouter(
    prefix="/students",
    tags=["students"],
)


@router.post("/register", response_model=StudentResponse)
def register_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
):
    """Register a new student."""

    # Check if student already exists
    existing = db.query(Student).filter(Student.name == student.name).first()
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Student already registered",
        )

    # Create new student
    new_student = Student(
        name=student.name,
        age=student.age,
        level="Beginner",  # default level on registration
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


@router.get("/profile/{student_name}", response_model=StudentResponse)
def get_student_profile(
    student_name: str,
    db: Session = Depends(get_db),
):
    """Get student profile by name."""

    student = db.query(Student).filter(Student.name == student_name).first()
    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found",
        )

    return student
