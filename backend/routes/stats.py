"""
Rural Health Assistant - Educational Statistics Route
"""

from fastapi import APIRouter
from data.health_topics import get_all_topics
from db.mongodb import is_db_connected
import os

router = APIRouter(prefix="/api", tags=["Statistics"])

@router.get("/stats")
def get_stats():
    """
    Returns general system statistics and operational mode.
    """
    topics = get_all_topics()
    categories = list(set(t["category"] for t in topics))
    has_llm = bool(os.getenv("LLM_API_KEY", "").strip())

    return {
        "total_topics": len(topics),
        "total_categories": len(categories),
        "categories": categories,
        "supported_languages": [
            {"code": "en", "name": "English", "native": "English"},
            {"code": "hi", "name": "Hindi", "native": "हिन्दी"},
            {"code": "te", "name": "Telugu", "native": "తెలుగు"}
        ],
        "database_connected": is_db_connected(),
        "database_mode": "MongoDB" if is_db_connected() else "Local Educational Dataset",
        "ai_mode": "LLM Configured (fallback enabled)" if has_llm else "Local Educational Fallback",
        "version": "1.0.0",
        "system_name": "Rural Health Assistant",
        "disclaimer": "Rural Health Assistant is an educational tool and is not a substitute for clinical medical evaluation."
    }
