# backend/main.py
"""
KAITE — AI Literacy Tutor Backend
FastAPI application with complete student, lesson, answer, and teacher endpoints
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from database import init_db
from routes import students, lessons, answers, teacher

# Initialize database tables
init_db()

# Create FastAPI app
app = FastAPI(
    title="KAITE API",
    description="AI Literacy Tutor Backend for Middle School Students",
    version="1.0.0",
    docs_url="/docs",
)

# Add CORS middleware (allow frontend to call backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# INCLUDE ROUTERS
# ============================================================================

app.include_router(students.router, tags=["Students"])
app.include_router(lessons.router, tags=["Lessons"])
app.include_router(answers.router, tags=["Answers"])
app.include_router(teacher.router, tags=["Teacher Dashboard"])

# ============================================================================
# ROOT & HEALTH ENDPOINTS
# ============================================================================


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "KAITE API is running!",
        "version": "1.0.0",
        "endpoints": {
            "students": "/students",
            "lessons": "/lessons",
            "answers": "/answers",
            "teacher": "/teacher",
            "docs": "/docs",
        },
    }


@app.get("/health")
def health():
    """Health check endpoint"""
    return {"status": "healthy", "service": "KAITE"}


# ============================================================================
# ERROR HANDLERS
# ============================================================================


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )


# ============================================================================
# MAIN
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    print("""
    ╔═══════════════════════════════════════╗
    ║     KAITE — AI Literacy Tutor       ║
    ║         Backend Server               ║
    ║                                       ║
    ║  Starting on http://127.0.0.1:8000  ║
    ║  Docs at http://127.0.0.1:8000/docs ║
    ╚═══════════════════════════════════════╝
    """)
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True, log_level="info")
