"""
Rural Health Assistant Backend
FastAPI server providing educational health guidance, symptom triage, emergency warnings, and multilingual support.
"""

import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from db.mongodb import close_db, init_db, is_db_connected
from routes.chat import router as chat_router
from routes.triage import router as triage_router
from routes.topics import router as topics_router
from routes.stats import router as stats_router

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize optional database connection and sync clean topics
    init_db()
    try:
        yield
    finally:
        close_db()

app = FastAPI(
    title="Rural Health Assistant API",
    description="Multilingual health assistant backend providing safe, non-diagnostic guidance.",
    version="1.0.0",
    lifespan=lifespan
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for local development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API Routers
app.include_router(chat_router)
app.include_router(triage_router)
app.include_router(topics_router)
app.include_router(stats_router)

@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Rural Health Assistant API",
        "documentation": "/docs",
        "status": "active"
    }

@app.get("/api/health", tags=["Health"])
def health_check():
    """
    Health check endpoint verifying backend availability,
    database connection status, and active AI mode.
    """
    has_llm = bool(os.getenv("LLM_API_KEY", "").strip())
    return {
        "status": "healthy",
        "service": "Rural Health Assistant Backend",
        "version": "1.0.0",
        "database_connected": is_db_connected(),
        "database_mode": "MongoDB" if is_db_connected() else "Local Educational Dataset",
        "ai_mode": "LLM Configured (fallback enabled)" if has_llm else "Local Educational Fallback",
        "supported_languages": ["en", "hi", "te"],
        "disclaimer": "Informational health assistant. Not a substitute for a doctor."
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
