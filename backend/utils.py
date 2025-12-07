# backend/utils.py
"""
Utility functions for KAITE:
- Answer evaluation with grace points
- Performance grading
- Adaptive pacing recommendations
- Predictive models for next topic
"""

from typing import List, Dict, Any

# ============================================================================
# GRACE POINT EVALUATION
# ============================================================================


def evaluate_answer_with_grace(
    question_type: str,
    acceptable_keywords: List[str],
    user_answer: str,
    correct_option: int = None,
) -> Dict[str, Any]:
    """
    Evaluate answer using grace point system:

    Multiple Choice:
        - Correct: 100 points
        - Incorrect: 0 points

    Short Answer / Reasoning:
        - Full credit (≥50% keywords): 100 points
        - Partial credit (25-49% keywords): 70-80 points (+ 10 grace bonus if ≥3 words)
        - No credit (<25% keywords): 0 points

    Returns:
        {
            "is_correct": bool,
            "status": "correct" | "partial" | "incorrect",
            "score": 0-100,
            "matched_keywords": [...],
            "match_percentage": 0-100
        }
    """

    if question_type == "multiple_choice":
        # Multiple choice uses a separate comparison
        return None

    # Open-ended answer evaluation
    user_text = user_answer.lower().strip()

    if not user_text:
        return {
            "is_correct": False,
            "status": "incorrect",
            "score": 0,
            "matched_keywords": [],
            "match_percentage": 0,
            "message": "Answer is empty",
        }

    # Find matched keywords
    matched_keywords = [
        kw for kw in acceptable_keywords if kw.lower() in user_text.lower()
    ]
    match_percentage = (
        (len(matched_keywords) / len(acceptable_keywords)) * 100
        if acceptable_keywords
        else 0
    )

    # Full credit (≥50%)
    if match_percentage >= 50:
        return {
            "is_correct": True,
            "status": "correct",
            "score": 100,
            "matched_keywords": matched_keywords,
            "match_percentage": match_percentage,
            "message": "Great answer! You covered all the key concepts.",
        }

    # Partial credit (25-49%)
    elif match_percentage >= 25:
        # Grace bonus: +10 points if answer has meaningful content (≥3 words)
        word_count = len(user_text.split())
        has_grace_content = word_count >= 3
        grace_bonus = 10 if has_grace_content else 0
        score = 70 + grace_bonus

        return {
            "is_correct": False,
            "status": "partial",
            "score": score,
            "matched_keywords": matched_keywords,
            "match_percentage": match_percentage,
            "message": f"Good effort! You got some key concepts ({len(matched_keywords)}/{len(acceptable_keywords)}).",
        }

    # No credit (<25%)
    else:
        return {
            "is_correct": False,
            "status": "incorrect",
            "score": 0,
            "matched_keywords": matched_keywords,
            "match_percentage": match_percentage,
            "message": "Not quite. Review the lesson and try again.",
        }


def evaluate_multiple_choice(user_choice: int, correct_choice: int) -> Dict[str, Any]:
    """Evaluate multiple choice answer"""
    is_correct = user_choice == correct_choice

    return {
        "is_correct": is_correct,
        "status": "correct" if is_correct else "incorrect",
        "score": 100 if is_correct else 0,
        "message": "Correct!" if is_correct else "Incorrect. Try again!",
    }


# ============================================================================
# PERFORMANCE GRADING
# ============================================================================


def get_performance_grade(score_percentage: float) -> Dict[str, Any]:
    """
    Convert raw score to meaningful grade with stars and feedback

    Score Ranges:
        - 90-100%: Excellent (⭐⭐⭐⭐⭐)
        - 80-89%:  Good (⭐⭐⭐⭐)
        - 70-79%:  Average (⭐⭐⭐)
        - 0-69%:   Poor (⭐⭐)
    """

    if score_percentage >= 90:
        return {
            "grade": "Excellent",
            "level": "excellent",
            "stars": "⭐⭐⭐⭐⭐",
            "message": "Outstanding work! You've mastered this topic!",
            "emoji": "🎉",
            "color": "#27ae60",
        }
    elif score_percentage >= 80:
        return {
            "grade": "Good",
            "level": "good",
            "stars": "⭐⭐⭐⭐",
            "message": "Strong understanding! You're on your way!",
            "emoji": "🌟",
            "color": "#2185d0",
        }
    elif score_percentage >= 70:
        return {
            "grade": "Average",
            "level": "average",
            "stars": "⭐⭐⭐",
            "message": "Good progress! Keep practicing!",
            "emoji": "💪",
            "color": "#f39c12",
        }
    else:
        return {
            "grade": "Poor",
            "level": "poor",
            "stars": "⭐⭐",
            "message": "Keep going! Review the lesson and try again!",
            "emoji": "📚",
            "color": "#e74c3c",
        }


# ============================================================================
# ADAPTIVE PACING & RECOMMENDATIONS
# ============================================================================


def get_adaptive_recommendation(
    topic: str, grade_level: str, score: float, topics_completed: List[str] = None
) -> Dict[str, Any]:
    """
    Generate personalized recommendation based on:
    - Current topic
    - Performance grade
    - Score percentage
    - Topics already completed

    Returns:
        {
            "recommendation": "...",
            "next_topic": "What is AI?" | "Training Data" | "Bias & Fairness",
            "action": "advance" | "retry" | "review_prerequisites"
        }
    """

    if topics_completed is None:
        topics_completed = []

    # Define topic progression
    TOPIC_PROGRESSION = ["What is AI?", "Training Data", "Bias & Fairness"]
    current_idx = TOPIC_PROGRESSION.index(topic) if topic in TOPIC_PROGRESSION else 0

    # Recommendations based on grade
    if grade_level == "excellent":
        if current_idx < len(TOPIC_PROGRESSION) - 1:
            next_topic = TOPIC_PROGRESSION[current_idx + 1]
            return {
                "recommendation": f"🚀 Amazing job! You're ready for the next challenge: '{next_topic}'",
                "next_topic": next_topic,
                "action": "advance",
                "message": "You've mastered this topic. Let's keep building your AI literacy!",
            }
        else:
            return {
                "recommendation": "🏆 You've completed all topics! You're an AI literacy expert!",
                "next_topic": None,
                "action": "completed",
                "message": "Consider teaching what you've learned to others!",
            }

    elif grade_level == "good":
        if current_idx < len(TOPIC_PROGRESSION) - 1:
            next_topic = TOPIC_PROGRESSION[current_idx + 1]
            return {
                "recommendation": f"✅ Great work! You're ready for '{next_topic}'",
                "next_topic": next_topic,
                "action": "advance",
                "message": f"You have a good understanding. Let's move to the next topic!",
            }
        else:
            return {
                "recommendation": "✨ You've completed all topics with strong performance!",
                "next_topic": None,
                "action": "completed",
                "message": "Excellent progress throughout the course!",
            }

    elif grade_level == "average":
        return {
            "recommendation": f"📖 Good effort! Try '{topic}' again to strengthen your understanding.",
            "next_topic": topic,
            "action": "retry",
            "message": "Review the lesson once more and retake the quiz to improve your score.",
        }

    else:  # poor
        # If not first topic, go back to review prerequisite
        if current_idx > 0:
            prev_topic = TOPIC_PROGRESSION[current_idx - 1]
            return {
                "recommendation": f"🔄 Let's review '{prev_topic}' to build a stronger foundation.",
                "next_topic": prev_topic,
                "action": "review_prerequisites",
                "message": "Understanding the basics will help you tackle this topic better.",
            }
        else:
            return {
                "recommendation": f"📚 Review '{topic}' and try again!",
                "next_topic": topic,
                "action": "retry",
                "message": "Go through the lesson carefully and retake the quiz.",
            }


def predict_student_performance(
    pre_screen_performance: float,
    current_topic: str,
    completed_topics: List[str] = None,
) -> Dict[str, Any]:
    """
    Simple predictive model for student performance

    Based on:
    - Pre-screen test score
    - Number of topics completed
    - Topic complexity

    Returns:
        {
            "predicted_level": "Beginner" | "Intermediate" | "Advanced",
            "confidence": 0-1,
            "recommended_difficulty": "Easy" | "Medium" | "Hard"
        }
    """

    if completed_topics is None:
        completed_topics = []

    # Simple logic: pre-screen score + experience → level
    base_score = pre_screen_performance
    experience_bonus = len(completed_topics) * 5  # +5 per completed topic
    adjusted_score = min(100, base_score + experience_bonus)

    if adjusted_score >= 80:
        level = "Advanced"
        difficulty = "Hard"
        confidence = 0.85
    elif adjusted_score >= 60:
        level = "Intermediate"
        difficulty = "Medium"
        confidence = 0.75
    else:
        level = "Beginner"
        difficulty = "Easy"
        confidence = 0.70

    return {
        "predicted_level": level,
        "confidence": confidence,
        "recommended_difficulty": difficulty,
        "adjusted_score": adjusted_score,
    }


# ============================================================================
# SESSION ANALYTICS
# ============================================================================


def calculate_session_score(scores: List[float]) -> float:
    """Calculate average score from all question scores"""
    if not scores:
        return 0
    return sum(scores) / len(scores)


def calculate_session_stats(scores: List[float], statuses: List[str]) -> Dict[str, Any]:
    """Calculate detailed session statistics"""

    correct_count = statuses.count("correct")
    partial_count = statuses.count("partial")
    incorrect_count = statuses.count("incorrect")
    total_questions = len(scores)

    average_score = calculate_session_score(scores)

    return {
        "total_questions": total_questions,
        "correct_count": correct_count,
        "partial_count": partial_count,
        "incorrect_count": incorrect_count,
        "average_score": average_score,
        "accuracy_rate": (correct_count / total_questions * 100)
        if total_questions > 0
        else 0,
        "partial_rate": (partial_count / total_questions * 100)
        if total_questions > 0
        else 0,
    }
