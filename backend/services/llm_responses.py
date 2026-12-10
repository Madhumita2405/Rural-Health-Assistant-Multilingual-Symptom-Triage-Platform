"""Helpers for safely parsing OpenAI-compatible chat completion responses."""

import json
import re
from typing import Any, Dict


_ARRAY_FIELDS = (
    "possible_explanations",
    "common_symptoms",
    "home_care",
    "when_to_see_doctor",
    "warning_signs",
)
_REQUIRED_FIELDS = (
    "concern_summary",
    "possible_explanations",
    "home_care",
    "when_to_see_doctor",
    "warning_signs",
    "about_medicines",
)


def parse_llm_content(content: Any) -> Dict[str, Any]:
    """Parse and validate model JSON without coercing malformed values."""
    if not isinstance(content, str) or not content.strip():
        raise ValueError("LLM response content is empty or not text")

    candidate = content.strip()
    fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", candidate, flags=re.IGNORECASE | re.DOTALL)
    if fenced:
        candidate = fenced.group(1).strip()

    try:
        parsed = json.loads(candidate)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError("LLM response is not valid JSON") from exc
    if not isinstance(parsed, dict):
        raise ValueError("LLM response must be a JSON object")

    missing = [field for field in _REQUIRED_FIELDS if field not in parsed]
    if missing:
        raise ValueError("LLM response is missing required fields")

    normalized: Dict[str, Any] = {}
    for field in ("concern_summary", "about_medicines"):
        value = parsed[field]
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"LLM response field '{field}' must be non-empty text")
        normalized[field] = value.strip()

    for field in _ARRAY_FIELDS:
        value = parsed.get(field, [])
        if not isinstance(value, list) or any(not isinstance(item, str) or not item.strip() for item in value):
            raise ValueError(f"LLM response field '{field}' must be a list of non-empty strings")
        normalized[field] = [item.strip() for item in value]
    if not normalized["possible_explanations"] or not normalized["home_care"] or not normalized["when_to_see_doctor"]:
        raise ValueError("LLM response is missing useful guidance")

    follow_up = parsed.get("follow_up_question")
    if follow_up is not None and not isinstance(follow_up, str):
        raise ValueError("LLM response field 'follow_up_question' must be text or null")
    normalized["follow_up_question"] = follow_up.strip() if follow_up and follow_up.strip() else None
    return normalized

