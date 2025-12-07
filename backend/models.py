# backend/models.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

# ============================================================================
# REQUEST/RESPONSE MODELS
# ============================================================================


class StudentCreate(BaseModel):
    """Student registration request"""

    name: str
    age: int


class StudentResponse(BaseModel):
    """Student profile response"""

    id: int
    name: str
    age: int
    level: str
    created_at: datetime

    class Config:
        from_attributes = True


class AnswerSubmit(BaseModel):
    """Submit an answer"""

    question_index: int
    user_answer: str


class AnswerEvaluation(BaseModel):
    """Evaluated answer response"""

    is_correct: bool
    status: str  # correct, partial, incorrect
    score: float  # 0-100
    explanation: str
    hints: Optional[List[str]] = []


class SessionSummary(BaseModel):
    """End-of-session summary"""

    topic: str
    total_score: float
    grade: str
    stars: str
    correct_count: int
    partial_count: int
    incorrect_count: int
    recommendation: str


class StudentSessionResponse(BaseModel):
    """Student session data for teacher dashboard"""

    id: int
    student_name: str
    topic: str
    score: float
    grade: str
    completed_at: datetime
    correct_count: int
    partial_count: int
    incorrect_count: int

    class Config:
        from_attributes = True


class TeacherDashboardData(BaseModel):
    """Aggregated data for teacher dashboard"""

    total_sessions: int
    unique_students: int
    average_score: float
    sessions: List[StudentSessionResponse]
