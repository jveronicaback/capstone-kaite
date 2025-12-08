# backend/routes/answers.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db, Student, StudentSession, StudentAnswer
from models import AnswerSubmit, SessionSummary
from utils import (
    evaluate_answer_with_grace,
    evaluate_multiple_choice,
    get_performance_grade,
    get_adaptive_recommendation,
    calculate_session_stats,
)
from datetime import datetime
from typing import Dict, Any

router = APIRouter(prefix="/answers", tags=["answers"])

# Store active session data (in production, prefer database)
ACTIVE_SESSIONS: Dict[str, Dict[str, Any]] = {}

# Import lesson data
from routes.lessons import LESSONS


# ============================================================================
# EVALUATE SINGLE ANSWER
# ============================================================================


@router.post("/{student_name}/{topic}/submit-answer")
def submit_answer(
    student_name: str,
    topic: str,
    answer_data: AnswerSubmit,
    db: Session = Depends(get_db),
) -> Dict[str, Any]:
    """
    Submit an answer and get immediate feedback with grading.
    """

    # Validate topic exists
    if topic not in LESSONS:
        raise HTTPException(status_code=404, detail=f"Topic '{topic}' not found")

    lesson = LESSONS[topic]
    question_index = answer_data.question_index

    # Validate question index
    if question_index < 0 or question_index >= len(lesson["questions"]):
        raise HTTPException(status_code=400, detail="Question index out of range")

    question = lesson["questions"][question_index]
    user_answer = (answer_data.user_answer or "").strip()

    # Validate answer is not empty
    if not user_answer:
        raise HTTPException(status_code=400, detail="Answer cannot be empty")

    # Evaluate based on question type
    if question["type"] == "multiple_choice":
        # user_answer is the selected option index as string
        try:
            selected_option = int(user_answer)
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid option selection")

        correct_index = question.get("correctIndex")
        if correct_index is None:
            raise HTTPException(
                status_code=500,
                detail="Question is missing 'correctIndex' field on backend",
            )

        result = evaluate_multiple_choice(selected_option, correct_index)
    else:
        # Short text / reasoning questions
        keywords = question.get("keywords", [])
        result = evaluate_answer_with_grace(question["type"], keywords, user_answer)

    # Track session in memory
    session_key = f"{student_name}_{topic}"
    if session_key not in ACTIVE_SESSIONS:
        ACTIVE_SESSIONS[session_key] = {
            "student_name": student_name,
            "topic": topic,
            "scores": [],
            "statuses": [],
            "answers": [],
        }

    ACTIVE_SESSIONS[session_key]["scores"].append(result["score"])
    ACTIVE_SESSIONS[session_key]["statuses"].append(result["status"])
    ACTIVE_SESSIONS[session_key]["answers"].append(
        {
            "question_index": question_index,
            "user_answer": user_answer,
            "score": result["score"],
            "status": result["status"],
        }
    )

    # Return evaluation with explanation
    return {
        "question_index": question_index,
        "question": question["question"],
        "is_correct": result["is_correct"],
        "status": result["status"],
        "score": result["score"],
        "explanation": question.get("explanation", ""),
        "hints": question.get("hints", []),
        "feedback": result.get("message", ""),
        "matched_keywords": result.get("matched_keywords", []),
        "match_percentage": result.get("match_percentage", 0),
    }


# ============================================================================
# COMPLETE SESSION
# ============================================================================


@router.post("/{student_name}/{topic}/complete-session")
def complete_session(
    student_name: str, topic: str, db: Session = Depends(get_db)
) -> SessionSummary:
    """
    Complete a learning session and store results in database.
    """

    session_key = f"{student_name}_{topic}"

    # Get session data
    if session_key not in ACTIVE_SESSIONS:
        raise HTTPException(status_code=400, detail="No active session found")

    session_data = ACTIVE_SESSIONS[session_key]

    # Calculate scores
    from utils import calculate_session_score

    stats = calculate_session_stats(session_data["scores"], session_data["statuses"])
    total_score = calculate_session_score(session_data["scores"])

    # Get performance grade
    grade_info = get_performance_grade(total_score)

    # Get student from database
    student = db.query(Student).filter(Student.name == student_name).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Create session record in database
    new_session = StudentSession(
        student_id=student.id,
        topic=topic,
        score=total_score,
        grade=grade_info["grade"],
        total_questions=stats["total_questions"],
        correct_count=stats["correct_count"],
        partial_count=stats["partial_count"],
        incorrect_count=stats["incorrect_count"],
    )
    db.add(new_session)
    db.flush()  # Get the session ID

    # Store individual answers
    for answer in session_data["answers"]:
        new_answer = StudentAnswer(
            student_id=student.id,
            session_id=new_session.id,
            topic=topic,
            question_index=answer["question_index"],
            user_answer=answer["user_answer"],
            score=answer["score"],
            status=answer["status"],
        )
        db.add(new_answer)

    db.commit()

    # Get recommendation
    recommendation_data = get_adaptive_recommendation(
        topic, grade_info["level"], total_score
    )

    # Clean up active session
    del ACTIVE_SESSIONS[session_key]

    return SessionSummary(
        topic=topic,
        total_score=total_score,
        grade=grade_info["grade"],
        stars=grade_info["stars"],
        correct_count=stats["correct_count"],
        partial_count=stats["partial_count"],
        incorrect_count=stats["incorrect_count"],
        recommendation=recommendation_data["recommendation"],
    )


# ============================================================================
# GET SESSION ANSWER HISTORY
# ============================================================================


@router.get("/{student_name}/{topic}/history")
def get_session_history(
    student_name: str, topic: str, db: Session = Depends(get_db)
) -> Dict[str, Any]:
    """Get all answers from the most recent session on a topic for a student."""

    student = db.query(Student).filter(Student.name == student_name).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Get latest session for this topic
    session = (
        db.query(StudentSession)
        .filter(StudentSession.student_id == student.id, StudentSession.topic == topic)
        .order_by(StudentSession.completed_at.desc())
        .first()
    )

    if not session:
        raise HTTPException(status_code=404, detail="No session found for this topic")

    # Get all answers from this session
    answers = (
        db.query(StudentAnswer).filter(StudentAnswer.session_id == session.id).all()
    )

    return {
        "session_id": session.id,
        "student_name": student_name,
        "topic": topic,
        "completed_at": session.completed_at,
        "score": session.score,
        "grade": session.grade,
        "total_answers": len(answers),
        "answers": [
            {
                "question_index": a.question_index,
                "user_answer": a.user_answer,
                "score": a.score,
                "status": a.status,
                "submitted_at": a.submitted_at,
            }
            for a in answers
        ],
    }
