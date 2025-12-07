# backend/routes/teacher.py
"""
Teacher Dashboard Routes
- Student management and progress tracking
- Performance analytics
- Adaptive recommendations
- Data export (CSV, JSON)
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import csv
from io import StringIO

from database import get_db, Student, StudentSession, StudentAnswer
from models import TeacherDashboardData, StudentSessionResponse
from utils import get_adaptive_recommendation, get_performance_grade

router = APIRouter(prefix="/teacher", tags=["teacher"])

TEACHER_PASSWORD = "kaite2025"

# ============================================================================
# AUTHENTICATION
# ============================================================================


@router.post("/login")
def teacher_login(password: str):
    """Simple teacher login with password"""
    if password != TEACHER_PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid password")
    return {
        "message": "Login successful",
        "access": True,
        "timestamp": datetime.utcnow(),
    }


# ============================================================================
# MAIN DASHBOARD
# ============================================================================


@router.get("/dashboard", response_model=TeacherDashboardData)
def get_dashboard(db: Session = Depends(get_db)):
    """Get aggregated dashboard data for all students"""

    sessions = db.query(StudentSession).all()

    if not sessions:
        return TeacherDashboardData(
            total_sessions=0, unique_students=0, average_score=0, sessions=[]
        )

    # Format sessions with student info
    session_responses = [
        StudentSessionResponse(
            id=s.id,
            student_name=s.student.name,
            topic=s.topic,
            score=s.score,
            grade=s.grade,
            completed_at=s.completed_at,
            correct_count=s.correct_count,
            partial_count=s.partial_count,
            incorrect_count=s.incorrect_count,
        )
        for s in sessions
    ]

    # Sort by most recent first
    session_responses.sort(key=lambda x: x.completed_at, reverse=True)

    # Calculate aggregates
    unique_students = len({s.student_id for s in sessions})
    average_score = sum(s.score for s in sessions) / len(sessions)

    return TeacherDashboardData(
        total_sessions=len(sessions),
        unique_students=unique_students,
        average_score=average_score,
        sessions=session_responses,
    )


# ============================================================================
# STUDENT PROGRESS
# ============================================================================


@router.get("/student-progress/{student_name}")
def get_student_progress(student_name: str, db: Session = Depends(get_db)):
    """Get detailed progress for a specific student"""

    student = db.query(Student).filter(Student.name == student_name).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    sessions = (
        db.query(StudentSession)
        .filter(StudentSession.student_id == student.id)
        .order_by(StudentSession.completed_at.desc())
        .all()
    )

    # Session-level details
    session_details = [
        {
            "id": s.id,
            "topic": s.topic,
            "score": s.score,
            "grade": s.grade,
            "correct_count": s.correct_count,
            "partial_count": s.partial_count,
            "incorrect_count": s.incorrect_count,
            "total_questions": s.total_questions,
            "accuracy_rate": (
                (s.correct_count / s.total_questions) * 100
                if s.total_questions > 0
                else 0
            ),
            "completed_at": s.completed_at,
        }
        for s in sessions
    ]

    # Overall metrics
    if sessions:
        average_score = sum(s.score for s in sessions) / len(sessions)
        grade_info = get_performance_grade(average_score)

        # Performance trajectory
        if len(sessions) >= 2:
            recent_avg = sum(s.score for s in sessions[:2]) / 2
            older_avg = (
                sum(s.score for s in sessions[2:]) / len(sessions[2:])
                if len(sessions) > 2
                else recent_avg
            )

            if recent_avg > older_avg + 10:
                trajectory = "📈 Improving"
            elif recent_avg < older_avg - 10:
                trajectory = "📉 Declining"
            else:
                trajectory = "➡️ Stable"
        else:
            trajectory = "🆕 New Student"
    else:
        average_score = 0
        grade_info = get_performance_grade(0)
        trajectory = "🆕 No sessions yet"

    topics_completed = list({s.topic for s in sessions})

    # Recommendation based on latest session
    if sessions:
        latest_session = sessions[0]
        recommendation = get_adaptive_recommendation(
            latest_session.topic,
            grade_info["level"],
            latest_session.score,
            topics_completed,
        )
    else:
        recommendation = {
            "recommendation": "Start with 'What is AI?' to begin your learning journey!",
            "next_topic": "What is AI?",
            "action": "start",
        }

    return {
        "student_id": student.id,
        "student_name": student_name,
        "age": student.age,
        "level": student.level,
        "created_at": student.created_at,
        "total_sessions": len(sessions),
        "average_score": average_score,
        "overall_grade": grade_info["grade"],
        "trajectory": trajectory,
        "topics_completed": topics_completed,
        "next_recommendation": recommendation["next_topic"],
        "recommendation_message": recommendation["recommendation"],
        "sessions": session_details,
    }


# ============================================================================
# ANALYTICS & STATISTICS
# ============================================================================


@router.get("/analytics/by-topic")
def get_analytics_by_topic(db: Session = Depends(get_db)):
    """Get performance analytics grouped by topic"""

    sessions = db.query(StudentSession).all()

    if not sessions:
        return {"topics": [], "total_sessions": 0}

    topics_data: Dict[str, Dict[str, Any]] = {}

    # Aggregate by topic
    for session in sessions:
        topic = session.topic
        if topic not in topics_data:
            topics_data[topic] = {
                "topic": topic,
                "total_sessions": 0,
                "average_score": 0,
                "students": set(),
                "grade_distribution": {
                    "Excellent": 0,
                    "Good": 0,
                    "Average": 0,
                    "Poor": 0,
                },
                "total_correct": 0,
                "total_questions": 0,
            }

        topics_data[topic]["total_sessions"] += 1
        topics_data[topic]["students"].add(session.student_id)
        topics_data[topic]["grade_distribution"][session.grade] += 1
        topics_data[topic]["total_correct"] += session.correct_count
        topics_data[topic]["total_questions"] += session.total_questions

    # Compute metrics per topic
    result_topics = []
    for topic_key, topic_data in topics_data.items():
        topic_sessions = [s for s in sessions if s.topic == topic_key]
        topic_data["average_score"] = (
            sum(s.score for s in topic_sessions) / len(topic_sessions)
            if topic_sessions
            else 0
        )
        topic_data["unique_students"] = len(topic_data["students"])
        topic_data["accuracy_rate"] = (
            (topic_data["total_correct"] / topic_data["total_questions"]) * 100
            if topic_data["total_questions"] > 0
            else 0
        )
        # remove internal set before returning
        del topic_data["students"]
        result_topics.append(topic_data)

    # Sort by average score
    result_topics.sort(key=lambda x: x["average_score"], reverse=True)

    return {
        "topics": result_topics,
        "total_sessions": len(sessions),
        "total_topics": len(result_topics),
    }


@router.get("/analytics/performance-summary")
def get_performance_summary(db: Session = Depends(get_db)):
    """Get overall performance summary"""

    sessions = db.query(StudentSession).all()
    students = db.query(Student).all()

    if not sessions:
        return {
            "total_students": len(students),
            "total_sessions": 0,
            "average_score": 0,
            "median_score": 0,
            "highest_score": 0,
            "lowest_score": 0,
            "grade_distribution": {
                "Excellent": 0,
                "Good": 0,
                "Average": 0,
                "Poor": 0,
            },
            "topics_covered": [],
            "accuracy_metrics": {
                "total_correct": 0,
                "total_partial": 0,
                "total_incorrect": 0,
                "overall_accuracy": 0,
            },
        }

    grade_dist = {"Excellent": 0, "Good": 0, "Average": 0, "Poor": 0}
    scores: List[float] = []

    for session in sessions:
        grade_dist[session.grade] += 1
        scores.append(session.score)

    total_correct = sum(s.correct_count for s in sessions)
    total_partial = sum(s.partial_count for s in sessions)
    total_incorrect = sum(s.incorrect_count for s in sessions)
    total_questions = total_correct + total_partial + total_incorrect

    topics = list({s.topic for s in sessions})
    topic_stats = []
    for topic in topics:
        topic_sessions = [s for s in sessions if s.topic == topic]
        topic_stats.append(
            {
                "topic": topic,
                "avg_score": sum(s.score for s in topic_sessions) / len(topic_sessions),
            }
        )

    topic_stats.sort(key=lambda x: x["avg_score"], reverse=True)

    sorted_scores = sorted(scores)
    median_score = sorted_scores[len(sorted_scores) // 2] if sorted_scores else 0

    return {
        "total_students": len(students),
        "total_sessions": len(sessions),
        "average_score": sum(scores) / len(scores),
        "median_score": median_score,
        "highest_score": max(scores),
        "lowest_score": min(scores),
        "grade_distribution": grade_dist,
        "topics_covered": [t["topic"] for t in topic_stats],
        "accuracy_metrics": {
            "total_correct": total_correct,
            "total_partial": total_partial,
            "total_incorrect": total_incorrect,
            "overall_accuracy": (
                (total_correct / total_questions) * 100 if total_questions > 0 else 0
            ),
        },
        "best_performing_topic": topic_stats[0]["topic"] if topic_stats else None,
        "needs_improvement_topic": topic_stats[-1]["topic"] if topic_stats else None,
    }


@router.get("/analytics/student-comparison")
def get_student_comparison(db: Session = Depends(get_db)):
    """Compare all students side by side"""

    students = db.query(Student).all()

    student_data = []
    for student in students:
        sessions = (
            db.query(StudentSession)
            .filter(StudentSession.student_id == student.id)
            .all()
        )

        if sessions:
            avg_score = sum(s.score for s in sessions) / len(sessions)
            grade_info = get_performance_grade(avg_score)
            best_topic = max(sessions, key=lambda s: s.score).topic
            worst_topic = min(sessions, key=lambda s: s.score).topic
        else:
            avg_score = 0
            grade_info = get_performance_grade(0)
            best_topic = "N/A"
            worst_topic = "N/A"

        student_data.append(
            {
                "student_id": student.id,
                "name": student.name,
                "age": student.age,
                "level": student.level,
                "total_sessions": len(sessions),
                "average_score": avg_score,
                "grade": grade_info["grade"],
                "best_topic": best_topic,
                "worst_topic": worst_topic,
                "created_at": student.created_at,
            }
        )

    student_data.sort(key=lambda x: x["average_score"], reverse=True)

    return {"total_students": len(student_data), "students": student_data}


@router.get("/analytics/time-series")
def get_time_series_data(
    days: int = Query(7, ge=1, le=365),
    db: Session = Depends(get_db),
):
    """Get performance over time (last N days)"""

    cutoff_date = datetime.utcnow() - timedelta(days=days)
    sessions = (
        db.query(StudentSession)
        .filter(StudentSession.completed_at >= cutoff_date)
        .order_by(StudentSession.completed_at)
        .all()
    )

    daily_data: Dict[str, Dict[str, Any]] = {}

    for session in sessions:
        date_key = session.completed_at.strftime("%Y-%m-%d")
        if date_key not in daily_data:
            daily_data[date_key] = {
                "date": date_key,
                "sessions": 0,
                "total_score": 0,
                "students": set(),
            }

        daily_data[date_key]["sessions"] += 1
        daily_data[date_key]["total_score"] += session.score
        daily_data[date_key]["students"].add(session.student_id)

    result = []
    for date_key in sorted(daily_data.keys()):
        data = daily_data[date_key]
        result.append(
            {
                "date": data["date"],
                "sessions": data["sessions"],
                "average_score": data["total_score"] / data["sessions"],
                "unique_students": len(data["students"]),
            }
        )

    return {"data": result, "period_days": days}


# ============================================================================
# EXPORT DATA
# ============================================================================


@router.get("/export/csv")
def export_to_csv(db: Session = Depends(get_db)):
    """Export all student data as CSV"""

    sessions = (
        db.query(StudentSession).order_by(StudentSession.completed_at.desc()).all()
    )

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow(
        [
            "Student Name",
            "Age",
            "Topic",
            "Score (%)",
            "Grade",
            "Correct",
            "Partial",
            "Incorrect",
            "Total Questions",
            "Accuracy Rate (%)",
            "Completed At",
        ]
    )

    for session in sessions:
        accuracy_rate = (
            (session.correct_count / session.total_questions) * 100
            if session.total_questions > 0
            else 0
        )
        writer.writerow(
            [
                session.student.name,
                session.student.age,
                session.topic,
                round(session.score, 2),
                session.grade,
                session.correct_count,
                session.partial_count,
                session.incorrect_count,
                session.total_questions,
                round(accuracy_rate, 2),
                session.completed_at.strftime("%Y-%m-%d %H:%M:%S"),
            ]
        )

    return {
        "csv_data": output.getvalue(),
        "filename": f"kaite_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        "total_records": len(sessions),
    }


@router.get("/export/json")
def export_to_json(db: Session = Depends(get_db)):
    """Export all student data as JSON"""

    students = db.query(Student).all()

    data: Dict[str, Any] = {
        "export_date": datetime.utcnow().isoformat(),
        "total_students": len(students),
        "students": [],
    }

    for student in students:
        sessions = (
            db.query(StudentSession)
            .filter(StudentSession.student_id == student.id)
            .order_by(StudentSession.completed_at.desc())
            .all()
        )

        student_data = {
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "level": student.level,
            "created_at": student.created_at.isoformat(),
            "total_sessions": len(sessions),
            "average_score": (
                sum(s.score for s in sessions) / len(sessions) if sessions else 0
            ),
            "sessions": [
                {
                    "id": s.id,
                    "topic": s.topic,
                    "score": s.score,
                    "grade": s.grade,
                    "correct": s.correct_count,
                    "partial": s.partial_count,
                    "incorrect": s.incorrect_count,
                    "completed_at": s.completed_at.isoformat(),
                }
                for s in sessions
            ],
        }
        data["students"].append(student_data)

    return data


# ============================================================================
# STUDENT MANAGEMENT
# ============================================================================


@router.get("/students")
def get_all_students(db: Session = Depends(get_db)):
    """Get list of all students with summary stats"""

    students = db.query(Student).all()

    student_list = []
    for student in students:
        sessions = (
            db.query(StudentSession)
            .filter(StudentSession.student_id == student.id)
            .all()
        )

        avg_score = sum(s.score for s in sessions) / len(sessions) if sessions else 0

        student_list.append(
            {
                "id": student.id,
                "name": student.name,
                "age": student.age,
                "level": student.level,
                "total_sessions": len(sessions),
                "average_score": avg_score,
                "grade": get_performance_grade(avg_score)["grade"],
                "created_at": student.created_at,
            }
        )

    student_list.sort(key=lambda x: x["name"])

    return {"students": student_list, "total_count": len(student_list)}


@router.get("/student-sessions/{student_name}")
def get_student_sessions(student_name: str, db: Session = Depends(get_db)):
    """Get all sessions for a specific student"""

    student = db.query(Student).filter(Student.name == student_name).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    sessions = (
        db.query(StudentSession)
        .filter(StudentSession.student_id == student.id)
        .order_by(StudentSession.completed_at.desc())
        .all()
    )

    return {
        "student_name": student_name,
        "total_sessions": len(sessions),
        "sessions": [
            {
                "id": s.id,
                "topic": s.topic,
                "score": s.score,
                "grade": s.grade,
                "correct": s.correct_count,
                "partial": s.partial_count,
                "incorrect": s.incorrect_count,
                "total_questions": s.total_questions,
                "completed_at": s.completed_at,
            }
            for s in sessions
        ],
    }


# ============================================================================
# RECOMMENDATIONS & INSIGHTS
# ============================================================================


@router.get("/recommendations/{student_name}")
def get_student_recommendations(student_name: str, db: Session = Depends(get_db)):
    """Get personalized recommendations for a student"""

    student = db.query(Student).filter(Student.name == student_name).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    sessions = (
        db.query(StudentSession)
        .filter(StudentSession.student_id == student.id)
        .order_by(StudentSession.completed_at.desc())
        .all()
    )

    if not sessions:
        return {
            "student_name": student_name,
            "recommendations": [
                {
                    "type": "start",
                    "message": (
                        "Welcome! Start with 'What is AI?' "
                        "to begin your learning journey."
                    ),
                    "priority": "high",
                }
            ],
        }

    recommendations = []

    # Aggregate scores per topic
    topic_scores: Dict[str, List[float]] = {}
    for session in sessions:
        topic_scores.setdefault(session.topic, []).append(session.score)

    # Topics needing work
    for topic, scores in topic_scores.items():
        avg_score = sum(scores) / len(scores)

        if avg_score < 70:
            recommendations.append(
                {
                    "type": "review",
                    "topic": topic,
                    "message": (
                        f"Your performance in '{topic}' needs improvement "
                        f"({avg_score:.1f}%). Try reviewing the lesson."
                    ),
                    "priority": "high",
                }
            )
        elif avg_score < 80:
            recommendations.append(
                {
                    "type": "practice",
                    "topic": topic,
                    "message": (
                        f"Keep practicing '{topic}' to master it ({avg_score:.1f}%)."
                    ),
                    "priority": "medium",
                }
            )

    # Strong topics
    best_topics = [
        (topic, sum(scores) / len(scores))
        for topic, scores in topic_scores.items()
        if (sum(scores) / len(scores)) >= 90
    ]

    if best_topics:
        best_topic = max(best_topics, key=lambda x: x[1])
        recommendations.append(
            {
                "type": "advance",
                "topic": best_topic[0],
                "message": (
                    f"Excellent work in '{best_topic[0]}'! "
                    "You're ready for advanced topics."
                ),
                "priority": "low",
            }
        )

    priority_order = {"high": 0, "medium": 1, "low": 2}
    recommendations.sort(key=lambda x: priority_order[x["priority"]])

    return {"student_name": student_name, "recommendations": recommendations}