"""
Sehat AI - Pydantic Schemas for Chat Interaction
"""

from typing import List, Optional
from pydantic import BaseModel, Field, field_validator

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000, description="User's health concern in free text")
    language: str = Field(default="en", description="Language code: en (English), hi (Hindi), or te (Telugu)")

    @field_validator("message")
    @classmethod
    def validate_not_blank(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("Health concern message cannot be empty or whitespace only.")
        return stripped

    @field_validator("language")
    @classmethod
    def validate_language(cls, v: str) -> str:
        valid = ["en", "hi", "te"]
        if v.lower() not in valid:
            raise ValueError("Supported languages are 'en' (English), 'hi' (Hindi), or 'te' (Telugu).")
        return v.lower()

class ChatResponse(BaseModel):
    concern_summary: str
    possible_explanations: List[str]
    common_symptoms: List[str]
    home_care: List[str]
    when_to_see_doctor: List[str]
    warning_signs: List[str]
    about_medicines: str
    language: str
    source: str
    is_emergency: bool = False
    follow_up_question: Optional[str] = None
