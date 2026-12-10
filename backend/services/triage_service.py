# """
# Rural Health Assistant - Symptom Guidance & Triage Service
# Provides structured, non-diagnostic guidance for user-submitted symptoms,
# considering reported duration and severity while prioritizing emergency safety.
# """

# import logging
# from typing import Dict, Any, Optional
# import requests

# from services.emergency_detector import check_emergency_symptoms
# from services.health_guidance import get_educational_guidance
# from services.chatbot import get_llm_config
# from services.llm_responses import parse_llm_content

# logger = logging.getLogger("rural_health_assistant.triage")

# TRIAGE_SYSTEM_PROMPT = """You are Rural Health Assistant, providing educational symptom guidance for community members.
# Important rules:
# 1. You are NOT a doctor and must NEVER give a definitive diagnosis.
# 2. Label explanations as general possibilities only.
# 3. NEVER prescribe medications, dosages, or drug brands.
# 4. Provide safe, low-risk home self-care measures.
# 5. Highlight warning signs and clear indicators for when to see a doctor.
# 6. Explain useful self-care and general treatment information when safe; do not send every user to a doctor without explaining the reason or urgency.
# 7. Strictly do not provide pregnancy or breastfeeding content.
# 8. You MUST respond in the requested language: English ('en'), Hindi ('hi'), or Telugu ('te').
# 9. Respond with ONLY valid JSON with the exact keys:
# {
#   "concern_summary": "Simple summary of user symptoms and reported duration/severity",
#   "possible_explanations": ["Possibility 1", "Possibility 2"],
#   "home_care": ["Safe home care step 1", "Safe home care step 2"],
#   "when_to_see_doctor": ["When to consult doctor indicator 1", "When to consult doctor indicator 2"],
#   "warning_signs": ["Warning sign 1", "Warning sign 2"],
#   "about_medicines": "Clear statement that prescription medications require a licensed clinician"
# }
# """

# def process_triage(
#     symptoms: str,
#     duration: Optional[str] = None,
#     severity: Optional[str] = None,
#     language: str = "en"
# ) -> Dict[str, Any]:
#     """
#     Evaluates submitted symptoms with optional duration and severity.
#     Checks for emergencies first, then calls LLM if configured,
#     or falls back to verified educational guidance.
#     """
#     clean_symptoms = symptoms.strip()
#     valid_lang = language.lower() if language.lower() in ["en", "hi", "te"] else "en"

#     # Step 1: Priority check for obvious emergency warning signs
#     is_emergency, emergency_resp = check_emergency_symptoms(clean_symptoms, valid_lang)
#     if is_emergency and emergency_resp:
#         emergency_resp["duration"] = duration
#         emergency_resp["severity"] = severity
#         return emergency_resp

#     # Step 2: Try LLM if configured
#     api_key, api_url, model = get_llm_config()
#     if api_key:
#         try:
#             lang_names = {"en": "English", "hi": "Hindi (हिंदी)", "te": "Telugu (తెలుగు)"}
#             target_lang_name = lang_names.get(valid_lang, "English")

#             context_parts = [f"Symptoms: {clean_symptoms}"]
#             if duration:
#                 context_parts.append(f"Duration: {duration}")
#             if severity:
#                 context_parts.append(f"Severity: {severity}")
#             full_user_text = "; ".join(context_parts)

#             user_prompt = f"Target language: {target_lang_name} (code: {valid_lang}).\nUser Health Concern: \"{full_user_text}\"\nProvide structured non-diagnostic symptom guidance in {target_lang_name}."

#             headers = {
#                 "Authorization": f"Bearer {api_key}",
#                 "Content-Type": "application/json"
#             }
#             payload = {
#                 "model": model,
#                 "messages": [
#                     {"role": "system", "content": TRIAGE_SYSTEM_PROMPT},
#                     {"role": "user", "content": user_prompt}
#                 ],
#                 "temperature": 0.3,
#                 "response_format": {"type": "json_object"}
#             }

#             resp = requests.post(api_url, headers=headers, json=payload, timeout=12)
#             resp.raise_for_status()
#             parsed = parse_llm_content(resp.json()["choices"][0]["message"]["content"])

#             return {
#                 "concern_summary": parsed["concern_summary"],
#                 "possible_explanations": parsed["possible_explanations"],
#                 "home_care": parsed["home_care"],
#                 "when_to_see_doctor": parsed["when_to_see_doctor"],
#                 "warning_signs": parsed["warning_signs"],
#                 "about_medicines": parsed["about_medicines"],
#                 "language": valid_lang,
#                 "source": "llm",
#                 "is_emergency": False,
#                 "duration": duration,
#                 "severity": severity
#             }
#         except Exception as e:
#             logger.warning("Triage LLM request failed (%s). Switching to educational fallback.", type(e).__name__)

#     # Step 3: Local rule-based educational guidance
#     base_guidance = get_educational_guidance(clean_symptoms, valid_lang)
    
#     # Enrich summary with duration and severity if provided
#     extra_details = []
#     if duration:
#         extra_details.append(f"Duration: {duration}")
#     if severity:
#         extra_details.append(f"Severity: {severity}")
    
#     summary = base_guidance["concern_summary"]
#     if extra_details:
#         summary += f" ({', '.join(extra_details)})"

#     when_doctor = list(base_guidance["when_to_see_doctor"])
#     if severity and severity.lower() in ["severe", "तीव्र", "తీవ్రమైన"]:
#         if valid_lang == "te":
#             when_doctor.insert(0, "తీవ్రమైన సమస్యగా పేర్కొన్నారు కాబట్టి ఆలస్యం చేయకుండా వెంటనే వైద్యుడిని సంప్రదించండి.")
#         elif valid_lang == "hi":
#             when_doctor.insert(0, "लक्षणों की गंभीरता को देखते हुए तुरंत योग्य चिकित्सक से परामर्श लें।")
#         else:
#             when_doctor.insert(0, "Because you rated this concern as Severe, prompt clinical assessment at a hospital or PHC is strongly advised.")

#     return {
#         "concern_summary": summary,
#         "possible_explanations": base_guidance["possible_explanations"],
#         "home_care": base_guidance["home_care"],
#         "when_to_see_doctor": when_doctor,
#         "warning_signs": base_guidance["warning_signs"],
#         "about_medicines": base_guidance["about_medicines"],
#         "language": valid_lang,
#         "source": base_guidance["source"],
#         "is_emergency": False,
#         "duration": duration,
#         "severity": severity
#     }
"""
Rural Health Assistant - Symptom Guidance & Triage Service
Provides structured, non-diagnostic guidance considering symptoms, duration,
severity, and patient age while prioritizing emergency safety.
"""

import logging
import re
from typing import Dict, Any, Optional
import requests

from services.emergency_detector import check_emergency_symptoms
from services.health_guidance import get_educational_guidance
from services.chatbot import get_llm_config
from services.llm_responses import parse_llm_content

logger = logging.getLogger("rural_health_assistant.triage")

TRIAGE_SYSTEM_PROMPT = """You are Rural Health Assistant, providing educational symptom guidance for community members.
Important rules:
1. You are NOT a doctor and must NEVER give a definitive diagnosis.
2. Label explanations as general possibilities only.
3. NEVER prescribe medications, dosages, or drug brands.
4. Provide safe, low-risk home self-care measures tailored to the patient's reported age group (pediatric, adult, or elderly).
5. Highlight warning signs and clear indicators for when to see a doctor.
6. Strictly do not provide pregnancy or breastfeeding content.
7. You MUST respond in the requested language: English ('en'), Hindi ('hi'), or Telugu ('te').
8. Respond with ONLY valid JSON with the exact keys:
{
  "concern_summary": "Simple summary of user symptoms, age, duration, and severity",
  "possible_explanations": ["Possibility 1", "Possibility 2"],
  "home_care": ["Safe home care step 1", "Safe home care step 2"],
  "when_to_see_doctor": ["When to consult doctor indicator 1", "When to consult doctor indicator 2"],
  "warning_signs": ["Warning sign 1", "Warning sign 2"],
  "about_medicines": "Clear statement that prescription medications require a licensed clinician"
}
"""

def _is_pediatric(age_str: Optional[str]) -> bool:
    if not age_str:
        return False
    low = age_str.lower()
    if any(w in low for w in ["child", "infant", "baby", "kid", "months", "month", "साल", "वर्ष", "बच्चा", "పిల్ల"]):
        return True
    match = re.search(r'\b(\d{1,2})\b', age_str)
    if match:
        try:
            return int(match.group(1)) <= 12
        except ValueError:
            pass
    return False

def _is_elderly(age_str: Optional[str]) -> bool:
    if not age_str:
        return False
    low = age_str.lower()
    if any(w in low for w in ["senior", "elderly", "old", "बुजुर्ग", "వృద్ధు"]):
        return True
    match = re.search(r'\b(\d{2})\b', age_str)
    if match:
        try:
            return int(match.group(1)) >= 60
        except ValueError:
            pass
    return False

def process_triage(
    symptoms: str,
    duration: Optional[str] = None,
    severity: Optional[str] = None,
    age: Optional[str] = None,
    language: str = "en"
) -> Dict[str, Any]:
    clean_symptoms = symptoms.strip()
    valid_lang = language.lower() if language.lower() in ["en", "hi", "te"] else "en"

    # Step 1: Priority check for obvious emergency warning signs
    is_emergency, emergency_resp = check_emergency_symptoms(clean_symptoms, valid_lang)
    if is_emergency and emergency_resp:
        emergency_resp["duration"] = duration
        emergency_resp["severity"] = severity
        emergency_resp["age"] = age
        return emergency_resp

    # Step 2: Try LLM if configured
    api_key, api_url, model = get_llm_config()
    if api_key:
        try:
            lang_names = {"en": "English", "hi": "Hindi (हिंदी)", "te": "Telugu (తెలుగు)"}
            target_lang_name = lang_names.get(valid_lang, "English")

            context_parts = [f"Symptoms: {clean_symptoms}"]
            if age:
                context_parts.append(f"Patient Age: {age}")
            if duration:
                context_parts.append(f"Duration: {duration}")
            if severity:
                context_parts.append(f"Severity: {severity}")
            full_user_text = "; ".join(context_parts)

            user_prompt = f"Target language: {target_lang_name} (code: {valid_lang}).\nUser Health Concern: \"{full_user_text}\"\nProvide structured age-appropriate symptom guidance in {target_lang_name}."

            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": model,
                "messages": [
                    {"role": "system", "content": TRIAGE_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": 0.3,
                "response_format": {"type": "json_object"}
            }

            resp = requests.post(api_url, headers=headers, json=payload, timeout=12)
            resp.raise_for_status()
            parsed = parse_llm_content(resp.json()["choices"][0]["message"]["content"])

            return {
                "concern_summary": parsed["concern_summary"],
                "possible_explanations": parsed["possible_explanations"],
                "home_care": parsed["home_care"],
                "when_to_see_doctor": parsed["when_to_see_doctor"],
                "warning_signs": parsed["warning_signs"],
                "about_medicines": parsed["about_medicines"],
                "language": valid_lang,
                "source": "llm",
                "is_emergency": False,
                "duration": duration,
                "severity": severity,
                "age": age
            }
        except Exception as e:
            logger.warning("Triage LLM request failed (%s). Switching to educational fallback.", type(e).__name__)

    # Step 3: Local rule-based educational guidance
    base_guidance = get_educational_guidance(clean_symptoms, valid_lang)
    
    extra_details = []
    if age:
        extra_details.append(f"Age: {age}")
    if duration:
        extra_details.append(f"Duration: {duration}")
    if severity:
        extra_details.append(f"Severity: {severity}")
    
    summary = base_guidance["concern_summary"]
    if extra_details:
        summary += f" ({', '.join(extra_details)})"

    home_care = list(base_guidance["home_care"])
    when_doctor = list(base_guidance["when_to_see_doctor"])

    # Age-specific guidance adjustments
    if _is_pediatric(age):
        if valid_lang == "te":
            home_care.insert(0, "చిన్నపిల్లలలో డీహైడ్రేషన్ త్వరగా వచ్చే అవకాశం ఉన్నందున కొద్దికొద్దిగా ద్రవాహారం (ఓఆర్ఎస్, తల్లిపాలు/మంచినీరు) తరచుగా ఇవ్వండి.")
            when_doctor.insert(0, "చిన్నపిల్లలు ఆహారం లేదా నీరు తీసుకోకపోతే, నిద్రమత్తుగా ఉంటే వెంటనే పీడియాట్రిషియన్ లేదా సమీప PHCకి తీసుకెళ్లండి.")
        elif valid_lang == "hi":
            home_care.insert(0, "छोटे बच्चों में पानी की कमी (डिहाइड्रेशन) जल्दी होती है, इसलिए थोड़ी-थोड़ी देर में ओआरएस या पानी देते रहें।")
            when_doctor.insert(0, "यदि बच्चा तरल पदार्थ न ले, बहुत सुस्त रहे या पेशाब कम करे, तो तुरंत नजदीकी डॉक्टर को दिखाएं।")
        else:
            home_care.insert(0, "In young children, prioritize frequent small sips of ORS or clean fluids to prevent rapid dehydration.")
            when_doctor.insert(0, "Young children showing high lethargy, sunken eyes, or refusal to drink fluids require immediate clinic evaluation.")
    elif _is_elderly(age):
        if valid_lang == "te":
            home_care.insert(0, "వృద్ధులలో తలతిరగడం మరియు బలహీనతపై శ్రద్ధ వహించండి. సమతుల్య ద్రవాహారం మరియు పౌష్టికాహారం అందించండి.")
            when_doctor.insert(0, "వృద్ధులలో ఆకస్మిక గందరగోళం, తూలడం లేదా విపరీతమైన నీరసం ఉంటే వెంటనే వైద్యుడిని సంప్రదించండి.")
        elif valid_lang == "hi":
            home_care.insert(0, "बुजुर्ग मरीजों में कमजोरी और चक्कर आने के खतरे को देखते हुए पर्याप्त आराम और तरल पदार्थ दें।")
            when_doctor.insert(0, "बुजुर्गों में अचानक भ्रम, चलने में लड़खड़ाहट या अत्यधिक सुस्ती दिखने पर तुरंत अस्पताल ले जाएं।")
        else:
            home_care.insert(0, "For elderly individuals, monitor hydration gently and support mobility to prevent fall hazards.")
            when_doctor.insert(0, "Elderly patients with sudden confusion, extreme weakness, or dizziness should be evaluated by a physician promptly.")

    if severity and severity.lower() in ["severe", "तीव्र", "తీవ్రమైన"]:
        if valid_lang == "te":
            when_doctor.insert(0, "తీవ్రమైన సమస్యగా పేర్కొన్నారు కాబట్టి ఆలస్యం చేయకుండా వెంటనే వైద్యుడిని సంప్రదించండి.")
        elif valid_lang == "hi":
            when_doctor.insert(0, "लक्षणों की गंभीरता को देखते हुए तुरंत योग्य चिकित्सक से परामर्श लें।")
        else:
            when_doctor.insert(0, "Because you rated this concern as Severe, prompt clinical assessment at a hospital or PHC is strongly advised.")

    return {
        "concern_summary": summary,
        "possible_explanations": base_guidance["possible_explanations"],
        "home_care": home_care,
        "when_to_see_doctor": when_doctor,
        "warning_signs": base_guidance["warning_signs"],
        "about_medicines": base_guidance["about_medicines"],
        "language": valid_lang,
        "source": base_guidance["source"],
        "is_emergency": False,
        "duration": duration,
        "severity": severity,
        "age": age
    }