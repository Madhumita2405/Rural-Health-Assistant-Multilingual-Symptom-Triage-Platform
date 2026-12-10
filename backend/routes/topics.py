"""
Sehat AI - Health Topics Routes
Provides educational health information topics with category filtering and search.
"""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query, status
from schemas.topic import TopicSummary, TopicDetail
from data.health_topics import get_all_topics, get_topic_by_id
from db.mongodb import get_topics_from_db, get_topic_by_id_from_db

router = APIRouter(prefix="/api", tags=["Health Topics"])

@router.get("/topics", response_model=List[TopicSummary])
def list_topics(
    category: Optional[str] = Query(None, description="Filter by category"),
    q: Optional[str] = Query(None, description="Search query")
):
    """
    Returns list of health educational topics.
    Supports filtering by category and search keywords.
    """
    # Prefer MongoDB if available, otherwise use local in-memory dataset
    db_topics = get_topics_from_db()
    topics = db_topics if db_topics is not None else get_all_topics()

    results = []
    q_low = q.lower().strip() if q else ""
    cat_low = category.lower().strip() if category else ""

    for t in topics:
        # Category filter
        if cat_low and t.get("category", "").lower() != cat_low:
            continue
        
        # Search filter across English, Hindi, and Telugu titles & descriptions
        if q_low:
            searchable_text = " ".join(str(t.get(field, "")) for field in (
                "title", "title_hi", "title_te", "short_description", "short_description_hi",
                "short_description_te", "category", "category_hi", "category_te"
            )).lower()
            if q_low not in searchable_text:
                continue

        results.append(TopicSummary(
            id=t["id"],
            title=t["title"],
            title_hi=t.get("title_hi"),
            title_te=t.get("title_te"),
            category=t["category"],
            category_hi=t.get("category_hi"),
            category_te=t.get("category_te"),
            short_description=t["short_description"],
            short_description_hi=t.get("short_description_hi"),
            short_description_te=t.get("short_description_te"),
            icon=t.get("icon", "Heart")
        ))

    return results

@router.get("/topics/{topic_id}", response_model=TopicDetail)
def get_topic_details(topic_id: str):
    """
    Returns complete detailed educational guidance for a specific health topic.
    """
    topic = get_topic_by_id_from_db(topic_id)
    if topic is None:
        topic = get_topic_by_id(topic_id)

    if topic is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Health topic with ID '{topic_id}' was not found."
        )

    return TopicDetail(**topic)
