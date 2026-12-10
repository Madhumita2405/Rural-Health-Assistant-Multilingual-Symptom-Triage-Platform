"""
Rural Health Assistant - Core Chatbot Service
Coordinates emergency detection, optional LLM API communication, and local educational fallback.
"""

import os
import logging
from typing import Dict, Any
import requests
from dotenv import load_dotenv

from services.emergency_detector import check_emergency_symptoms
from services.health_guidance import get_educational_guidance
from services.llm_responses import parse_llm_content

logger = logging.getLogger("rural_health_assistant.chatbot")
load_dotenv(override=False)

SYSTEM_PROMPT = """You are Rural Health Assistant, a compassionate, educational health assistant for rural and underserved communities.
You provide clear, simple, non-diagnostic health information to users.
Important rules:
1. You are NOT a doctor and must NEVER give a definitive medical diagnosis.
2. Clearly distinguish reported symptoms from general possibilities.
3. NEVER prescribe specific drug dosages, brand names, or medication regimens. Always state that medicines require a qualified clinician.
4. Only suggest safe, low-risk home self-care (hydration, clean water, rest, balanced nutrition, cooling sponge for fever).
5. Highlight red flags and emergency warning signs prominently.
6. Strictly do not provide pregnancy, prenatal, or breastfeeding advice in this application.
7. Address the exact question and every symptom the user reports. Do not default to "consult a doctor" when safe general information is available.
8. If the user input is vague or brief, ask one gentle, relevant follow-up question.
9. You MUST respond in the requested language: English ('en'), Hindi ('hi'), or Telugu ('te') using natural, respectful script.
10. Respond with ONLY valid JSON with the following exact keys:
{
  "concern_summary": "Simple summary of user concern",
  "possible_explanations": ["Possibility 1", "Possibility 2"],
  "common_symptoms": ["Symptom 1", "Symptom 2"],
  "home_care": ["Safe home care step 1", "Safe home care step 2"],
  "when_to_see_doctor": ["Medical consultation indicator 1", "Medical consultation indicator 2"],
  "warning_signs": ["Emergency warning sign 1", "Emergency warning sign 2"],
  "about_medicines": "Clear statement that prescription medicines require a qualified doctor",
  "follow_up_question": "Optional polite clarifying question if needed"
}
"""

def get_llm_config():
    """Returns configuration loaded from the process environment at startup."""
    api_key = os.getenv("LLM_API_KEY", "").strip()
    api_url = os.getenv("LLM_API_URL", "https://api.openai.com/v1/chat/completions").strip()
    model = os.getenv("LLM_MODEL", "gpt-3.5-turbo").strip()
    return api_key, api_url, model

def query_llm(message: str, language: str) -> Dict[str, Any]:
    """Attempts to query the configured LLM API with proper error handling."""
    api_key, api_url, model = get_llm_config()
    
    if not api_key:
        raise ValueError("No LLM_API_KEY configured.")

    lang_names = {"en": "English", "hi": "Hindi (हिंदी)", "te": "Telugu (తెలుగు)"}
    target_lang_name = lang_names.get(language, "English")

    user_prompt = f"Target response language: {target_lang_name} (code: {language}).\nUser's health concern: \"{message}\"\nProvide the structured JSON response in {target_lang_name}."

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": 0.3,
        "response_format": {"type": "json_object"}
    }

    try:
        response = requests.post(api_url, headers=headers, json=payload, timeout=12)
        response.raise_for_status()
        data = response.json()
        
        content = data["choices"][0]["message"]["content"]
        parsed = parse_llm_content(content)

        return {
            "concern_summary": parsed["concern_summary"],
            "possible_explanations": parsed["possible_explanations"],
            "common_symptoms": parsed["common_symptoms"],
            "home_care": parsed["home_care"],
            "when_to_see_doctor": parsed["when_to_see_doctor"],
            "warning_signs": parsed["warning_signs"],
            "about_medicines": parsed["about_medicines"],
            "language": language,
            "source": "llm",
            "is_emergency": False,
            "follow_up_question": parsed["follow_up_question"]
        }
    except requests.exceptions.HTTPError as http_err:
        status_code = http_err.response.status_code if http_err.response else "unknown"
        logger.warning(f"LLM API HTTP Error ({status_code}). Falling back to local educational rules.")
        raise
    except Exception as err:
        logger.warning(f"LLM API request failed: {type(err).__name__}. Falling back to local educational rules.")
        raise

def process_chat_message(message: str, language: str = "en") -> Dict[str, Any]:
    """
    Main chat processing pipeline:
    1. Check for emergency warning signs first.
    2. Try LLM if configured.
    3. Seamlessly fallback to educational knowledge base.
    """
    clean_msg = message.strip()
    valid_lang = language.lower() if language.lower() in ["en", "hi", "te"] else "en"

    # Step 1: Emergency check
    is_emergency, emergency_resp = check_emergency_symptoms(clean_msg, valid_lang)
    if is_emergency and emergency_resp:
        return emergency_resp

    # Step 2: Try LLM if API key is provided
    api_key, _, _ = get_llm_config()
    if api_key:
        try:
            return query_llm(clean_msg, valid_lang)
        except Exception:
            pass  # Proceed to local educational fallback

    # Step 3: Local fallback
    return get_educational_guidance(clean_msg, valid_lang)
