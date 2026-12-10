# """
# Rural Health Assistant - Pydantic Schemas for Symptom Guidance & Triage
# """

# from typing import List, Optional
# from pydantic import BaseModel, Field, field_validator

# class TriageRequest(BaseModel):
#     symptoms: str = Field(..., min_length=1, max_length=2000, description="User's described symptoms in free text")
#     duration: Optional[str] = Field(None, max_length=100, description="Optional duration (e.g. 2 days, 1 week)")
#     severity: Optional[str] = Field(None, max_length=50, description="Optional severity (e.g. Mild, Moderate, Severe)")
#     language: str = Field(default="en", description="Language code: en, hi, or te")

#     @field_validator("symptoms")
#     @classmethod
#     def validate_not_blank(cls, v: str) -> str:
#         stripped = v.strip()
#         if not stripped:
#             raise ValueError("Symptoms description cannot be empty or whitespace only.")
#         return stripped

#     @field_validator("language")
#     @classmethod
#     def validate_language(cls, v: str) -> str:
#         valid = ["en", "hi", "te"]
#         if v.lower() not in valid:
#             raise ValueError("Supported languages are 'en' (English), 'hi' (Hindi), or 'te' (Telugu).")
#         return v.lower()

# class TriageResponse(BaseModel):
#     concern_summary: str
#     possible_explanations: List[str]
#     home_care: List[str]
#     when_to_see_doctor: List[str]
#     warning_signs: List[str]
#     about_medicines: str
#     language: str
#     source: str
#     is_emergency: bool = False
#     duration: Optional[str] = None
#     severity: Optional[str] = None
"""
Rural Health Assistant - Pydantic Schemas for Symptom Guidance & Triage
"""

from typing import List, Optional
from pydantic import BaseModel, Field, field_validator

class TriageRequest(BaseModel):
    symptoms: str = Field(..., min_length=1, max_length=2000, description="User's described symptoms in free text")
    duration: Optional[str] = Field(None, max_length=100, description="Optional duration (e.g. 2 days, 1 week)")
    severity: Optional[str] = Field(None, max_length=50, description="Optional severity (e.g. Mild, Moderate, Severe)")
    age: Optional[str] = Field(None, max_length=50, description="Optional patient age (e.g. 4 years, 35, 68)")
    language: str = Field(default="en", description="Language code: en, hi, or te")

    @field_validator("symptoms")
    @classmethod
    def validate_not_blank(cls, v: str) -> str:
        stripped = v.strip()
        if not stripped:
            raise ValueError("Symptoms description cannot be empty or whitespace only.")
        return stripped

    @field_validator("language")
    @classmethod
    def validate_language(cls, v: str) -> str:
        valid = ["en", "hi", "te"]
        if v.lower() not in valid:
            raise ValueError("Supported languages are 'en' (English), 'hi' (Hindi), or 'te' (Telugu).")
        return v.lower()

class TriageResponse(BaseModel):
    concern_summary: str
    possible_explanations: List[str]
    home_care: List[str]
    when_to_see_doctor: List[str]
    warning_signs: List[str]
    about_medicines: str
    language: str
    source: str
    is_emergency: bool = False
    duration: Optional[str] = None
    severity: Optional[str] = None
    age: Optional[str] = None