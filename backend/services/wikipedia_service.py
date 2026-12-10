"""
Rural Health Assistant - Wikipedia Medical & Health Knowledge Service
Provides real-time educational health summaries from Wikipedia for queries
that extend beyond the pre-configured local topics, without requiring an LLM API key.
"""

import re
import logging
from typing import Dict, Any, Optional, List
import requests

logger = logging.getLogger("rural_health_assistant.wikipedia")

# Wikipedia requires an identifiable User-Agent in requests
WIKI_HEADERS = {
    "User-Agent": "RuralHealthAssistant/1.0 (Educational College Project; Healthcare Information Tool)"
}

STOP_WORDS = {
    "i", "have", "am", "feel", "feeling", "got", "my", "me", "a", "an", "the", "and", "or",
    "is", "are", "very", "much", "lot", "bad", "terrible", "little", "mild", "severe", "pain",
    "hurts", "hurting", "problem", "issue", "suffering", "from", "since", "days", "hours",
    "मुझे", "है", "हो", "रहा", "रही", "दर्द", "बहुत", "से", "में", "का", "की", "के",
    "నాకు", "ఉంది", "గా", "నొప్పి", "చాలా", "నుండి", "రోజులు", "సమస్య"
}

def clean_search_term(text: str) -> str:
    """Extracts core health keyword or symptom noun from user input."""
    words = re.findall(r"[\w]+", text.lower())
    meaningful = [w for w in words if w not in STOP_WORDS and len(w) > 2]
    if meaningful:
        return " ".join(meaningful[:3])
    return text.strip()

def fetch_wikipedia_summary(search_term: str, lang: str = "en") -> Optional[Dict[str, str]]:
    """
    Searches Wikipedia for the health term and retrieves the page summary.
    Attempts language-specific Wikipedia first, falling back to English.
    """
    subdomains = [lang] if lang in ["hi", "te"] else []
    if "en" not in subdomains:
        subdomains.append("en")

    cleaned_term = clean_search_term(search_term)
    if not cleaned_term:
        return None

    for sub in subdomains:
        try:
            # 1. Search for top matching article
            search_url = f"https://{sub}.wikipedia.org/w/api.php"
            params = {
                "action": "query",
                "list": "search",
                "srsearch": f"{cleaned_term} health OR disease OR symptom OR medicine",
                "format": "json",
                "srlimit": 3,
                "utf8": 1
            }
            resp = requests.get(search_url, params=params, headers=WIKI_HEADERS, timeout=4)
            if resp.status_code != 200:
                continue

            results = resp.json().get("query", {}).get("search", [])
            if not results:
                # Try simple search without extra health qualifiers
                params["srsearch"] = cleaned_term
                resp2 = requests.get(search_url, params=params, headers=WIKI_HEADERS, timeout=4)
                if resp2.status_code == 200:
                    results = resp2.json().get("query", {}).get("search", [])

            if not results:
                continue

            top_title = results[0]["title"]

            # 2. Fetch page summary extract via Wikipedia REST API
            summary_url = f"https://{sub}.wikipedia.org/api/rest_v1/page/summary/{requests.utils.quote(top_title)}"
            sum_resp = requests.get(summary_url, headers=WIKI_HEADERS, timeout=4)
            if sum_resp.status_code == 200:
                s_data = sum_resp.json()
                extract = s_data.get("extract", "").strip()
                if extract and len(extract) > 40:
                    return {
                        "title": s_data.get("title", top_title),
                        "description": s_data.get("description", ""),
                        "extract": extract,
                        "lang": sub
                    }
        except Exception as e:
            logger.debug(f"Wikipedia lookup error for {sub}: {e}")
            continue

    return None

def build_wikipedia_guidance(query: str, language: str = "en") -> Optional[Dict[str, Any]]:
    """
    Constructs a structured non-diagnostic educational response from Wikipedia health facts.
    """
    wiki_data = fetch_wikipedia_summary(query, language)
    if not wiki_data:
        return None

    title = wiki_data["title"]
    description = wiki_data.get("description") or ""
    extract = wiki_data["extract"]

    # Break extract into clean sentences for display
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", extract) if len(s.strip()) > 15]
    summary_sentence = sentences[0] if sentences else extract[:200]
    detail_sentences = sentences[1:4] if len(sentences) > 1 else [description or extract[:150]]

    if language == "hi":
        return {
            "concern_summary": f"{title} के संबंध में स्वास्थ्य जानकारी: {summary_sentence}",
            "possible_explanations": detail_sentences if detail_sentences else [f"{title} एक चिकित्सीय विषय है।"],
            "common_symptoms": [
                f"{title} से संबंधित शारीरिक असुविधा या लक्षण",
                "प्रभावित अंग या क्षेत्र में संवेदनशीलता या दर्द",
                "दैनिक गतिविधियों में असुविधा"
            ],
            "home_care": [
                "पर्याप्त मात्रा में स्वच्छ जल और तरल पदार्थ पिएं",
                "पर्याप्त शारीरिक विश्राम करें और प्रभावित हिस्से पर दबाव न डालें",
                "हल्का, सुपाच्य और पौष्टिक भोजन ग्रहण करें",
                "स्वच्छता बनाए रखें और धूम्रपान व अस्वच्छ चीजों से बचें"
            ],
            "when_to_see_doctor": [
                f"यदि {title} के लक्षण 2 से 3 दिनों में ठीक न हों या बढ़ रहे हों",
                "अत्यधिक दर्द, तेज बुखार या लगातार सूजन होने पर",
                "सटीक जांच और उपचार के लिए नजदीकी प्राथमिक स्वास्थ्य केंद्र (PHC) जाएं"
            ],
            "warning_signs": [
                "अचानक असहनीय दर्द, सांस फूलना, बेहोशी या रक्तस्राव होने पर तुरंत 108/112 पर संपर्क करें।"
            ],
            "about_medicines": "दवाओं और उपचार के लिए डॉक्टर या स्वास्थ्य विशेषज्ञ का परामर्श अनिवार्य है। बिना सलाह कोई दवा न लें।",
            "language": "hi",
            "source": "wikipedia_health",
            "is_emergency": False,
            "follow_up_question": f"क्या आपको {title} के संबंध में कोई अन्य लक्षण या बुखार भी महसूस हो रहा है?"
        }
    elif language == "te":
        return {
            "concern_summary": f"{title} గురించి విద్యా సమాచారం: {summary_sentence}",
            "possible_explanations": detail_sentences if detail_sentences else [f"{title} ఒక ఆరోగ్య సంబంధిత అంశం."],
            "common_symptoms": [
                f"{title} సంబంధిత శారీరక అసౌకర్యం లేదా లక్షణాలు",
                "ప్రభావిత భాగంలో నొప్పి లేదా వాపు",
                "సాధారణ పనులలో ఇబ్బంది"
            ],
            "home_care": [
                "తగినంత స్వచ్ఛమైన మంచినీరు మరియు ద్రవాహారం తీసుకోండి",
                "శరీరానికి సరైన విశ్రాంతిని ఇవ్వండి",
                "తేలికగా జీర్ణమయ్యే బలవర్థకమైన ఆహారం తీసుకోండి",
                "పరిశుభ్రతను పాటించండి మరియు గాయాలు లేదా నొప్పులను రుద్దవద్దు"
            ],
            "when_to_see_doctor": [
                f"{title} లక్షణాలు 2-3 రోజుల్లో తగ్గకపోతే లేదా తీవ్రమైతే",
                "తీవ్ర జ్వరం, అధిక నొప్పి లేదా నిరంతర అసౌకర్యం ఉంటే",
                "ఖచ్చితమైన నిర్ధారణ మరియు చికిత్స కోసం సమీప ప్రాథమిక ఆరోగ్య కేంద్రాన్ని (PHC) సంప్రదించండి"
            ],
            "warning_signs": [
                "ఆకస్మిక తీవ్రమైన నొప్పి, శ్వాస ఆడకపోవడం లేదా స్పృహ కోల్పోవడం జరిగితే వెంటనే 108/112కి కాల్ చేయండి."
            ],
            "about_medicines": "మందుల ఎంపిక మరియు మోతాదులకు అర్హత కలిగిన వైద్యుల సంప్రదింపులు తప్పనిసరి. సొంతంగా మందులు వాడవద్దు.",
            "language": "te",
            "source": "wikipedia_health",
            "is_emergency": False,
            "follow_up_question": f"మీకు {title}తో పాటు జ్వరం లేదా ఇతర ఇబ్బందులు ఏమైనా ఉన్నాయా?"
        }
    else:
        return {
            "concern_summary": f"Health information regarding {title}: {summary_sentence}",
            "possible_explanations": detail_sentences if detail_sentences else [f"Medical and general encyclopedic overview of {title}."],
            "common_symptoms": [
                f"Discomfort or functional changes associated with {title}",
                "Mild tenderness, fatigue, or localized soreness",
                "Temporary changes in daily energy or appetite"
            ],
            "home_care": [
                "Maintain adequate hydration with clean drinking water or warm broths",
                "Allow the body adequate physical rest in a comfortable environment",
                "Eat light, easily digestible, and balanced meals",
                "Practice good personal hygiene and avoid aggravating physical strain"
            ],
            "when_to_see_doctor": [
                f"If your symptoms related to {title} persist beyond 2-3 days or worsen",
                "If accompanied by high fever, severe swelling, or escalating pain",
                "Consult a licensed clinician or your nearest Primary Health Centre (PHC) for a physical exam"
            ],
            "warning_signs": [
                "Severe sudden onset of pain, shortness of breath, heavy bleeding, or loss of consciousness require immediate emergency care (Call 108 / 112)."
            ],
            "about_medicines": "All medications, diagnostic laboratory tests, and clinical treatments require evaluation by a qualified medical professional.",
            "language": "en",
            "source": "wikipedia_health",
            "is_emergency": False,
            "follow_up_question": f"How long have you noticed symptoms related to {title}, and are there any other accompanying issues?"
        }
