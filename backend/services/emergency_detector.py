"""
Rural Health Assistant - Emergency Warning Sign Detector
Identifies critical medical red flags before standard symptom or LLM responses.
Supports English, Hindi, and Telugu emergency phrases.
"""

import re
from typing import Tuple, Optional

EMERGENCY_KEYWORDS = [
    # Severe chest pain / Heart attack signs
    "chest pain", "heart attack", "crushing pain in chest", "chest pressure",
    "सीने में दर्द", "छाती में दर्द", "दिल का दौरा", "हार्ट अटैक",
    "ఛాతీ నొప్పి", "గుండె నొప్పి", "ఛాతీలో నొప్పి", "గుండెపోటు",

    # Severe difficulty breathing
    "cannot breathe", "can't breathe", "struggling to breathe", "severe difficulty breathing", "shortness of breath gasping", "choking",
    "सांस नहीं आ रही", "सांस लेने में बहुत तकलीफ", "दम घुट रहा",
    "శ్వాస ఆడటం లేదు", "శ్వాస తీసుకోవడంలో తీవ్ర ఇబ్బంది",

    # Loss of consciousness / Unresponsiveness
    "unconscious", "passed out", "fainted unable to wake", "seizure continuous", "convulsions",
    "बेहोश", "होश नहीं", "दौरा पड़ना", "मूर्छित",
    "స్పృహ తప్పి", "స్పృహ లేదు", "మూర్ఛ", "కళ్ళు తిరిగి పడిపోయాడు",

    # Stroke warning signs (FAST: Face, Arms, Speech, Time)
    "facial drooping", "face drooping", "sudden paralysis", "slurred speech", "stroke",
    "लकवा", "चेहरा टेढ़ा", "बोलने में असमर्थ", "पक्षाघात",
    "ముఖం వంకర", "పక్షవాతం", "మాట స్పష్టంగా రావడం లేదు", "స్ట్రోక్",

    # Severe uncontrolled bleeding
    "severe bleeding", "uncontrolled bleeding", "coughing large blood", "vomiting blood",
    "बहुत ज्यादा खून बह रहा", "खून की उल्टी", "अत्यधिक रक्तस्राव",
    "రక్తం ఆగకుండా కారుతోంది", "రక్తపు వాంతులు", "తీవ్ర రక్తస్రావం",

    # Poisoning / Snakebite
    "snake bite", "snakebite", "swallowed poison", "poisoning",
    "सांप ने काटा", "सर्पदंश", "जहर खा लिया",
    "పాము కాటు", "విషం తాగారు", "పాము కుట్టింది"
]

def check_emergency_symptoms(message: str, language: str = "en") -> Tuple[bool, Optional[dict]]:
    """
    Scans the user's message for obvious life-threatening emergency warning signs.
    Uses word boundaries for English phrases to avoid false substring triggers.
    Returns (is_emergency: bool, emergency_response: dict or None).
    """
    clean_message = message.lower().strip()
    
    matched = False
    for kw in EMERGENCY_KEYWORDS:
        kw_clean = kw.lower().strip()
        if re.match(r'^[a-zA-Z\s\']+$', kw_clean):
            pattern = r'\b' + re.escape(kw_clean) + r'\b'
            matched = re.search(pattern, clean_message)
            if matched:
                before = clean_message[max(0, matched.start() - 24):matched.start()]
                after = clean_message[matched.end():matched.end() + 18]
                if re.search(r"\b(no|not|without|never|don't|dont|doesn't|doesnt|denies?)(?:\s+(?:have|having|experience|experiencing))?\s+(?:any\s+)?$", before) or re.match(r"\s*(?:isn't|isnt|wasn't|wasnt|not|absent)\b", after):
                    continue
                matched = True
                break
        else:
            if kw_clean in clean_message:
                matched = True
                break
            
    if not matched:
        return False, None

    # Construct multilingual emergency response
    if language == "te":
        return True, {
            "concern_summary": "తీవ్రమైన అత్యవసర వైద్య పరిస్థితి సంకేతాలు గుర్తించబడ్డాయి.",
            "possible_explanations": [
                "మీరు వివరించిన లక్షణాలు తక్షణ వైద్య సహాయం అవసరమయ్యే అత్యవసర పరిస్థితిని సూచించవచ్చు."
            ],
            "common_symptoms": [
                "ఛాతీలో తీవ్ర నొప్పి, శ్వాసకోశ ఇబ్బంది, స్పృహ కోల్పోవడం లేదా ఆకస్మిక పక్షవాతం అత్యవసర సంకేతాలు."
            ],
            "home_care": [
                "గృహ నివారణలను ప్రయత్నించవద్దు లేదా సమయాన్ని వృథా చేయవద్దు.",
                "రోగిని సౌకర్యవంతంగా కూర్చోబెట్టండి లేదా పడుకోబెట్టండి.",
                "రోగి స్పృహలో ఉంటే గాలి బాగా ఆడే ప్రదేశంలో ఉంచండి."
            ],
            "when_to_see_doctor": [
                "వెంటనే 108 లేదా సమీప అత్యవసర అంబులెన్స్ సేవలకు కాల్ చేయండి.",
                "ఆలస్యం చేయకుండా రోగిని సమీప ఆసుపత్రి ఎమర్జెన్సీ వార్డుకు తీసుకెళ్లండి."
            ],
            "warning_signs": [
                "అత్యవసర హెచ్చరిక: ఇది ప్రాణాంతక పరిస్థితి కావచ్చు. చాట్‌బాట్ సలహాల కోసం వేచి ఉండకండి, వెంటనే ఆసుపత్రికి వెళ్లండి."
            ],
            "about_medicines": "వైద్యుల సమక్షం లేకుండా ఎటువంటి మందులు లేదా ఆహారం రోగికి తినిపించవద్దు.",
            "language": "te",
            "source": "emergency_rule",
            "is_emergency": True,
            "follow_up_question": "మీరు ఇప్పటికే అంబులెన్స్ లేదా వైద్యుడిని సంప్రదించారా?"
        }
    elif language == "hi":
        return True, {
            "concern_summary": "गंभीर आपातकालीन चिकित्सा संकेत पहचाने गए हैं।",
            "possible_explanations": [
                "आपके द्वारा बताए गए लक्षण किसी गंभीर चिकित्सीय आपातकाल का संकेत हो सकते हैं जिसमें तत्काल डॉक्टर की आवश्यकता होती है।"
            ],
            "common_symptoms": [
                "सीने में तेज दर्द, सांस लेने में असमर्थता, अचानक बेहोशी, चेहरे का टेढ़ापन या अत्यधिक रक्तस्राव जीवन के लिए खतरे का संकेत हैं।"
            ],
            "home_care": [
                "किसी भी घरेलू नुस्खे में समय नष्ट न करें।",
                "रोगी को शांत और आरामदायक स्थिति में रखें।",
                "रोगी के आसपास ताजी हवा आने दें और भीड़ न लगाएं।"
            ],
            "when_to_see_doctor": [
                "तुरंत 108 या स्थानीय आपातकालीन एम्बुलेंस को कॉल करें।",
                "बिना किसी देरी के तुरंत नजदीकी अस्पताल के इमरजेंसी वार्ड पहुंचें।"
            ],
            "warning_signs": [
                "अति आवश्यक चेतावनी: यह एक जानलेवा स्थिति हो सकती है। ऑनलाइन चैटबॉट सलाह पर निर्भर न रहें और तुरंत अस्पताल जाएं।"
            ],
            "about_medicines": "डॉक्टर की सलाह के बिना मरीज को कोई भी दवा या पानी न पिलाएं।",
            "language": "hi",
            "source": "emergency_rule",
            "is_emergency": True,
            "follow_up_question": "क्या आपने एम्बुलेंस या डॉक्टर से संपर्क किया है?"
        }
    else:
        return True, {
            "concern_summary": "Critical medical emergency warning signs detected.",
            "possible_explanations": [
                "The symptoms described may represent an acute medical emergency that requires immediate clinical intervention."
            ],
            "common_symptoms": [
                "Severe chest pressure, acute difficulty breathing, sudden weakness/paralysis, loss of consciousness, or uncontrolled bleeding are time-critical medical emergencies."
            ],
            "home_care": [
                "Do NOT attempt home remedies or wait for symptoms to improve.",
                "Keep the person in a safe, seated, or reclining position with fresh air.",
                "Do not leave the person alone if possible."
            ],
            "when_to_see_doctor": [
                "Immediately call 108, 112, or your local emergency ambulance service.",
                "Proceed without delay to the nearest emergency department or Primary Health Centre (PHC)."
            ],
            "warning_signs": [
                "CRITICAL WARNING: This may be life-threatening. Do not rely on web assistants or delay urgent hospital care."
            ],
            "about_medicines": "Do not administer food, water, or unprescribed pills until assessed by emergency medical personnel.",
            "language": "en",
            "source": "emergency_rule",
            "is_emergency": True,
            "follow_up_question": "Have you called for an ambulance or alerted someone nearby to help you reach a hospital?"
        }
