"""
Sehat AI - Pydantic Schemas for Health Topics
"""

from typing import List, Optional
from pydantic import BaseModel

class TopicSummary(BaseModel):
    id: str
    title: str
    title_hi: Optional[str] = None
    title_te: Optional[str] = None
    category: str
    category_hi: Optional[str] = None
    category_te: Optional[str] = None
    short_description: str
    short_description_hi: Optional[str] = None
    short_description_te: Optional[str] = None
    icon: Optional[str] = "Heart"

class TopicDetail(TopicSummary):
    full_description: str
    common_symptoms: List[str]
    home_care: List[str]
    when_to_see_doctor: List[str]
    prevention: List[str]
