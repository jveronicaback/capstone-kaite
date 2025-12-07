# backend/database.py
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Boolean,
    ForeignKey,
    Text,
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

# Create SQLite database
DATABASE_URL = "sqlite:///./kaite_db.sqlite"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# ============================================================================
# DATABASE MODELS
# ============================================================================


class Student(Base):
    """Student profile and registration data"""

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, index=True)
    age = Column(Integer)
    level = Column(String(20), default="Beginner")  # Beginner, Intermediate, Advanced
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    sessions = relationship(
        "StudentSession", back_populates="student", cascade="all, delete-orphan"
    )
    answers = relationship(
        "StudentAnswer", back_populates="student", cascade="all, delete-orphan"
    )


class StudentSession(Base):
    """Track each student session (topic, duration, score)"""

    __tablename__ = "student_sessions"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), index=True)
    topic = Column(String(100), index=True)
    score = Column(Float, default=0)
    grade = Column(String(20))  # Excellent, Good, Average, Poor
    total_questions = Column(Integer, default=0)
    correct_count = Column(Integer, default=0)
    partial_count = Column(Integer, default=0)
    incorrect_count = Column(Integer, default=0)
    completed_at = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    student = relationship("Student", back_populates="sessions")
    answers = relationship(
        "StudentAnswer", back_populates="session", cascade="all, delete-orphan"
    )


class StudentAnswer(Base):
    """Store individual answers and their evaluations"""

    __tablename__ = "student_answers"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), index=True)
    session_id = Column(Integer, ForeignKey("student_sessions.id"), index=True)
    topic = Column(String(100))
    question_index = Column(Integer)
    user_answer = Column(Text)
    score = Column(Float)  # 0-100
    status = Column(String(20))  # correct, partial, incorrect
    submitted_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    student = relationship("Student", back_populates="answers")
    session = relationship("StudentSession", back_populates="answers")


# ============================================================================
# DATABASE INITIALIZATION
# ============================================================================


def init_db():
    """Create all tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency for FastAPI to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
