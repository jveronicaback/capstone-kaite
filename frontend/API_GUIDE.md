KAITE Frontend – API Integration Guide

This guide explains how the KAITE frontend communicates with the FastAPI backend at http://localhost:8000.
All API interactions are handled through the helper function apiCall() inside app.js.

⸻

Base URL

http://localhost:8000

Backend must be running using:

cd backend
uvicorn main:app –reload

⸻

1. Student API Endpoints

Register a Student

POST /students/register

Request Body:
{ “name”: “Alice”, “age”: 12 }

Response:
Returns the created student profile.

⸻

Get Student Profile

GET /students/profile/{student_name}

Example: /students/profile/Alice

⸻

2. Lesson API Endpoints

Get All Lesson Topics

GET /lessons/topics

Response: list of lesson topic names.

⸻

Get Full Lesson

GET /lessons/{topic_name}

Response includes:
• lesson title
• paragraphs of content
• list of questions

⸻

Get Single Question

GET /lessons/{topic_name}/question/{question_index}

Used when loading each question individually.

⸻

3. Answer / Evaluation API

Submit Answer

POST /answers/{student_name}/{topic}/submit-answer

Request Body:
{ “question_index”: 0, “user_answer”: “…” }

Response includes:
• correctness
• status (correct / partial / incorrect)
• score
• explanation
• hints
• matched keywords
• match percentage

⸻

Complete Session

POST /answers/{student_name}/{topic}/complete-session

Response includes summary:
• total score
• grade
• stars
• correct / partial / incorrect counts
• recommendation for next topic

⸻

4. Teacher Dashboard API

Teacher Login

POST /teacher/login?password=kaite2025

Response: login confirmation.

⸻

Dashboard Summary

GET /teacher/dashboard

Returns all student sessions + scores + grades.

⸻

Analytics by Topic

GET /teacher/analytics/by-topic

Response includes:
• grade distribution
• unique students
• average score per topic

⸻

Export CSV

GET /teacher/export/csv

Response contains:
• csv_data (string)
• filename

⸻

5. Error Handling (Frontend)

All API errors from the backend are caught inside apiCall() and displayed to the user.

⸻

6. CORS

Backend is configured to allow requests from frontend on http://localhost:8001.

⸻

7. Local Development Checklist

Backend:
• Run backend → uvicorn main:app –reload
• API docs → http://localhost:8000/docs

Frontend:
• Run → python -m http.server 8001
• Open → http://localhost:8001

Integration:
• API base URL must point to http://localhost:8000
• Ensure database file exists → backend/kaite_db.sqlite

⸻

8. Troubleshooting

Problem: 404 for app.js
Cause: Wrong script path
Fix: Use  in index.html

Problem: Cannot reach backend
Cause: Backend not running or wrong terminal
Fix: Restart uvicorn

Problem: CORS error
Cause: Missing middleware
Fix: Ensure CORS block exists in main.py

Problem: JSON errors
Cause: Invalid request body
Fix: Check browser Network tab for details

⸻

END OF DOCUMENT

This file completes the frontend API guide for KAITE.