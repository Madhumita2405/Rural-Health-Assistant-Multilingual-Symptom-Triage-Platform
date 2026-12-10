"""
Rural Health Assistant - Backend API Tests
Tests API health, chat validation, triage endpoint, multilingual fallbacks,
emergency warning signs, absence of pregnancy/breastfeeding content, and health topics.
"""

import sys
import os
import pytest
from fastapi.testclient import TestClient

# Ensure backend root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from main import app

client = TestClient(app)

@pytest.fixture(autouse=True)
def keep_tests_offline(monkeypatch):
    """Prevent tests from using credentials, MongoDB, or an external LLM."""
    monkeypatch.setenv("LLM_API_KEY", "")
    monkeypatch.setenv("MONGODB_URI", "")

def test_health_endpoint():
    """Test GET /api/health returns 200 and expected status fields."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "Rural Health Assistant" in data["service"]
    assert "supported_languages" in data
    assert "en" in data["supported_languages"]

def test_valid_chat_request_headache():
    """Test valid chat request for headache returns relevant headache guidance."""
    payload = {
        "message": "I have a headache and feel tired",
        "language": "en"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "headache" in data["concern_summary"].lower()
    assert data["language"] == "en"
    assert data["is_emergency"] is False
    assert len(data["home_care"]) > 0

def test_chat_different_questions_return_different_answers():
    """Verify that different questions do NOT return the same response."""
    res_headache = client.post("/api/chat", json={"message": "I have a headache", "language": "en"}).json()
    res_dehydration = client.post("/api/chat", json={"message": "How can I prevent dehydration in summer?", "language": "en"}).json()
    res_cough = client.post("/api/chat", json={"message": "I have a persistent cough", "language": "en"}).json()
    res_stomach = client.post("/api/chat", json={"message": "My stomach hurts after eating spicy food", "language": "en"}).json()

    assert "headache" in res_headache["concern_summary"].lower()
    assert "dehydration" in res_dehydration["concern_summary"].lower() or "fluid" in res_dehydration["concern_summary"].lower()
    assert "cough" in res_cough["concern_summary"].lower()
    assert "stomach" in res_stomach["concern_summary"].lower()

    # Verify they are all distinct
    assert res_headache["concern_summary"] != res_dehydration["concern_summary"]
    assert res_cough["concern_summary"] != res_stomach["concern_summary"]

def test_no_pregnancy_or_breastfeeding_in_topics():
    """Verify that pregnancy and breastfeeding content has been completely purged."""
    response = client.get("/api/topics")
    assert response.status_code == 200
    topics = response.json()
    for t in topics:
        assert t["id"] != "maternal-nutrition"
        for text in [t.get("title", ""), t.get("short_description", "")]:
            low = text.lower()
            assert "pregnant" not in low
            assert "pregnancy" not in low
            assert "breastfeed" not in low
            assert "lactat" not in low

def test_triage_endpoint_valid_request():
    """Test POST /api/triage with duration and severity."""
    payload = {
        "symptoms": "I have had a mild cough and scratchy throat",
        "duration": "3 days",
        "severity": "Mild",
        "language": "en"
    }
    response = client.post("/api/triage", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "concern_summary" in data
    assert "Duration: 3 days" in data["concern_summary"]
    assert len(data["home_care"]) > 0
    assert len(data["when_to_see_doctor"]) > 0
    assert data["is_emergency"] is False

def test_triage_emergency_detection():
    """Test POST /api/triage detects critical emergency warning signs."""
    payload = {
        "symptoms": "Severe chest pain and cannot breathe",
        "duration": "10 minutes",
        "severity": "Severe",
        "language": "en"
    }
    response = client.post("/api/triage", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["is_emergency"] is True
    assert data["source"] == "emergency_rule"
    assert any("emergency" in sign.lower() or "warning" in sign.lower() for sign in data["warning_signs"])

def test_unsupported_question_handling():
    """Test that an unfamiliar / unsupported question explains the limitation honestly."""
    payload = {
        "message": "Can you explain quantum computing and cryptography?",
        "language": "en"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    # Must explain limitation, NOT return an unrelated health topic or breastfeeding!
    assert "not covered" in data["possible_explanations"][0].lower() or "local" in data["possible_explanations"][0].lower()

def test_chat_hindi_response():
    """Test chat fallback response in Hindi."""
    payload = {
        "message": "मुझे बुखार और कंपकंपी है",
        "language": "hi"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["language"] == "hi"
    assert "बुखार" in data["concern_summary"]

def test_chat_telugu_response():
    """Test chat fallback response in Telugu."""
    payload = {
        "message": "నాకు తలనొప్పిగా ఉంది",
        "language": "te"
    }
    response = client.post("/api/chat", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["language"] == "te"
    assert "తలనొప్పి" in data["concern_summary"]

def test_empty_chat_message_validation():
    """Test that empty message is rejected with 422."""
    response = client.post("/api/chat", json={"message": "   ", "language": "en"})
    assert response.status_code == 422

def test_topics_endpoint():
    """Test GET /api/topics returns at least 10 clean topics."""
    response = client.get("/api/topics")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 10

def test_topic_detail_endpoint():
    """Test GET /api/topics/{topic_id}."""
    response = client.get("/api/topics/headache")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "headache"
    assert len(data["home_care"]) > 0

def test_unknown_topic_returns_404():
    """Test GET /api/topics/unknown returns 404."""
    response = client.get("/api/topics/unknown_topic_xyz")
    assert response.status_code == 404

def test_local_fallback_covers_multiple_reported_symptoms():
    from services.health_guidance import get_educational_guidance

    result = get_educational_guidance("I have a headache and mild fever since yesterday", "en")
    assert "headache" in result["concern_summary"].lower()
    assert "fever" in result["concern_summary"].lower()
    assert result["possible_explanations"]
    assert result["home_care"]

def test_local_fallback_corrects_common_spelling_variation():
    from services.health_guidance import match_topic_key

    assert match_topic_key("I have a feaver") == "fever"

def test_unrelated_text_does_not_match_a_health_topic():
    from services.health_guidance import match_topic_key

    assert match_topic_key("Could you explain quantum computing?") == "unsupported"

def test_llm_json_parser_accepts_fenced_json_and_rejects_string_lists():
    from services.llm_responses import parse_llm_content

    valid = '''```json
    {"concern_summary":"Head discomfort","possible_explanations":["Common possibility"],
    "common_symptoms":[],"home_care":["Rest"],"when_to_see_doctor":["If worsening"],
    "warning_signs":[],"about_medicines":"Ask a clinician","follow_up_question":null}
    ```'''
    parsed = parse_llm_content(valid)
    assert parsed["possible_explanations"] == ["Common possibility"]
    assert parsed["common_symptoms"] == []

    valid = valid.replace('["Common possibility"]', '"Common possibility"')
    with pytest.raises(ValueError):
        parse_llm_content(valid)

def test_malformed_llm_response_uses_relevant_local_fallback(monkeypatch):
    import services.chatbot as chatbot

    class FakeResponse:
        def raise_for_status(self):
            return None

        def json(self):
            return {"choices": [{"message": {"content": '{"concern_summary":"","possible_explanations":"bad"}'}}]}

    monkeypatch.setattr(chatbot, "get_llm_config", lambda: ("configured", "https://example.invalid", "test-model"))
    monkeypatch.setattr(chatbot.requests, "post", lambda *args, **kwargs: FakeResponse())
    response = chatbot.process_chat_message("I have a headache", "en")

    assert response["source"] == "local_fallback"
    assert "headache" in response["concern_summary"].lower()
    assert response["home_care"]

def test_topic_search_includes_localized_descriptions():
    from routes.topics import list_topics

    results = list_topics(category=None, q="नींद की कमी")
    assert any(topic.id == "headache" for topic in results)

def test_optional_database_uses_local_topics_when_uri_is_missing(monkeypatch):
    import db.mongodb as mongodb

    monkeypatch.setenv("MONGODB_URI", "")
    mongodb.init_db()
    assert mongodb.is_db_connected() is False
    assert mongodb.get_topics_from_db() is None

def test_application_starts_without_mongodb(monkeypatch):
    monkeypatch.setenv("MONGODB_URI", "")
    with TestClient(app) as startup_client:
        response = startup_client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["database_mode"] == "Local Educational Dataset"

def test_negated_emergency_phrase_does_not_trigger_emergency():
    from services.emergency_detector import check_emergency_symptoms

    is_emergency, _ = check_emergency_symptoms("I do not have chest pain", "en")
    assert is_emergency is False

def test_unexpected_chat_error_does_not_expose_internal_details(monkeypatch):
    from fastapi import HTTPException
    import routes.chat as chat_route
    from schemas.chat import ChatRequest

    def fail_processing(**kwargs):
        raise RuntimeError("private configuration detail")

    monkeypatch.setattr(chat_route, "process_chat_message", fail_processing)
    with pytest.raises(HTTPException) as error:
        chat_route.chat_endpoint(ChatRequest(message="headache", language="en"))
    assert "private configuration detail" not in error.value.detail

def test_unexpected_triage_error_does_not_expose_internal_details(monkeypatch):
    from fastapi import HTTPException
    import routes.triage as triage_route
    from schemas.triage import TriageRequest

    def fail_processing(**kwargs):
        raise RuntimeError("private configuration detail")

    monkeypatch.setattr(triage_route, "process_triage", fail_processing)
    with pytest.raises(HTTPException) as error:
        triage_route.triage_endpoint(TriageRequest(symptoms="headache", language="en"))
    assert "private configuration detail" not in error.value.detail
