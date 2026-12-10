"""
Rural Health Assistant - Multilingual Educational Fallback Service
Provides verified, rule-based, non-diagnostic educational health information
in English (en), Hindi (hi), and Telugu (te) without requiring an external AI API.
Strictly contains NO pregnancy or breastfeeding content.
"""

import re
from typing import Dict, Any, List, Optional

# Keyword maps for detecting topics across English, Hindi, and Telugu
TOPIC_KEYWORDS = {
    "headache": [
        "headache", "head ache", "head pain", "migraine", "temple pain", "throbbing head",
        "सिरदर्द", "सर दर्द", "सिर में दर्द", "आधा सीसी",
        "తలనొప్పి", "తల నొప్పి", "తల పోటు"
    ],
    "fever": [
        "fever", "high temperature", "high temp", "chills", "shivering", "warm body", "pyrexia",
        "बुखार", "ताप", "गर्माहट", "कंपकंपी", "ज्वर",
        "జ్వరం", "వేడి", "వణుకు", "జ్వరంగా ఉంది"
    ],
    "cough": [
        "cough", "coughing", "runny nose", "sore throat", "sneezing", "congestion", "phlegm", "bronchitis",
        "खांसी", "जुकाम", "सर्दी", "गले में खराश", "बलगम", "छींक",
        "దగ్గు", "జలుబు", "గొంతు నొప్పి", "తుమ్ములు", "కఫం"
    ],
    "dehydration": [
        "dehydration", "thirsty", "dry mouth", "dark urine", "sunstroke", "heat stroke", "loose motions", "diarrhea", "vomiting water",
        "पानी की कमी", "निर्जलीकरण", "प्यास", "लू", "दस्त",
        "డీహైడ్రేషన్", "దాహం", "ఎండదెబ్బ", "విరేచనాలు", "నీళ్ల విరేచనాలు"
    ],
    "anemia": [
        "anemia", "pale skin", "low hemoglobin", "iron deficiency", "pale eyelids",
        "खून की कमी", "एनीमिया", "पीलापन", "हीमोग्लोबिन",
        "రక్తహీనత", "రక్తం తక్కువ", "తెల్లబారడం", "హిమోగ్లోబిన్"
    ],
    "stomach": [
        "stomach ache", "stomach pain", "stomach hurts", "tummy", "abdomen", "acidity", "gas", "indigestion", "bloating", "heartburn", "constipation", "digestive",
        "पेट दर्द", "एसिडिटी", "गैस", "अपच", "कब्ज", "पेट में जलन",
        "కడుపు నొప్పి", "కడుపు ఉబ్బరం", "గ్యాస్", "అసిడిటీ", "అజీర్ణం", "మలబద్ధకం"
    ],
    "diabetes": [
        "diabetes", "blood sugar", "high sugar", "frequent urination", "glucose",
        "शुगर", "डायबिटीज", "मधुमेह", "ब्लड शुगर",
        "షుగర్", "డయాబెటిస్", "మధుమేహం"
    ],
    "hypertension": [
        "blood pressure", "hypertension", "high bp",
        "हाई बीपी", "रक्तचाप", "ब्लड प्रेशर",
        "రక్తపోటు", "బీపీ", "హై బీపీ"
    ],
    "hygiene": [
        "hygiene", "cleanliness", "handwash", "sanitation", "wash hands",
        "स्वच्छता", "सफाई", "हाथ धोना", "साबुन",
        "పరిశుభ్రత", "చేతులు కడుక్కోవడం", "సబ్బు", "స్నానం"
    ],
    "skin": [
        "skin", "rash", "itching", "itchy", "ringworm", "eczema", "prickly heat", "boils", "skin allergy",
        "त्वचा", "चकत्ते", "खुजली", "दाद", "खाज", "घमौरी",
        "చర్మం", "దద్దుర్లు", "దురద", "తామర", "చెమటకాయలు"
    ],
    "water": [
        "clean water", "drinking water", "boil water", "safe water", "water contamination", "cholera", "typhoid",
        "पीने का पानी", "स्वच्छ पानी", "उबला पानी",
        "తాగునీరు", "మంచినీరు", "కాచిన నీరు"
    ],
    "nutrition": [
        "nutrition", "balanced diet", "healthy food", "healthy eating", "pulses", "millets", "vitamins",
        "संतुलित आहार", "पोषण", "पौष्टिक भोजन", "हरी सब्जियां",
        "సమతుల్య ఆహారం", "పోషకాహారం", "పౌష్టికాహారం", "ఆకుకూరలు"
    ],
    "sleep": [
        "insomnia", "cannot sleep", "sleeplessness", "trouble sleeping",
        "नींद न आना", "अनिद्रा", "नींद की समस्या",
        "నిద్రలేమి", "నిద్ర పట్టడం లేదు"
    ],
    "wellness": [
        "weakness", "tired", "fatigue", "lethargy", "general wellness",
        "कमजोरी", "थकान", "सुस्ती", "तंदुरुस्ती",
        "నీరసం", "అలసట", "శక్తి లేకపోవడం"
    ]
}

# Verified non-diagnostic educational responses strictly excluding pregnancy and lactation
KNOWLEDGE_BASE: Dict[str, Dict[str, Dict[str, Any]]] = {
    "headache": {
        "en": {
            "concern_summary": "Reported experiencing a headache or head discomfort.",
            "possible_explanations": [
                "Tension headache related to mental stress or eye strain",
                "Mild dehydration or inadequate water intake",
                "Lack of adequate sleep, fatigue, or skipping regular meals",
                "Prolonged exposure to hot midday sun"
            ],
            "common_symptoms": [
                "Dull, steady ache across forehead, temples, or back of neck",
                "Mild sensitivity to bright glare or noisy surroundings",
                "Tightness in shoulder and neck muscles"
            ],
            "home_care": [
                "Drink 2-3 glasses of clean drinking water in steady sips",
                "Rest in a quiet, cool, and dimly lit room for at least 30 minutes",
                "Gently massage the back of the neck and temples",
                "Apply a clean cloth soaked in cool water across your forehead",
                "Avoid mobile and television screens until the headache subsides"
            ],
            "when_to_see_doctor": [
                "Sudden, extremely severe 'thunderclap' headache",
                "Headache accompanied by stiff neck, high fever, or vomiting",
                "Headache after an injury to the head",
                "Associated with numbness, blurred vision, or speech difficulty"
            ],
            "warning_signs": [
                "Severe sudden onset, confusion, loss of balance, or loss of consciousness."
            ],
            "about_medicines": "Pain relief medications should only be taken after speaking to a healthcare professional, especially if headaches are frequent. Dosage and medications cannot be prescribed by this assistant.",
            "follow_up_question": "How long have you had this headache, and is it accompanied by any fever or neck stiffness?"
        },
        "hi": {
            "concern_summary": "सिरदर्द या सिर में भारीपन की शिकायत दर्ज की गई है।",
            "possible_explanations": [
                "मानसिक तनाव, चिंता या आंखों पर अत्यधिक जोर",
                "शरीर में पानी की कमी (डिहाइड्रेशन)",
                "नींद की कमी, अधिक थकान या समय पर भोजन न करना",
                "तेज धूप या गर्मी में देर तक रहना"
            ],
            "common_symptoms": [
                "माथे, कनपटी या गर्दन के पीछे लगातार हल्का या मध्यम दर्द",
                "तेज रोशनी या आवाज से थोड़ी परेशानी",
                "गर्दन की मांसपेशियों में खिंचाव"
            ],
            "home_care": [
                "तुरंत 2 से 3 गिलास साफ पानी पिएं",
                "किसी शांत, ठंडे और मंद रोशनी वाले कमरे में 30 मिनट विश्राम करें",
                "माथे पर ठंडे पानी की पट्टी रखें",
                "स्क्रीन (मोबाइल या टीवी) देखने से बचें",
                "समय पर हल्का और पौष्टिक भोजन लें"
            ],
            "when_to_see_doctor": [
                "अचानक बहुत तेज या असहनीय सिरदर्द होना",
                "सिरदर्द के साथ तेज बुखार, गर्दन में अकड़न या उल्टी होना",
                "सिर पर चोट लगने के बाद दर्द शुरू होना",
                "बोलने में परेशानी या आंखों से धुंधला दिखना"
            ],
            "warning_signs": [
                "अचानक असहनीय दर्द, बेहोशी या शरीर के किसी हिस्से में कमजोरी।"
            ],
            "about_medicines": "बिना डॉक्टर की सलाह के बार-बार दर्दनिवारक दवाएं न लें। दवाओं का सटीक चयन और खुराक केवल योग्य चिकित्सक ही तय कर सकते हैं।",
            "follow_up_question": "यह सिरदर्द कब से है और क्या इसके साथ बुखार या उल्टी भी महसूस हो रही है?"
        },
        "te": {
            "concern_summary": "తలనొప్పి లేదా తలలో అసౌకర్యం ఉన్నట్లు తెలిపారు.",
            "possible_explanations": [
                "మానసిక ఒత్తిడి, నిద్రలేమి లేదా కంటి అలసట",
                "శరీరంలో నీటి శాతం తగ్గడం (డీహైడ్రేషన్)",
                "సమయానికి భోజనం చేయకపోవడం లేదా అధిక అలసట",
                "ఎండలో ఎక్కువ సమయం తిరగడం"
            ],
            "common_symptoms": [
                "నుదురు, కణతలు లేదా మెడ వెనుక నిరంతర నొప్పి",
                "తీవ్రమైన కాంతి లేదా శబ్దాలను భరించలేకపోవడం",
                "మెడ కండరాలలో బిగుతు"
            ],
            "home_care": [
                "వెంటనే 2-3 గ్లాసుల స్వచ్ఛమైన మంచినీరు తాగండి",
                "ప్రశాంతమైన, చల్లని మరియు చీకటిగా ఉన్న గదిలో కాసేపు విశ్రాంతి తీసుకోండి",
                "నుదిటిపై చల్లటి నీటితో తడిపిన శుభ్రమైన గుడ్డను ఉంచండి",
                "మొబైల్ లేదా టీవీ స్క్రీన్లను చూడటం ఆపండి",
                "సమయానికి బలవర్థకమైన భోజనం తీసుకోండి"
            ],
            "when_to_see_doctor": [
                "జీవితంలో ఎన్నడూ లేనంత ఆకస్మిక తీవ్రమైన తలనొప్పి వస్తే",
                "తలనొప్పితో పాటు తీవ్ర జ్వరం, మెడ పట్టేయడం లేదా వాంతులు ఉంటే",
                "తలకి దెబ్బ తగిలిన తర్వాత తలనొప్పి మొదలైతే",
                "చూపు మసకబారడం లేదా మాట్లాడటంలో ఇబ్బంది కలిగితే"
            ],
            "warning_signs": [
                "ఆకస్మిక తీవ్రమైన నొప్పి, స్పృహ కోల్పోవడం లేదా శరీరంలో ఒకవైపు బలహీనత."
            ],
            "about_medicines": "వైద్యుల సూచన లేకుండా మందులు వాడవద్దు. మందుల మోతాదు మరియు రకాలను కేవలం అర్హత కలిగిన డాక్టర్ మాత్రమే నిర్ణయించగలరు.",
            "follow_up_question": "మీకు ఈ తలనొప్పి ఎంతసేపటి నుండి ఉంది మరియు జ్వరం లేదా వాంతులు లాంటివి ఏమైనా ఉన్నాయా?"
        }
    },
    "fever": {
        "en": {
            "concern_summary": "Reported elevated body temperature or feeling feverish.",
            "possible_explanations": [
                "Common viral infection such as seasonal viral fever or cold",
                "Bacterial infection in throat, chest, or urinary tract",
                "Mosquito-borne illnesses like malaria or dengue during monsoon/post-monsoon seasons",
                "Heat exhaustion or excessive sun exposure"
            ],
            "common_symptoms": [
                "Feeling hot to the touch with shivering or chills",
                "Generalized muscle ache and joint soreness",
                "Fatigue, loss of appetite, and headache"
            ],
            "home_care": [
                "Drink abundant fluids: boiled clean water, ORS, tender coconut water, and thin dal soups",
                "Sponge forehead, neck, and armpits with clean room-temperature water (never ice water)",
                "Wear light, loose cotton clothes and avoid heavy quilts",
                "Get complete physical bed rest and eat easily digestible foods like khichdi or soft porridge"
            ],
            "when_to_see_doctor": [
                "Fever lasting more than 3 consecutive days",
                "Temperature higher than 103°F (39.4°C)",
                "Fever with severe shivering chills (requires malaria test)",
                "Accompanied by breathing difficulty, rash, stiff neck, or extreme lethargy"
            ],
            "warning_signs": [
                "Seizures/convulsions, inability to stay awake, severe breathlessness, or persistent vomiting."
            ],
            "about_medicines": "Paracetamol or fever medicines must be taken strictly in the safe dosage recommended by a pharmacist or physician. Never give unprescribed aspirin. Consult your local PHC.",
            "follow_up_question": "How many days have you had this fever, and have you checked your temperature with a thermometer?"
        },
        "hi": {
            "concern_summary": "बुखार या शरीर में उच्च तापमान की शिकायत है।",
            "possible_explanations": [
                "मौसमी वायरल संक्रमण या मौसमी बुखार",
                "गले या छाती में जीवाणु (बैक्टीरियल) संक्रमण",
                "मलेरिया या डेंगू जैसे मच्छर जनित संक्रमण",
                "अधिक धूप में काम करने से लू लगना"
            ],
            "common_symptoms": [
                "शरीर गर्म होना, कंपकंपी लगना या पसीना आना",
                "हाथ-पैर और जोड़ों में दर्द",
                "भूख कम लगना और अत्यधिक सुस्ती"
            ],
            "home_care": [
                "खूब तरल पदार्थ पिएं: उबला हुआ ठंडा पानी, ओआरएस, नारियल पानी या पतली दाल",
                "साधारण पानी की पट्टी माथे और गर्दन पर रखें (बर्फ का इस्तेमाल न करें)",
                "ढीले और हल्के सूती कपड़े पहनें, भारी कंबल न ओढ़ें",
                "पूरी तरह आराम करें और सुपाच्य भोजन (खिचड़ी/दलिया) लें"
            ],
            "when_to_see_doctor": [
                "बुखार 3 दिन से अधिक समय तक लगातार बना रहे",
                "तापमान 103°F से अधिक पहुंच जाए",
                "तेज कंपकंपी के साथ बुखार आए (मलेरिया जांच जरूरी)",
                "सांस लेने में तकलीफ, त्वचा पर लाल चकत्ते या अत्यधिक कमजोरी हो"
            ],
            "warning_signs": [
                "दौरे पड़ना, बेहोशी की हालत, सांस फूलना या लगातार उल्टियां होना।"
            ],
            "about_medicines": "बुखार की कोई भी दवा डॉक्टर या स्वास्थ्य कार्यकर्ता की सलाह से ही लें। अपने निकटतम प्राथमिक स्वास्थ्य केंद्र जाएं।",
            "follow_up_question": "बुखार कितने दिनों से है और क्या कंपकंपी या खांसी भी साथ में है?"
        },
        "te": {
            "concern_summary": "జ్వరం లేదా ఒళ్లు వెచ్చబడినట్లు తెలిపారు.",
            "possible_explanations": [
                "వాతావరణ మార్పుల వల్ల వచ్చే సాధారణ వైరల్ జ్వరం",
                "గొంతు లేదా ఛాతీలో ఇన్ఫెక్షన్",
                "దోమల కాటు వల్ల వచ్చే మలేరియా లేదా డెంగ్యూ",
                "ఎండ తీవ్రత వల్ల అలసట"
            ],
            "common_symptoms": [
                "శరీరం వేడిగా ఉండటం, వణుకు లేదా చలి రావడం",
                "ఒళ్లు నొప్పులు మరియు కీళ్ల నొప్పులు",
                "ఆకలి తగ్గడం మరియు తీవ్ర అలసట"
            ],
            "home_care": [
                "ధారాళంగా ద్రవాహారం తీసుకోండి: కాచి చల్లార్చిన నీరు, ఓఆర్ఎస్, కొబ్బరి నీళ్లు, గంజి",
                "సాధారణ ఉష్ణోగ్రత ఉన్న నీటితో నుదిటిపై తడి గుడ్డ వేయండి (మంచు గడ్డలు వాడవద్దు)",
                "వదులైన కాటన్ దుస్తులు ధరించండి, బరువైన రగ్గులు కప్పుకోవద్దు",
                "పూర్తి విశ్రాంతి తీసుకోండి మరియు తేలికగా జీర్ణమయ్యే జావ లేదా కిచిడీ తినండి"
            ],
            "when_to_see_doctor": [
                "జ్వరం 3 రోజులకు మించి తగ్గకపోతే",
                "ఉష్ణోగ్రత 103 డిగ్రీలకు మించి పెరిగితే",
                "తీవ్ర చలి మరియు వణుకుతో జ్వరం వస్తే (మలేరియా పరీక్ష అవసరం)",
                "శ్వాస తీసుకోవడంలో ఇబ్బంది, ఒంటిపై దద్దుర్లు లేదా తీవ్రమైన నీరసం ఉంటే"
            ],
            "warning_signs": [
                "మూర్ఛ రావడం, స్పృహ తగ్గడం, తీవ్ర ఆయాసం లేదా ఆగకుండా వాంతులు కావడం."
            ],
            "about_medicines": "డాక్టర్ లేదా ఆరోగ్య కార్యకర్త సూచించిన మోతాదులోనే మందులు వాడాలి. సమీప PHCని సంప్రదించండి.",
            "follow_up_question": "మీకు జ్వరం ఎన్ని రోజుల నుండి ఉంది మరియు థర్మామీటర్‌తో ఉష్ణోగ్రత చూశారా?"
        }
    },
    "cough": {
        "en": {
            "concern_summary": "Reported cough, cold, or throat discomfort.",
            "possible_explanations": [
                "Upper respiratory viral infection (common cold)",
                "Allergic reaction to dust, smoke, or seasonal pollen",
                "Throat irritation from dry air or environmental smoke",
                "Early bronchitis or bacterial infection"
            ],
            "common_symptoms": [
                "Scratchy throat, sneezing, and runny or blocked nose",
                "Mild dry or productive cough",
                "Slight hoarseness in voice and fatigue"
            ],
            "home_care": [
                "Steam inhalation with plain boiled water 2 times daily",
                "Warm salt water gargle (half teaspoon salt in a glass of warm water) 3 times a day",
                "Drink warm fluids: ginger-tulsi tea, warm turmeric milk, or clear warm soups",
                "Keep head elevated with a pillow while resting",
                "Avoid cold beverages, ice, and direct dust/smoke exposure"
            ],
            "when_to_see_doctor": [
                "Cough persisting beyond 2 to 3 weeks (testing for TB recommended)",
                "Coughing up rust-colored sputum or blood",
                "Accompanied by shortness of breath, wheezing, or chest pain",
                "High fever accompanying the cough"
            ],
            "warning_signs": [
                "Severe struggle to breathe, bluish lips or face, or chest retraction while breathing."
            ],
            "about_medicines": "Antibiotics do not work for viral colds and should only ever be taken when prescribed by a doctor for diagnosed bacterial infections.",
            "follow_up_question": "Is the cough dry or are you producing phlegm, and how many weeks has it lasted?"
        },
        "hi": {
            "concern_summary": "खांसी, जुकाम या गले में खराश की समस्या बताई गई है।",
            "possible_explanations": [
                "सामान्य वायरल जुकाम या ऊपरी श्वसन संक्रमण",
                "धूल, धुएं या परागकणों से एलर्जी",
                "मौसम में बदलाव के कारण गले में जलन",
                "ब्रोंकाइटिस या छाती में संक्रमण"
            ],
            "common_symptoms": [
                "गले में खराश, नाक बहना या बंद होना",
                "सूखी या कफ वाली खांसी",
                "हल्का सिरदर्द और कमजोरी"
            ],
            "home_care": [
                "दिन में 2 बार गर्म पानी की भाप (स्टीम) लें",
                "गुनगुने पानी में आधा चम्मच नमक डालकर दिन में 3 बार गरारे करें",
                "अदरक-तुलसी की चाय, हल्दी वाला गर्म दूध या गुनगुना पानी पिएं",
                "धूल और धुएं से बचने के लिए मास्क या साफ कपड़े का इस्तेमाल करें",
                "ठंडे पानी और ठंडी चीजों से परहेज रखें"
            ],
            "when_to_see_doctor": [
                "खांसी 2 से 3 सप्ताह से अधिक समय तक लगातार रहे (टीबी की जांच कराएं)",
                "खांसी में खून या गहरा मवाद आना",
                "सांस फूलना, सीने में दर्द या सांस लेते समय सीटी जैसी आवाज आना",
                "खांसी के साथ तेज बुखार बना रहना"
            ],
            "warning_signs": [
                "सांस लेने में भारी कठिनाई, होंठों का नीला पड़ना या सीने में तेज दर्द।"
            ],
            "about_medicines": "एंटीबायोटिक दवाएं केवल डॉक्टर की पर्ची पर ही लें। हर खांसी में एंटीबायोटिक की जरूरत नहीं होती।",
            "follow_up_question": "क्या खांसी में बलगम आ रहा है और यह समस्या कितने दिनों से है?"
        },
        "te": {
            "concern_summary": "దగ్గు, జలుబు లేదా గొంతులో గరగర ఉన్నట్లు తెలిపారు.",
            "possible_explanations": [
                "సాధారణ జలుబు లేదా వైరల్ ఇన్ఫెక్షన్",
                "దుమ్ము, ధూళి లేదా పొగ వల్ల వచ్చే ఎలర్జీ",
                "వాతావరణంలో తేమ మరియు చలి ప్రభావం",
                "శ్వాసకోశ ఇన్ఫెక్షన్"
            ],
            "common_symptoms": [
                "గొంతు గరగర, ముక్కు కారడం లేదా ముక్కు దిబ్బడ",
                "పొడి దగ్గు లేదా కఫంతో కూడిన దగ్గు",
                "స్వరంలో మార్పు మరియు తేలికపాటి తలనొప్పి"
            ],
            "home_care": [
                "రోజుకు రెండుసార్లు వేడి నీటి ఆవిరి పట్టండి",
                "గోరువెచ్చని ఉప్పు నీటితో రోజుకు 3 సార్లు పుక్కిలించండి (గార్గ్లింగ్)",
                "అల్లం-తులసి కషాయం, పసుపు పాలు లేదా వేడి నీరు తాగండి",
                "దుమ్ము, పొగ ఉన్న ప్రదేశాలకు దూరంగా ఉండండి",
                "చల్లటి పదార్థాలు మరియు ఐస్ వాటర్ తాగడం ఆపండి"
            ],
            "when_to_see_doctor": [
                "దగ్గు 2 నుంచి 3 వారాలకు మించి తగ్గకపోతే (టీబీ పరీక్ష అవసరం కావచ్చు)",
                "దగ్గుతో పాటు రక్తం లేదా గట్టి పసుపు/ఆకుపచ్చ కఫం పడితే",
                "ఆయాసం, పిల్లికూతలు లేదా ఛాతీలో నొప్పి ఉంటే",
                "దగ్గుతో పాటు తీవ్రమైన జ్వరం ఉంటే"
            ],
            "warning_signs": [
                "శ్వాస తీసుకోవడం చాలా కష్టంగా మారడం, పెదవులు నీలంగా మారడం లేదా ఛాతీ లోపలికి లాగడం."
            ],
            "about_medicines": "వైద్యుల సలహా లేకుండా యాంటీబయాటిక్స్ వాడవద్దు. వైరల్ ఇన్ఫెక్షన్లకు యాంటీబయాటిక్స్ పనిచేయవు.",
            "follow_up_question": "దగ్గు పొడిగా ఉందా లేక కఫం వస్తోందా? ఎన్ని రోజుల నుంచి ఈ సమస్య ఉంది?"
        }
    },
    "dehydration": {
        "en": {
            "concern_summary": "Reported signs of dehydration, heat exhaustion, or fluid loss.",
            "possible_explanations": [
                "Insufficient fluid intake during hot weather or physical field work",
                "Fluid and salt loss due to diarrhea or frequent vomiting",
                "Excessive sweating without electrolyte replacement",
                "Fever causing elevated fluid evaporation"
            ],
            "common_symptoms": [
                "Intense thirst, dry mouth, and parched lips",
                "Infrequent urination and deep amber/dark yellow urine",
                "Dizziness or lightheadedness upon standing",
                "Lethargy and dry skin"
            ],
            "home_care": [
                "Sip Oral Rehydration Salt (ORS) solution regularly throughout the day",
                "Homemade ORS formula: 6 level teaspoons sugar + half teaspoon salt in 1 liter clean water",
                "Drink tender coconut water, diluted buttermilk (chaas/majjiga), and rice water (kanji)",
                "Rest in a cool, shaded area away from direct sunlight",
                "Avoid sugary carbonated drinks and caffeinated beverages"
            ],
            "when_to_see_doctor": [
                "Inability to retain liquids due to persistent vomiting",
                "No urination for 8 hours in adults",
                "Severe lightheadedness, confusion, or fainting",
                "Rapid heartbeat, sunken eyes, or cold extremities"
            ],
            "warning_signs": [
                "Loss of consciousness, inability to drink fluids, lethargy where the person is difficult to awaken."
            ],
            "about_medicines": "ORS packets are safely available at all government health sub-centres. Severe dehydration requires intravenous fluids at a hospital.",
            "follow_up_question": "Have you had any vomiting or diarrhea, and when did you last pass urine?"
        },
        "hi": {
            "concern_summary": "शरीर में पानी की कमी (डिहाइड्रेशन) या लू लगने के लक्षण बताए गए हैं।",
            "possible_explanations": [
                "गर्मी या धूप में पर्याप्त पानी न पीना",
                "दस्त या उल्टी के कारण शरीर से पानी और लवण की हानि",
                "अधिक पसीना आना और नमक की कमी",
                "बुखार के कारण पानी की कमी होना"
            ],
            "common_symptoms": [
                "तीव्र प्यास, सूखा मुंह और फटे होंठ",
                "पेशाब कम आना और गहरा पीला होना",
                "चक्कर आना या कमजोरी महसूस होना",
                "सुस्ती और आंखों में सूखापन"
            ],
            "home_care": [
                "दिनभर ओआरएस (ORS) का घोल घूंट-घूंट करके पिएं",
                "घरेलू ओआरएस: 1 लीटर साफ पानी में 6 चम्मच चीनी और आधा चम्मच नमक मिलाएं",
                "नारियल पानी, छाछ, नींबू पानी या चावल का मांड़ लें",
                "छायादार और हवादार जगह पर आराम करें",
                "धूप में दोपहर 12 से 3 बजे के बीच बाहर जाने से बचें"
            ],
            "when_to_see_doctor": [
                "लगातार उल्टी होने के कारण पानी भी न पच पाना",
                "वयस्कों में 8 घंटे तक पेशाब न आना",
                "अत्यधिक चक्कर आना, बेहोशी या भ्रम की स्थिति",
                "आंखें धंस जाना और नब्ज बहुत कमजोर होना"
            ],
            "warning_signs": [
                "बेहोश हो जाना, पानी पीने में पूरी तरह असमर्थ होना या तेज भ्रम।"
            ],
            "about_medicines": "ओआरएस किसी भी स्वास्थ्य केंद्र पर उपलब्ध होता है। गंभीर स्थिति में तुरंत अस्पताल में ड्रिप की जरूरत होती है।",
            "follow_up_question": "क्या उल्टी या दस्त की शिकायत भी है? आखिरी बार पेशाब कब हुआ था?"
        },
        "te": {
            "concern_summary": "శరీరంలో నీటి కొరత (డీహైడ్రేషన్) లేదా ఎండదెబ్బ లక్షణాలు తెలిపినట్లు గుర్తించాము.",
            "possible_explanations": [
                "ఎండలో పనిచేస్తూ తగినంత నీరు తాగకపోవడం",
                "విరేచనాలు లేదా వాంతుల వల్ల నీరు మరియు లవణాలు కోల్పోవడం",
                "విపరీతమైన చెమట పట్టడం",
                "జ్వరం వల్ల శరీరంలో తేమ తగ్గడం"
            ],
            "common_symptoms": [
                "విపరీతమైన దాహం, పొడి పెదవులు మరియు గొంతు ఎండిపోవడం",
                "మూత్రం తక్కువగా రావడం మరియు ముదురు పసుపు రంగులో ఉండటం",
                "లేచినప్పుడు కళ్ళు తిరగడం లేదా తూలడం",
                "తీవ్ర నిస్సత్తువ మరియు నీరసం"
            ],
            "home_care": [
                "ఓఆర్ఎస్ (ORS) ద్రావణాన్ని కొద్దికొద్దిగా తరచుగా తాగండి",
                "ఇంట్లో తయారుచేసే ఓఆర్ఎస్: 1 లీటరు కాచి చల్లార్చిన నీటిలో 6 టీస్పూన్ల చక్కెర + అర టీస్పూన్ ఉప్పు కలపండి",
                "కొబ్బరి నీళ్లు, పలుచని మజ్జిగ, నిమ్మరసం లేదా గంజి తాగండి",
                "ఎండ తగలకుండా చల్లని ప్రదేశంలో విశ్రాంతి తీసుకోండి",
                "మధ్యాహ్నం వేళల్లో నేరుగా ఎండలో తిరగవద్దు"
            ],
            "when_to_see_doctor": [
                "ఆగకుండా వాంతులు అవుతూ నీళ్లు కూడా తాగలేకపోతే",
                "8 గంటల పాటు మూత్రం రాకపోతే",
                "స్పృహ తగ్గడం, కళ్ళు తిరగడం లేదా తూలి పడిపోవడం జరిగితే",
                "కళ్ళు లోతుకు పోవడం, నాడి బలహీనపడటం గమనిస్తే"
            ],
            "warning_signs": [
                "స్పృహ కోల్పోవడం, నీళ్లు కూడా తాగలేని స్థితి లేదా లేపినా లేవకపోవడం."
            ],
            "about_medicines": "ఓఆర్ఎస్ ప్యాకెట్లు ప్రభుత్వ ఆరోగ్య ఉపకేంద్రాలలో లభిస్తాయి. తీవ్ర డీహైడ్రేషన్‌కు సెలైన్ ఎక్కించాల్సి ఉంటుంది.",
            "follow_up_question": "వాంతులు లేదా విరేచనాలు ఏమైనా అవుతున్నాయా? చివరిసారి మూత్రం ఎప్పుడు వచ్చింది?"
        }
    },
    "anemia": {
        "en": {
            "concern_summary": "Reported chronic fatigue, weakness, or pale appearance possibly related to anemia.",
            "possible_explanations": [
                "Iron deficiency due to insufficient dietary iron intake in daily food",
                "Folic acid or vitamin B12 deficiency",
                "Intestinal worm infestation impairing nutrient absorption",
                "Low hemoglobin affecting oxygen transportation in blood"
            ],
            "common_symptoms": [
                "Persistent tiredness even after adequate night rest",
                "Pale inner eyelids, tongue, lips, and nail beds",
                "Breathlessness upon climbing stairs or light walking",
                "Cold hands and feet, dizziness, and brittle nails"
            ],
            "home_care": [
                "Consume local iron-rich foods: drumstick leaves (moringa), spinach, and fenugreek greens",
                "Eat jaggery (gud/bellam), roasted chana, sesame seeds, and dates/raisins daily",
                "Pair meals with vitamin C rich foods like amla (gooseberry), lemon, and guava to maximize iron absorption",
                "Cook vegetables in traditional cast iron pans where available",
                "Avoid drinking strong tea or coffee immediately after meals as it blocks iron absorption"
            ],
            "when_to_see_doctor": [
                "Extreme fatigue interfering with normal daily movement or physical labor",
                "Shortness of breath while resting, or rapid pounding heart (palpitations)",
                "Persistent dizziness, fainting spells, or swelling in feet",
                "Get a simple hemoglobin blood test done at your nearest Primary Health Centre (PHC)"
            ],
            "warning_signs": [
                "Chest pain, extreme breathlessness at rest, fainting spells, or marked confusion."
            ],
            "about_medicines": "Iron-folic acid tablets are available at government health sub-centres. Take them strictly under the guidance of healthcare staff.",
            "follow_up_question": "Have you had your hemoglobin level tested recently at a local clinic?"
        },
        "hi": {
            "concern_summary": "लगातार कमजोरी, थकान या खून की कमी (एनीमिया) के संभावित लक्षण।",
            "possible_explanations": [
                "भोजन में आयरन (लोहा) की कमी",
                "फॉलिक एसिड या विटामिन बी12 की कमी",
                "पेट में कीड़े (कृमि) होना जो पोषण सोख लेते हैं",
                "शरीर में हीमोग्लोबिन का स्तर कम होना"
            ],
            "common_symptoms": [
                "हर समय अत्यधिक थकान और सुस्ती रहना",
                "पलकों के अंदर का हिस्सा, नाखून और जीभ पीली दिखना",
                "थोड़ा चलने या सीढ़ियां चढ़ने पर सांस फूलना",
                "हाथ-पैर ठंडे रहना और चक्कर आना"
            ],
            "home_care": [
                "आयरन से भरपूर स्थानीय चीजें खाएं: सहजन (मुनगा) की पत्तियां, पालक, मेथी",
                "गुड़ और भुना चना, तिल के लड्डू और खजूर खाएं",
                "आंवला, नींबू और अमरूद जैसे विटामिन सी युक्त फल खाएं ताकि आयरन शरीर में सोखे",
                "लोहे की कड़ाही में खाना पकाएं",
                "खाने के तुरंत बाद चाय या कॉफी न पिएं"
            ],
            "when_to_see_doctor": [
                "इतनी कमजोरी कि रोजमर्रा के काम भी न हो पाएं",
                "बैठे-बैठे सांस फूलना या दिल की धड़कन तेज होना",
                "पैरों में सूजन या बार-बार चक्कर आकर गिरना",
                "प्राथमिक स्वास्थ्य केंद्र पर हीमोग्लोबिन की जांच कराएं"
            ],
            "warning_signs": [
                "सीने में दर्द, सांस लेने में अत्यधिक कष्ट या अचानक बेहोशी।"
            ],
            "about_medicines": "आयरन और फोलिक एसिड की गोलियां स्वास्थ्य केंद्र पर मिलती हैं। स्वास्थ्य कार्यकर्ता की सलाह से ही लें।",
            "follow_up_question": "क्या आपने हाल ही में स्वास्थ्य केंद्र पर हीमोग्लोबिन की जांच कराई है?"
        },
        "te": {
            "concern_summary": "తీవ్ర అలసట, నీరసం లేదా రక్తహీనత (ఎనీమియా) సంకేతాలు తెలిపినట్లు గుర్తించాము.",
            "possible_explanations": [
                "ఆహారంలో ఐరన్ (ఇనుము) లోపం ఉండటం",
                "ఫోలిక్ యాసిడ్ లేదా విటమిన్ బి12 లోపం",
                "కడుపులో నులిపురుగులు ఉండటం వల్ల పోషకాలు అందకపోవడం",
                "రక్తంలో హిమోగ్లోబిన్ శాతం తగ్గడం"
            ],
            "common_symptoms": [
                "ఎంత విశ్రాంతి తీసుకున్నా తగ్గని తీవ్ర నీరసం మరియు అలసట",
                "కనురెప్పల లోపలి భాగం, గోళ్లు మరియు నాలుక పాలిపోయి తెల్లగా ఉండటం",
                "కొద్దిగా నడిచినా లేదా మెట్లు ఎక్కినా ఆయాసం రావడం",
                "కాళ్లు, చేతులు చల్లబడటం మరియు తల తిరగడం"
            ],
            "home_care": [
                "ఐరన్ ఎక్కువగా ఉండే మునగాకు, పాలకూర, తోటకూర వంటి ఆకుకూరలు ఎక్కువగా తినండి",
                "బెల్లం, వేయించిన శనగలు, నువ్వుల ఉండలు మరియు ఖర్జూరం రోజూ తీసుకోండి",
                "ఐరన్ శరీరానికి వంటపట్టడానికి ఉసిరికాయ, నిమ్మరసం, జామకాయ వంటి విటమిన్-సి ఆహారాలు తీసుకోండి",
                "వీలైతే ఇనుప బాణలిలో వంట చేయండి",
                "భోజనం చేసిన వెంటనే టీ లేదా కాఫీ తాగడం మానుకోండి"
            ],
            "when_to_see_doctor": [
                "రోజువారీ పనులు కూడా చేసుకోలేనంత తీవ్ర నీరసం ఉంటే",
                "కూర్చున్నా ఆయాసం రావడం లేదా గుండె దడ రావడం",
                "పాదాలలో వాపులు రావడం లేదా కళ్ళు తిరిగి పడిపోవడం",
                "సమీప ప్రాథమిక ఆరోగ్య కేంద్రంలో హిమోగ్లోబిన్ రక్త పరీక్ష చేయించుకోండి"
            ],
            "warning_signs": [
                "ఛాతీ నొప్పి, తీవ్ర ఆయాసం లేదా స్పృహ తప్పడం."
            ],
            "about_medicines": "ఐరన్ మాత్రలు ఆరోగ్య ఉపకేంద్రాలలో లభిస్తాయి. వైద్యుల లేదా ఆరోగ్య కార్యకర్త సలహా మేరకే వేసుకోవాలి.",
            "follow_up_question": "మీరు ఇటీవల స్థానిక ఆరోగ్య కేంద్రంలో హిమోగ్లోబిన్ పరీక్ష చేయించుకున్నారా?"
        }
    },
    "stomach": {
        "en": {
            "concern_summary": "Reported stomach discomfort, acidity, gas, or mild indigestion.",
            "possible_explanations": [
                "Gastric acidity from irregular meal timings or spicy/oily food",
                "Mild indigestion or gas accumulation in digestive tract",
                "Mild gastroenteritis from unboiled water or contaminated food",
                "Eating meals too rapidly without proper chewing"
            ],
            "common_symptoms": [
                "Burning feeling in chest or upper stomach (heartburn)",
                "Fullness, bloating, and excessive burping",
                "Mild cramping without severe localized tenderness"
            ],
            "home_care": [
                "Sip warm water or cumin seed (jeera) water boiled and cooled",
                "Drink fresh buttermilk seasoned with a pinch of roasted cumin and salt",
                "Eat smaller portions of light, non-spicy foods like curd rice or khichdi",
                "Wait at least 2 hours after dinner before lying down to sleep",
                "Avoid deep fried, heavily spiced, or stale foods"
            ],
            "when_to_see_doctor": [
                "Severe, stabbing, or localized pain that intensifies rapidly",
                "Vomiting blood or noticing black tarry stools",
                "Stomach pain accompanied by high fever or jaundice (yellow eyes)",
                "Pain radiating to the back or shoulder"
            ],
            "warning_signs": [
                "Rigid, rock-hard abdomen, uncontrolled vomiting, or fainting with abdominal pain."
            ],
            "about_medicines": "Do not take unprescribed painkillers for stomach pain, as they can severely irritate the stomach lining. Consult a registered physician.",
            "follow_up_question": "Did this pain start after eating, and is it a burning sensation or cramping?"
        },
        "hi": {
            "concern_summary": "पेट दर्द, गैस, एसिडिटी या अपच की परेशानी बताई गई है।",
            "possible_explanations": [
                "मसालेदार भोजन या अनियमित समय पर खाने से एसिडिटी",
                "पेट में गैस या हल्का अपच",
                "दूषित पानी या बासी खाने से पेट की गड़बड़ी",
                "खाना बहुत तेजी से बिना चबाए खाना"
            ],
            "common_symptoms": [
                "सीने या पेट के ऊपरी हिस्से में जलन (खट्टी डकारें)",
                "पेट में भारीपन, गैस और अफारा",
                "हल्की ऐंठन या मरोड़"
            ],
            "home_care": [
                "जीरा पानी या गुनगुना पानी घूंट-घूंट करके पिएं",
                "भुना जीरा और थोड़ा सेंधा नमक डालकर ताजा छाछ पिएं",
                "हल्का और कम मसालेदार खाना खाएं, जैसे दही-चावल या खिचड़ी",
                "खाना खाने के तुरंत बाद न लेटें, कम से कम 2 घंटे का अंतर रखें",
                "ज्यादा तली-भुनी और बासी चीजों से बचें"
            ],
            "when_to_see_doctor": [
                "अचानक बहुत तेज या असहनीय पेट दर्द होना",
                "उल्टी में खून आना या काले रंग का मल होना",
                "पेट दर्द के साथ तेज बुखार या आंखें पीली पड़ना (पीलिया)",
                "दर्द का पेट से पीठ या कंधे की तरफ फैलना"
            ],
            "warning_signs": [
                "पेट का पत्थर की तरह कड़ा हो जाना, लगातार उल्टी होना या तेज दर्द से बेहोशी।"
            ],
            "about_medicines": "पेट दर्द में बिना डॉक्टर की सलाह के दर्दनिवारक गोलियां न खाएं। इससे पेट में छाले हो सकते हैं।",
            "follow_up_question": "क्या यह दर्द खाना खाने के बाद शुरू हुआ और क्या पेट में जलन या मरोड़ है?"
        },
        "te": {
            "concern_summary": "కడుపు నొప్పి, గ్యాస్, అసిడిటీ లేదా అజీర్ణం సమస్య ఉన్నట్లు తెలిపారు.",
            "possible_explanations": [
                "సమయానికి భోజనం చేయకపోవడం లేదా కారంగా ఉన్న ఆహారం వల్ల అసిడిటీ",
                "కడుపులో గ్యాస్ లేదా తేలికపాటి అజీర్ణం",
                "శుభ్రత లేని నీరు లేదా చల్లారిన ఆహారం వల్ల జీర్ణ సమస్యలు",
                "ఆహారాన్ని నమలకుండా వేగంగా మింగడం"
            ],
            "common_symptoms": [
                "గుండెల్లో లేదా కడుపు పైభాగంలో మంట (పుల్లటి తేన్పులు)",
                "కడుపు ఉబ్బరం మరియు నిండుగా ఉన్న భావన",
                "తేలికపాటి కడుపు తిప్పడం లేదా అసౌకర్యం"
            ],
            "home_care": [
                "జీలకర్ర వేసి మరిగించిన గోరువెచ్చని నీటిని తాగండి",
                "వేయించిన జీలకర్ర పొడి, చిటికెడు ఉప్పు వేసిన తాజా మజ్జిగ తాగండి",
                "మసాలాలు లేని తేలికపాటి ఆహారం (పెరుగు అన్నం, కిచిడీ) తీసుకోండి",
                "భోజనం చేసిన వెంటనే పడుకోకండి, కనీసం 2 గంటల సమయం ఇవ్వండి",
                "నూనెలో వేయించిన, నిల్వ ఉంచిన పదార్థాలు తినడం ఆపండి"
            ],
            "when_to_see_doctor": [
                "ఆకస్మిక తీవ్రమైన కడుపు నొప్పి వస్తే",
                "రక్తపు వాంతులు కావడం లేదా నల్లటి మల విసర్జన జరిగితే",
                "కడుపు నొప్పితో పాటు జ్వరం లేదా కళ్ళు పచ్చబడటం (కామెర్లు) ఉంటే",
                "నొప్పి వీపు లేదా భుజాల వైపు పాకితే"
            ],
            "warning_signs": [
                "కడుపు రాయిలా బిగుసుకుపోవడం, ఆగకుండా వాంతులు కావడం లేదా తీవ్ర నొప్పితో స్పృహ తప్పడం."
            ],
            "about_medicines": "కడుపు నొప్పికి డాక్టర్ సలహా లేకుండా పెయిన్‌కిల్లర్ మందులు వేసుకోవద్దు. ఇవి కడుపులో పుండ్లు కలిగించవచ్చు.",
            "follow_up_question": "ఈ నొప్పి భోజనం చేసిన తర్వాత వచ్చిందా? కడుపులో మంటగా ఉందా లేక పిండేస్తున్నట్లు ఉందా?"
        }
    },
    "diabetes": {
        "en": {
            "concern_summary": "Inquiry regarding blood sugar levels, diabetes awareness, or frequent urination.",
            "possible_explanations": [
                "Elevated blood glucose requiring fasting clinical test",
                "Dietary imbalance high in refined carbohydrates and sugar",
                "Lifestyle factors including physical inactivity"
            ],
            "common_symptoms": [
                "Frequent urination especially at night",
                "Excessive unquenchable thirst and increased appetite",
                "Unexplained weight changes and slow healing cuts"
            ],
            "home_care": [
                "Engage in at least 30 minutes of brisk walking or active movement daily",
                "Replace white rice with fiber-rich millets (ragi, jowar, bajra)",
                "Eat plenty of green vegetables, methi leaves, and bitter gourd",
                "Drink plenty of plain boiled water and avoid sweet tea or sodas",
                "Inspect feet daily for small cuts or cracks"
            ],
            "when_to_see_doctor": [
                "Non-healing sores or ulcers on feet or toes",
                "Sudden blurry vision or dizziness",
                "Get regular fasting blood sugar check every 3 months"
            ],
            "warning_signs": [
                "Fruity breath odor, deep rapid breathing, severe vomiting, or loss of consciousness."
            ],
            "about_medicines": "Diabetes medications and insulin must only be prescribed and adjusted by a qualified physician. Never adjust doses independently.",
            "follow_up_question": "Have you had your blood sugar levels checked at a laboratory or clinic recently?"
        },
        "hi": {
            "concern_summary": "ब्लड शुगर, मधुमेह (डायबिटीज) या बार-बार पेशाब आने से संबंधित प्रश्न।",
            "possible_explanations": [
                "रक्त में शुगर का स्तर बढ़ना जिसके लिए जांच आवश्यक है",
                "अधिक मीठा या रिफाइंड अनाज खाने की आदत",
                "शारीरिक व्यायाम की कमी"
            ],
            "common_symptoms": [
                "रात में बार-बार पेशाब आना",
                "अत्यधिक प्यास लगना और भूख बढ़ना",
                "चोट या घाव का देर से भरना"
            ],
            "home_care": [
                "प्रतिदिन 30 मिनट तेज गति से पैदल चलें",
                "सफेद चावल की जगह मोटे अनाज (रागी, ज्वार, बाजरा) खाएं",
                "हरी सब्जियां, करेला और मेथी का सेवन करें",
                "मीठी चाय और शर्बत से पूरी तरह परहेज रखें",
                "पैरों की नियमित जांच करें कि कोई छाला या घाव न हो"
            ],
            "when_to_see_doctor": [
                "पैरों पर ऐसा घाव जो ठीक न हो रहा हो",
                "आंखों से अचानक धुंधला दिखना",
                "हर 3 महीने में ब्लड शुगर की जांच जरूर कराएं"
            ],
            "warning_signs": [
                "मुंह से मीठी/फलों जैसी गंध, तेज सांस चलना, बेहोशी की हालत।"
            ],
            "about_medicines": "डायबिटीज की दवाएं केवल डॉक्टर के पर्चे पर ही लें। अपनी मर्जी से खुराक न बदलें।",
            "follow_up_question": "क्या आपने हाल ही में खाली पेट ब्लड शुगर की जांच कराई है?"
        },
        "te": {
            "concern_summary": "రక్తంలో చక్కెర స్థాయిలు, డయాబెటిస్ లేదా మాటిమాటికీ మూత్రం రావడం గురించిన వివరాలు.",
            "possible_explanations": [
                "రక్తంలో గ్లూకోజ్ పెరగడం, దీనికి పరీక్ష అవసరం",
                "వ్యాయామం లేకపోవడం మరియు తీపి పదార్థాలు ఎక్కువగా తినడం",
                "శరీరంలో ఇన్సులిన్ పనితీరు తగ్గడం"
            ],
            "common_symptoms": [
                "రాత్రిపూట మాటిమాటికీ మూత్రం రావడం",
                "ఎంత నీరు తాగినా తగ్గని దాహం",
                "గాయాలు త్వరగా మానకపోవడం"
            ],
            "home_care": [
                "రోజూ 30 నిమిషాలు వేగంగా నడవండి",
                "తెల్ల అన్నం బదులు రాగులు, జొన్నలు, సజ్జలు వంటి చిరుధాన్యాలు తినండి",
                "కాకరకాయ, మెంతికూర మరియు పచ్చటి కూరగాయలు ఎక్కువగా తీసుకోండి",
                "తీపి పదార్థాలు మరియు శీతల పానీయాలు మానుకోండి",
                "పాదాలను రోజూ పరిశీలించి దెబ్బలు లేకుండా చూసుకోండి"
            ],
            "when_to_see_doctor": [
                "పాదాలపై మానని పుండ్లు లేదా నల్లటి మచ్చలు ఏర్పడితే",
                "చూపు ఆకస్మికంగా మసకబారితే",
                "ప్రతి 3 నెలలకు ఒకసారి సుగర్ పరీక్ష చేయించుకోండి"
            ],
            "warning_signs": [
                "శ్వాసలో పండ్ల వాసన, విపరీతమైన ఆయాసం, స్పృహ తగ్గడం."
            ],
            "about_medicines": "షుగర్ మందులను డాక్టర్ సలహా మేరకే వాడాలి. సొంతంగా మోతాదు మార్చవద్దు.",
            "follow_up_question": "మీరు ఇటీవల ల్యాబ్‌లో బ్లడ్ షుగర్ పరీక్ష చేయించుకున్నారా?"
        }
    },
    "hypertension": {
        "en": {
            "concern_summary": "Inquiry regarding high blood pressure (BP) or hypertension awareness.",
            "possible_explanations": [
                "Elevated blood pressure against artery walls",
                "High dietary salt intake and stress",
                "Sedentary habits or tobacco use"
            ],
            "common_symptoms": [
                "Often completely symptomless in early stages",
                "Occasional morning headaches or neck stiffness",
                "Occasional dizziness or nosebleeds when extremely high"
            ],
            "home_care": [
                "Significantly reduce table salt and salty foods like pickles and papads",
                "Walk briskly for 30 minutes 5 days a week",
                "Include potassium-rich foods like bananas, green leafy vegetables, and coconut water",
                "Avoid smoking, bidi, tobacco, and alcohol",
                "Practice calm diaphragmatic breathing to manage daily stress"
            ],
            "when_to_see_doctor": [
                "Sudden chest pain, tightness, or pressure spreading to left arm (seek emergency care)",
                "Sudden severe headache accompanied by blurred vision",
                "Sudden weakness or numbness in face, arm, or leg (stroke warning)",
                "Have your blood pressure checked at least twice a year at your PHC"
            ],
            "warning_signs": [
                "Crushing chest pressure, severe breathlessness, confusion, or facial drooping."
            ],
            "about_medicines": "Blood pressure medications require ongoing medical supervision. Never stop taking prescribed BP pills without doctor approval.",
            "follow_up_question": "What was your most recent blood pressure reading when checked?"
        },
        "hi": {
            "concern_summary": "उच्च रक्तचाप (हाई ब्लड प्रेशर/बीपी) से संबंधित जानकारी।",
            "possible_explanations": [
                "धमनियों में रक्त का दबाव बढ़ना",
                "खाने में अधिक नमक और मानसिक तनाव",
                "तंबाकू, बीड़ी या शारीरिक सुस्ती"
            ],
            "common_symptoms": [
                "शुरुआती दौर में अक्सर कोई स्पष्ट लक्षण नहीं होते",
                "सुबह के समय सिरदर्द या गर्दन में जकड़न",
                "चक्कर आना या भारीपन महसूस होना"
            ],
            "home_care": [
                "भोजन में नमक कम करें, अचार और पापड़ से परहेज करें",
                "रोज 30 मिनट तेज गति से टहलें",
                "केला, हरी पत्तेदार सब्जियां और नारियल पानी लें",
                "बीड़ी, सिगरेट और तंबाकू का सेवन पूरी तरह बंद करें",
                "गहरी सांस लेने के व्यायाम से तनाव दूर करें"
            ],
            "when_to_see_doctor": [
                "सीने में तेज दर्द या दबाव जो बाएं हाथ की तरफ फैले (तुरंत अस्पताल जाएं)",
                "अचानक तेज सिरदर्द के साथ आंखों से धुंधला दिखना",
                "चेहरे या हाथ-पैर में अचानक कमजोरी (लकवे का लक्षण)",
                "साल में कम से कम दो बार बीपी की जांच जरूर कराएं"
            ],
            "warning_signs": [
                "सीने में असहनीय दर्द, सांस फूलना, बोलने में असमर्थता या बेहोशी।"
            ],
            "about_medicines": "बीपी की दवाएं नियमित रूप से डॉक्टर की सलाह से ही लेनी चाहिए। दवा अचानक बंद न करें।",
            "follow_up_question": "पिछली बार जब आपने बीपी नपवाया था, तब रीडिंग कितनी थी?"
        },
        "te": {
            "concern_summary": "అధిక రక్తపోటు (హై బీపీ) లేదా రక్తనాళాల ఒత్తిడి గురించిన వివరాలు.",
            "possible_explanations": [
                "రక్తనాళాలలో ఒత్తిడి నిరంతరం ఎక్కువగా ఉండటం",
                "ఆహారంలో ఉప్పు ఎక్కువగా వాడటం మరియు మానసిక ఒత్తిడి",
                "వ్యాయామం లేకపోవడం లేదా పొగాకు వాడకం"
            ],
            "common_symptoms": [
                "ప్రారంభ దశలో ఎటువంటి లక్షణాలు కనిపించకపోవచ్చు",
                "ఉదయాన్నే తలనొప్పి లేదా మెడ పట్టేయడం",
                "కళ్ళు తిరగడం లేదా చెవుల్లో రొద"
            ],
            "home_care": [
                "ఆహారంలో ఉప్పు బాగా తగ్గించండి, ఊరగాయలు మరియు అప్పడాలు మానుకోండి",
                "రోజూ 30 నిమిషాలు వేగంగా నడవండి",
                "అరటిపండ్లు, ఆకుకూరలు మరియు కొబ్బరి నీళ్లు తీసుకోండి",
                "బీడీ, సిగరెట్, ఖైనీ వంటి పొగాకు ఉత్పత్తులను మానేయండి",
                "ప్రశాంతంగా శ్వాస వ్యాయామాలు చేయండి"
            ],
            "when_to_see_doctor": [
                "ఛాతీలో నొప్పి లేదా ఎడమ చేతికి నొప్పి పాకితే (వెంటనే ఆసుపత్రికి వెళ్లండి)",
                "ఆకస్మిక తీవ్ర తలనొప్పితో చూపు మందగిస్తే",
                "ముఖం వంకరపోవడం లేదా చేతులు కాళ్లలో బలహీనత వస్తే",
                "సంవత్సరానికి కనీసం రెండుసార్లు బీపీ చెక్ చేయించుకోండి"
            ],
            "warning_signs": [
                "తీవ్ర ఛాతీ నొప్పి, శ్వాస అందకపోవడం లేదా మాట ముద్దబారడం."
            ],
            "about_medicines": "బీపీ మందులను డాక్టర్ పర్యవేక్షణలోనే రోజూ వేసుకోవాలి. సొంతంగా ఆపవద్దు.",
            "follow_up_question": "చివరిసారి బీపీ చెక్ చేయించుకున్నప్పుడు రీడింగ్ ఎంత వచ్చింది?"
        }
    },
    "skin": {
        "en": {
            "concern_summary": "Reported skin irritation, rash, itching, or ringworm symptoms.",
            "possible_explanations": [
                "Fungal infection (ringworm) from heat and sweat",
                "Prickly heat rash from blocked sweat glands",
                "Allergic contact dermatitis from farm dust or plants",
                "Dry skin eczema irritation"
            ],
            "common_symptoms": [
                "Red circular itchy patches with raised borders",
                "Tiny red prickly heat bumps on neck or back",
                "Itching that worsens at night or after sweating"
            ],
            "home_care": [
                "Keep the affected skin clean, cool, and completely dry",
                "Wear loose, clean, washed cotton clothing",
                "Bathe daily with mild soap and do not share towels or clothes",
                "Apply pure coconut oil or calamine lotion for mild soothing",
                "Avoid scratching to prevent secondary bacterial infection"
            ],
            "when_to_see_doctor": [
                "Rash spreading rapidly across large body areas",
                "Yellow crusting, pus discharge, or increasing pain and warmth",
                "Rash accompanied by fever or painful blisters",
                "Severe itching not resolving after 7 days"
            ],
            "warning_signs": [
                "Rapidly spreading facial swelling, difficulty breathing with hives, or severe open skin sores."
            ],
            "about_medicines": "Antifungal or medicated skin ointments should be recommended by a doctor or pharmacist. Avoid using steroid creams without consultation.",
            "follow_up_question": "Where is the rash located, and does it have circular rings or tiny red bumps?"
        },
        "hi": {
            "concern_summary": "त्वचा पर खुजली, दाद, घमौरी या लाल चकत्तों की समस्या।",
            "possible_explanations": [
                "पसीने और नमी से होने वाला फंगल इन्फेक्शन (दाद)",
                "गर्मी में पसीने की ग्रंथियां बंद होने से घमौरियां",
                "धूल या पौधों से त्वचा की एलर्जी"
            ],
            "common_symptoms": [
                "गोल घेरे वाले लाल चकत्ते जिनमें तेज खुजली हो",
                "गर्दन या पीठ पर बारीक लाल दाने",
                "पसीना आने पर खुजली का बढ़ जाना"
            ],
            "home_care": [
                "प्रभावित त्वचा को साफ, सूखा और हवादार रखें",
                "ढीले, साफ सूती कपड़े पहनें",
                "रोजाना नहाएं और दूसरों के तौलिए या कपड़े इस्तेमाल न करें",
                "हल्की राहत के लिए नारियल तेल या कैलामाइन लोशन लगाएं",
                "खुजलाने से बचें ताकि संक्रमण न फैले"
            ],
            "when_to_see_doctor": [
                "चकत्ते तेजी से पूरे शरीर में फैलने लगें",
                "मवाद आना, पीली पपड़ी जमना या तेज दर्द होना",
                "चकत्तों के साथ बुखार आना",
                "एक हफ्ते में भी खुजली कम न होना"
            ],
            "warning_signs": [
                "चेहरे पर सूजन, सांस लेने में तकलीफ के साथ एलर्जी या गंभीर घाव।"
            ],
            "about_medicines": "एंटीफंगल मलहम डॉक्टर या फार्मासिस्ट की सलाह से ही लगाएं। बिना सलाह स्टेरॉयड क्रीम न लगाएं।",
            "follow_up_question": "चकत्ते शरीर के किस हिस्से में हैं और क्या गोल घेरे बने हुए हैं?"
        },
        "te": {
            "concern_summary": "చర్మంపై దురద, దద్దుర్లు, తామర లేదా చెమటకాయల సమస్య తెలిపారు.",
            "possible_explanations": [
                "చెమట మరియు తేమ వల్ల వచ్చే ఫంగల్ ఇన్ఫెక్షన్ (తామర)",
                "ఎండ తీవ్రత వల్ల వచ్చే చెమటకాయలు",
                "దుమ్ము లేదా పుప్పొడి వల్ల వచ్చే చర్మపు ఎలర్జీ"
            ],
            "common_symptoms": [
                "గుండ్రటి ఎర్రటి మచ్చలు మరియు తీవ్ర దురద",
                "మెడ లేదా వీపుపై చిన్నచిన్న ఎర్రటి పొక్కులు",
                "చెమట పట్టినప్పుడు దురద ఎక్కువ కావడం"
            ],
            "home_care": [
                "ప్రభావిత చర్మాన్ని శుభ్రంగా మరియు పొడిగా ఉంచండి",
                "వదులైన శుభ్రమైన కాటన్ దుస్తులు ధరించండి",
                "రోజూ స్నానం చేయండి, ఇతరుల తువ్వాళ్లు వాడవద్దు",
                "కొబ్బరి నూనె లేదా క్యా‌లమైన్ లోషన్ రాయండి",
                "గోళ్లతో గిల్లవద్దు, దీనివల్ల ఇన్ఫెక్షన్ పెరుగుతుంది"
            ],
            "when_to_see_doctor": [
                "దద్దుర్లు శరీరం అంతా వేగంగా పాకితే",
                "చర్మంపై చీము పట్టడం లేదా విపరీతమైన నొప్పి ఉంటే",
                "దద్దుర్లతో పాటు జ్వరం వస్తే",
                "వారం రోజులు గడిచినా దురద తగ్గకపోతే"
            ],
            "warning_signs": [
                "ముఖం వాపు, శ్వాసలో ఇబ్బంది లేదా తీవ్రమైన చర్మపు పుండ్లు."
            ],
            "about_medicines": "ఫంగల్ క్రీములను డాక్టర్ లేదా ఫార్మసిస్ట్ సలహాతోనే వాడాలి. సొంతంగా స్టెరాయిడ్ క్రీములు వాడవద్దు.",
            "follow_up_question": "దద్దుర్లు ఏ భాగంలో ఉన్నాయి మరియు గుండ్రటి వలయాల మాదిరిగా ఉన్నాయా?"
        }
    },
    "hygiene": {
        "en": {
            "concern_summary": "Inquiry regarding personal hygiene and infection prevention practices.",
            "possible_explanations": [
                "Microbial transmission prevention through clean habits",
                "Preventing skin and diarrheal infections in rural households"
            ],
            "common_symptoms": [
                "Poor hygiene leads to skin boils, ringworm, diarrhea, and worms"
            ],
            "home_care": [
                "Wash hands thoroughly with soap for 20 seconds before cooking, eating, and after toilet",
                "Keep fingernails trimmed short and clean",
                "Bathe daily with clean water and wear washed, sun-dried clothes",
                "Keep cooked food covered and consume fresh",
                "Sweep household living areas and dispose of garbage properly"
            ],
            "when_to_see_doctor": [
                "Persistent skin boils, spreading fungal patches, or recurring stomach infections",
                "Recurring intestinal worms in household members"
            ],
            "warning_signs": [
                "Spreading skin cellulitis with fever, or persistent dehydration from diarrhea."
            ],
            "about_medicines": "Deworming medications should be taken periodically as advised by community health workers.",
            "follow_up_question": "Are you asking about general household hygiene or managing a specific infection?"
        },
        "hi": {
            "concern_summary": "व्यक्तिगत स्वच्छता एवं संक्रमण से बचाव संबंधी मार्गदर्शन।",
            "possible_explanations": [
                "साफ-सफाई की अच्छी आदतों से कीटाणुओं के फैलाव को रोकना",
                "ग्रामीण क्षेत्रों में दस्त और चर्म रोगों से बचाव"
            ],
            "common_symptoms": [
                "सफाई न रखने से त्वचा के फोड़े-फुंसी, दाद और पेट की बीमारियां होना"
            ],
            "home_care": [
                "खाना पकाने, खाने से पहले और शौच के बाद साबुन से 20 सेकंड हाथ धोएं",
                "नाखून छोटे और साफ रखें",
                "रोजाना साफ पानी से नहाएं और धूप में सुखाए कपड़े पहनें",
                "पके हुए खाने को हमेशा ढक कर रखें",
                "घर और आसपास कचरा जमा न होने दें"
            ],
            "when_to_see_doctor": [
                "लगातार त्वचा पर फोड़े या फंगल इन्फेक्शन बने रहना",
                "पेट में बार-बार कीड़े होना"
            ],
            "warning_signs": [
                "घाव में मवाद के साथ तेज बुखार या गंभीर दस्त।"
            ],
            "about_medicines": "पेट के कीड़े मारने की दवा स्वास्थ्य कार्यकर्ता की सलाह से ही लें।",
            "follow_up_question": "क्या आप सामान्य स्वच्छता के बारे में पूछ रहे हैं या किसी संक्रमण के संबंध में?"
        },
        "te": {
            "concern_summary": "వ్యక్తిగత పరిశుభ్రత మరియు అంటువ్యాధుల నివారణ గురించిన వివరాలు.",
            "possible_explanations": [
                "మంచి అలవాట్ల ద్వారా క్రిములు వ్యాపించకుండా నిరోధించడం",
                "విరేచనాలు మరియు చర్మ వ్యాధుల బారిన పడకుండా ఉండటం"
            ],
            "common_symptoms": [
                "పరిశుభ్రత లోపిస్తే చర్మపు కురుపులు, తామర మరియు కడుపు నొప్పులు రావడం"
            ],
            "home_care": [
                "వంట చేసే ముందు, తినే ముందు మరియు మరుగుదొడ్డి వాడిన తర్వాత సబ్బుతో 20 సెకన్లు చేతులు కడుక్కోండి",
                "గోళ్లను చిన్నగా మరియు శుభ్రంగా ఉంచుకోండి",
                "రోజూ స్నానం చేసి ఎండలో ఆరబెట్టిన దుస్తులు ధరించండి",
                "వండిన ఆహారాన్ని ఎల్లప్పుడూ మూతపెట్టి ఉంచండి",
                "ఇంటి పరిసరాలను శుభ్రంగా ఉంచుకోండి"
            ],
            "when_to_see_doctor": [
                "చర్మంపై తరచుగా కురుపులు రావడం లేదా విరేచనాలు తగ్గకపోవడం",
                "కడుపులో నులిపురుగుల సమస్యలు కొనసాగితే"
            ],
            "warning_signs": [
                "తీవ్రమైన ఇన్ఫెక్షన్, చర్మం ఎర్రబడి జ్వరం రావడం."
            ],
            "about_medicines": "నులిపురుగుల నివారణ మందులను ఆరోగ్య కార్యకర్త సలహాతోనే వాడాలి.",
            "follow_up_question": "మీరు సాధారణ పరిశుభ్రత గురించి అడుగుతున్నారా లేదా ఏదైనా సమస్య ఉందా?"
        }
    },
    "water": {
        "en": {
            "concern_summary": "Inquiry regarding clean drinking water and waterborne disease prevention.",
            "possible_explanations": [
                "Waterborne pathogens (bacteria, amoebae) causing gastrointestinal illness",
                "Contaminated wells, handpumps, or storage tanks"
            ],
            "common_symptoms": [
                "Watery loose stools, stomach cramps, nausea, vomiting, or typhoid fever"
            ],
            "home_care": [
                "Boil drinking water vigorously for at least 1 minute and let it cool naturally",
                "Store drinking water in narrow-mouthed clean vessels with clean covers",
                "Use a clean long-handled ladle to draw water; never dip hands into storage pots",
                "Use chlorine tablets as distributed by local village authorities during rains"
            ],
            "when_to_see_doctor": [
                "Sudden profuse rice-water-like stools (cholera warning - requires urgent medical fluids)",
                "High fever with abdominal pain and step-ladder temperature (typhoid)",
                "Deep yellow urine, pale stools, and yellow eyes (jaundice)"
            ],
            "warning_signs": [
                "Severe dehydration, continuous vomiting, inability to drink fluids, or confusion."
            ],
            "about_medicines": "ORS packets should be used immediately during waterborne loose stools to prevent dehydration.",
            "follow_up_question": "Has anyone in your household fallen ill after drinking from the current water source?"
        },
        "hi": {
            "concern_summary": "स्वच्छ पेयजल और पानी से होने वाली बीमारियों से बचाव की जानकारी।",
            "possible_explanations": [
                "दूषित पानी से पेट और आंतों का संक्रमण",
                "हैंडपंप या कुएं के पानी में कीटाणु होना"
            ],
            "common_symptoms": [
                "पतले दस्त, पेट में मरोड़, उल्टी या मियादी बुखार (टाइफाइड)"
            ],
            "home_care": [
                "पीने के पानी को कम से कम 1 मिनट तक खौलाकर ठंडा करें",
                "पानी को हमेशा साफ और ढके हुए बर्तनों में रखें",
                "पानी निकालने के लिए लंबे हैंडल वाले कलछुल का उपयोग करें, हाथ न डुबोएं",
                "बरसात के मौसम में क्लोरीन की गोलियों का प्रयोग करें"
            ],
            "when_to_see_doctor": [
                "चावल के मांड जैसे सफेद दस्त होना (हैजा की आशंका - तुरंत अस्पताल जाएं)",
                "तेज बुखार के साथ पेट दर्द (टाइफाइड की जांच कराएं)",
                "आंखें पीली पड़ना और गहरा पीला पेशाब आना (पीलिया)"
            ],
            "warning_signs": [
                "अत्यधिक कमजोरी, लगातार उल्टियां और बेहोशी।"
            ],
            "about_medicines": "दस्त होने पर तुरंत ओआरएस का घोल पीना शुरू करें।",
            "follow_up_question": "क्या घर में किसी को दूषित पानी से दस्त या बुखार हुआ है?"
        },
        "te": {
            "concern_summary": "సురక్షిత మంచినీరు మరియు నీటి ద్వారా వచ్చే వ్యాధుల నివారణ వివరాలు.",
            "possible_explanations": [
                "కలుషిత నీటి వల్ల కడుపు మరియు ప్రేగులలో ఇన్ఫెక్షన్ రావడం",
                "బోరుబావి లేదా బావి నీరు కలుషితం కావడం"
            ],
            "common_symptoms": [
                "నీళ్ల విరేచనాలు, కడుపు తిప్పడం, వాంతులు లేదా టైఫాయిడ్ జ్వరం"
            ],
            "home_care": [
                "తాగునీటిని కనీసం 1 నిమిషం పాటు బాగా మరిగించి చల్లార్చండి",
                "నీటిని ఎల్లప్పుడూ మూత ఉన్న శుభ్రమైన పాత్రలలో నిల్వ చేయండి",
                "నీటిని ముంచుకోవడానికి పొడవైన పిడి ఉన్న గరిటెను వాడండి, చేతులు ముంచవద్దు",
                "వర్షాకాలంలో క్లోరిన్ బిళ్లలు వాడండి"
            ],
            "when_to_see_doctor": [
                "గెంజి నీళ్ల లాంటి తెల్లటి విరేచనాలు కావడం (కలరా ప్రమాదం - వెంటనే ఆసుపత్రికి వెళ్లాలి)",
                "కడుపు నొప్పితో కూడిన తీవ్ర జ్వరం (టైఫాయిడ్ పరీక్ష అవసరం)",
                "కళ్ళు పచ్చబడటం, మూత్రం ముదురు పసుపుగా రావడం (కామెర్లు)"
            ],
            "warning_signs": [
                "తీవ్ర డీహైడ్రేషన్, ఆగకుండా వాంతులు కావడం, స్పృహ తగ్గడం."
            ],
            "about_medicines": "విరేచనాలు మొదలైన వెంటనే ఓఆర్ఎస్ తాగడం ప్రారంభించండి.",
            "follow_up_question": "మీ ఇంట్లో ఎవరికైనా ఈ నీరు తాగిన తర్వాత విరేచనాలు అయ్యాయా?"
        }
    },
    "nutrition": {
        "en": {
            "concern_summary": "Inquiry regarding balanced nutrition and healthy everyday eating.",
            "possible_explanations": [
                "Need for balanced micronutrients and dietary variety in daily meals",
                "Insufficient protein or fresh green vegetables in staple diet"
            ],
            "common_symptoms": [
                "Poor dietary balance can cause sluggishness, frequent minor infections, and low stamina"
            ],
            "home_care": [
                "Eat diverse food: whole grains (millets/rice), lentils (dal), and plenty of seasonal vegetables",
                "Include traditional millets (ragi, jowar, bajra) several times a week for superior fiber and minerals",
                "Consume affordable protein sources: roasted chana, peanuts, eggs, curd, and sprouted pulses",
                "Include dark green leafy vegetables like moringa, spinach, and methi weekly",
                "Eat fresh local fruits like guava, papaya, and bananas instead of packaged snacks"
            ],
            "when_to_see_doctor": [
                "Rapid unexplained weight loss or prolonged loss of appetite",
                "Severe physical weakness preventing daily activities",
                "Symptoms of severe vitamin deficiencies such as bleeding gums or night blindness"
            ],
            "warning_signs": [
                "Severe muscle wasting, extreme lethargy, or inability to keep food down."
            ],
            "about_medicines": "Nutritional supplements should be guided by a doctor. Real food sources provide the safest, most sustainable nutrition.",
            "follow_up_question": "Are you seeking guidance on meal planning with local foods, or addressing low stamina?"
        },
        "hi": {
            "concern_summary": "संतुलित दैनिक आहार और पोषण से संबंधित मार्गदर्शन।",
            "possible_explanations": [
                "रोजमर्रा के भोजन में सभी पोषक तत्वों का संतुलन जरूरी होना",
                "भोजन में प्रोटीन या हरी सब्जियों की कमी"
            ],
            "common_symptoms": [
                "संतुलित भोजन न मिलने से सुस्ती, कमजोरी और रोग प्रतिरोधक क्षमता कम होना"
            ],
            "home_care": [
                "भोजन में अनाज (रोटी/चावल), दाल और हरी मौसमी सब्जियों का संतुलन रखें",
                "मोटे अनाज (रागी, ज्वार, बाजरा) को सप्ताह में कई बार शामिल करें",
                "सस्ते प्रोटीन स्रोत अपनाएं: भुना चना, मूंगफली, अंडे, दही और अंकुरित अनाज",
                "मुनगा (सहजन), पालक और मेथी जैसी हरी पत्तेदार सब्जियां खाएं",
                "पैकेटबंद नाश्ते की जगह अमरूद, पपीता और केला जैसे स्थानीय फल खाएं"
            ],
            "when_to_see_doctor": [
                "बिना कारण तेजी से वजन घटना या भूख बिल्कुल न लगना",
                "अत्यधिक शारीरिक कमजोरी जिससे काम न हो सके",
                "मसूड़ों से खून आना या रात में कम दिखना (विटामिन की कमी)"
            ],
            "warning_signs": [
                "अत्यधिक कमजोरी, खाना बिल्कुल न पच पाना या बेहोशी।"
            ],
            "about_medicines": "विटामिन की गोलियां डॉक्टर की सलाह से ही लें। प्राकृतिक भोजन ही सबसे अच्छा पोषण है।",
            "follow_up_question": "क्या आप सामान्य पोषण के बारे में जानना चाहते हैं या कमजोरी महसूस हो रही है?"
        },
        "te": {
            "concern_summary": "సమతుల్య రోజువారీ ఆహారం మరియు పోషకాహారం గురించిన వివరాలు.",
            "possible_explanations": [
                "రోజూ తీసుకునే ఆహారంలో అన్ని పోషకాలు సమతుల్యంగా ఉండటం అవసరం",
                "ఆహారంలో ప్రోటీన్లు లేదా ఆకుకూరల కొరత"
            ],
            "common_symptoms": [
                "పోషకాహార లోపం వల్ల అలసట, బలహీనత మరియు రోగనిరోధక శక్తి తగ్గడం"
            ],
            "home_care": [
                "ఆహారంలో ధాన్యాలు (అన్నం/రొట్టె), పప్పు మరియు తాజా కూరగాయలు ఉండేలా చూసుకోండి",
                "రాగులు, జొన్నలు, సజ్జలు వంటి చిరుధాన్యాలను వారానికి కొన్నిసార్లు తీసుకోండి",
                "చవకైన ప్రోటీన్ వనరులు వాడండి: వేయించిన శనగలు, వేరుశనగలు, గుడ్లు, పెరుగు, మొలకలు",
                "మునగాకు, పాలకూర, తోటకూర వంటి ఆకుకూరలు ఎక్కువగా తినండి",
                "ప్యాకెట్ తినుబండారాల బదులు జామకాయ, బొప్పాయి, అరటిపండ్లు వంటి స్థానిక పండ్లు తినండి"
            ],
            "when_to_see_doctor": [
                "కారణం లేకుండా బరువు వేగంగా తగ్గడం లేదా ఆకలి మందగించడం",
                "రోజువారీ పనులు చేయలేనంత తీవ్ర నీరసం",
                "చిగుళ్ల నుంచి రక్తం కారడం లేదా రేచీకటి లక్షణాలు"
            ],
            "warning_signs": [
                "తీవ్ర నిస్సత్తువ, ఆహారం ఏమాత్రం తీసుకోలేకపోవడం."
            ],
            "about_medicines": "విటమిన్ సప్లిమెంట్లను డాక్టర్ సలహాతోనే వాడాలి. సహజ ఆహారమే అత్యుత్తమమైనది.",
            "follow_up_question": "మీరు సాధారణ పోషకాహార సమాచారం కోసం అడుగుతున్నారా లేదా అలసటగా ఉందా?"
        }
    },
    "sleep": {
        "en": {
            "concern_summary": "Reported difficulty sleeping, insomnia, or restless nights.",
            "possible_explanations": [
                "Stress, mental worry, or tension from daily concerns",
                "Irregular sleep timings or late heavy meals",
                "Excessive screen usage or bright light exposure before bed",
                "Caffeine, strong tea, or bidi/tobacco use in evening"
            ],
            "common_symptoms": [
                "Difficulty falling asleep or waking up frequently",
                "Daytime fatigue, irritability, and poor concentration"
            ],
            "home_care": [
                "Keep a consistent sleep schedule; go to bed and wake up at the same hour",
                "Keep the sleeping area dark, quiet, and well-ventilated",
                "Avoid mobile phones, screens, or bright lights for at least 30 minutes before bed",
                "Avoid tea, coffee, or heavy spicy meals right before bedtime",
                "Practice gentle deep breathing or foot washing with warm water before sleep"
            ],
            "when_to_see_doctor": [
                "Sleeplessness lasting continuously for several weeks",
                "Accompanied by loud choking, gasping, or pauses in breathing during sleep (sleep apnea)",
                "Severe daytime drowsiness causing risk while working or traveling"
            ],
            "warning_signs": [
                "Severe depression, confusion, or disorientation from prolonged sleep deprivation."
            ],
            "about_medicines": "Never take sleeping pills without a doctor's prescription. Sleeping pills cause dependency and should only be evaluated clinically.",
            "follow_up_question": "How long have you had trouble sleeping, and is it difficulty falling asleep or waking up early?"
        },
        "hi": {
            "concern_summary": "नींद न आने या अनिद्रा की परेशानी बताई गई है।",
            "possible_explanations": [
                "मानसिक तनाव, चिंता या अत्यधिक सोच-विचार",
                "सोने का अनियमित समय या रात में देर से भारी भोजन",
                "सोने से पहले मोबाइल स्क्रीन का अधिक इस्तेमाल",
                "शाम को तेज चाय या तंबाकू का सेवन"
            ],
            "common_symptoms": [
                "देर तक करवटें बदलना और नींद न आना",
                "दिन में थकान, चिड़चिड़ापन और सुस्ती रहना"
            ],
            "home_care": [
                "रोजाना एक ही समय पर सोने और जागने का नियम बनाएं",
                "सोने का कमरा शांत, ठंडा और अंधेरा रखें",
                "सोने से 30 मिनट पहले मोबाइल या टीवी देखना बंद कर दें",
                "रात में भारी खाना और चाय-कॉफी से बचें",
                "सोने से पहले पैर धोएं और गहरी सांस लेने का अभ्यास करें"
            ],
            "when_to_see_doctor": [
                "अनिद्रा की समस्या कई हफ्तों से लगातार बनी रहे",
                "सोते समय सांस रुकने या घबराहट से नींद टूटना",
                "दिन में इतना चक्कर या नींद आना कि काम करना कठिन हो"
            ],
            "warning_signs": [
                "अत्यधिक बेचैनी, भ्रम या गंभीर मानसिक तनाव।"
            ],
            "about_medicines": "बिना डॉक्टर की पर्ची के नींद की गोलियां कभी न लें। इनकी लत लग सकती है।",
            "follow_up_question": "यह समस्या कब से है और क्या रात में नींद बार-बार टूटती है?"
        },
        "te": {
            "concern_summary": "నిద్ర పట్టకపోవడం లేదా నిద్రలేమి (ఇన్సోమ్నియా) సమస్య తెలిపారు.",
            "possible_explanations": [
                "మానసిక ఒత్తిడి, ఆలోచనలు లేదా ఆందోళన",
                "నిద్రపోయే సమయాలు సరిగ్గా లేకపోవడం లేదా రాత్రి ఆలస్యంగా భోజనం చేయడం",
                "పడుకునే ముందు మొబైల్ ఫోన్లు ఎక్కువగా చూడటం",
                "సాయంత్రం వేళల్లో టీ లేదా పొగాకు వాడకం"
            ],
            "common_symptoms": [
                "పడుకున్నా వెంటనే నిద్ర పట్టకపోవడం లేదా మాటిమాటికీ మెలకువ రావడం",
                "పగటిపూట విపరీతమైన అలసట మరియు ఏకాగ్రత లేకపోవడం"
            ],
            "home_care": [
                "రోజూ ఒకే సమయానికి పడుకోవడం మరియు మేల్కొనడం అలవాటు చేసుకోండి",
                "గది ప్రశాంతంగా, చీకటిగా మరియు గాలి ఆడేలా ఉంచుకోండి",
                "పడుకోవడానికి 30 నిమిషాల ముందు మొబైల్ స్క్రీన్లు చూడటం ఆపండి",
                "రాత్రిపూట తేలికపాటి ఆహారం మాత్రమే తీసుకోండి",
                "పడుకునే ముందు పాదాలు కడుక్కోవడం మరియు ప్రశాంతంగా శ్వాస తీసుకోవడం అలవాటు చేసుకోండి"
            ],
            "when_to_see_doctor": [
                "వారాల తరబడి నిద్రలేమి సమస్య కొనసాగితే",
                "నిద్రలో శ్వాస ఆడకపోవడం లేదా గురక వల్ల మెలకువ రావడం",
                "పగటిపూట నిద్రమత్తు వల్ల పనులు చేసుకోలేకపోవడం"
            ],
            "warning_signs": [
                "తీవ్ర ఆందోళన, అయోమయం లేదా డిప్రెషన్ లక్షణాలు."
            ],
            "about_medicines": "డాక్టర్ ప్రిస్క్రిప్షన్ లేకుండా నిద్ర మాత్రలు ఎప్పుడూ వాడవద్దు.",
            "follow_up_question": "మీకు నిద్ర సమస్య ఎంత కాలం నుంచి ఉంది? రాత్రిపూట ఆలోచనలు ఎక్కువగా వస్తున్నాయా?"
        }
    },
    "wellness": {
        "en": {
            "concern_summary": "Reported generalized tiredness, low stamina, or asking about wellness.",
            "possible_explanations": [
                "Physical overexertion from daily labor or insufficient rest",
                "Mild dehydration or skipping regular meals",
                "Recovery phase after a viral illness or mild infection"
            ],
            "common_symptoms": [
                "Generalized muscle sluggishness without localized sharp pain",
                "Feeling drained at the end of the day"
            ],
            "home_care": [
                "Ensure at least 7 to 8 hours of restful sound sleep",
                "Drink 8 to 10 glasses of clean water throughout the day",
                "Eat freshly prepared, balanced meals with pulses and vegetables",
                "Take short rest breaks in shaded areas during heavy field labor"
            ],
            "when_to_see_doctor": [
                "Weakness lasting longer than 2 weeks without improvement",
                "Accompanied by persistent fever, swollen lymph nodes, or weight loss",
                "Shortness of breath on minimal exertion"
            ],
            "warning_signs": [
                "Sudden weakness on one side of the face or body (stroke warning), or sudden fainting."
            ],
            "about_medicines": "Avoid taking unprescribed tonic bottles or stimulant pills. Balanced food and rest are the safest restorative measures.",
            "follow_up_question": "How long have you felt tired, and is it after hard physical work?"
        },
        "hi": {
            "concern_summary": "सामान्य कमजोरी, थकान या सुस्ती की शिकायत दर्ज की गई है।",
            "possible_explanations": [
                "अधिक शारीरिक श्रम और पर्याप्त आराम न मिलना",
                "कम पानी पीना या समय पर भोजन न करना",
                "किसी मौसमी बीमारी के बाद की कमजोरी"
            ],
            "common_symptoms": [
                "हाथ-पैरों में हल्का दर्द और काम करने का मन न होना",
                "दिनभर सुस्ती महसूस होना"
            ],
            "home_care": [
                "रोजाना 7 से 8 घंटे की अच्छी और पूरी नींद लें",
                "दिनभर पर्याप्त साफ पानी पिएं",
                "ताजा, घर का बना सुपाच्य भोजन लें",
                "कड़ी धूप में काम करते समय बीच-बीच में छाया में सुस्ताएं"
            ],
            "when_to_see_doctor": [
                "कमजोरी 2 हफ्ते से अधिक समय तक बनी रहे",
                "कमजोरी के साथ बुखार या वजन में भारी गिरावट हो",
                "थोड़ा चलने पर ही सांस फूलने लगे"
            ],
            "warning_signs": [
                "शरीर के एक हिस्से में अचानक कमजोरी (लकवे का संकेत) या चक्कर खाकर गिरना।"
            ],
            "about_medicines": "बिना डॉक्टर की सलाह के कोई टॉनिक या दवा न लें।",
            "follow_up_question": "थकान कितने दिनों से है और क्या यह अधिक शारीरिक काम के बाद होती है?"
        },
        "te": {
            "concern_summary": "సాధారణ నీరసం, అలసట లేదా శక్తి తగ్గడం గురించిన వివరాలు.",
            "possible_explanations": [
                "కఠిన శారీరక శ్రమ మరియు తగినంత విశ్రాంతి లేకపోవడం",
                "తగినంత నీరు తాగకపోవడం లేదా సమయానికి తినకపోవడం",
                "ఇటీవల వచ్చిన జ్వరం లేదా ఇన్ఫెక్షన్ తర్వాత వచ్చే నీరసం"
            ],
            "common_symptoms": [
                "ఒళ్లు నొప్పులు మరియు పనుల పట్ల ఆసక్తి తగ్గడం",
                "రోజంతా నిస్సత్తువగా ఉండటం"
            ],
            "home_care": [
                "రోజుకు కనీసం 7-8 గంటలు ప్రశాంతంగా నిద్రపోండి",
                "రోజంతా పుష్కలంగా మంచినీరు తాగండి",
                "ఇంట్లో వండిన తాజా పోషకాహారం మాత్రమే తినండి",
                "ఎండలో పనిచేసేటప్పుడు మధ్యమధ్యలో నీడలో విశ్రాంతి తీసుకోండి"
            ],
            "when_to_see_doctor": [
                "నీరసం 2 వారాలకు మించి కొనసాగితే",
                "నీరసంతో పాటు జ్వరం లేదా బరువు తగ్గడం ఉంటే",
                "కొద్దిగా నడిచినా ఆయాసం వస్తే"
            ],
            "warning_signs": [
                "శరీరంలో ఒకవైపు ఆకస్మిక బలహీనత లేదా కళ్ళు తిరిగి పడిపోవడం."
            ],
            "about_medicines": "డాక్టర్ సలహా లేకుండా టానిక్కులు లేదా బలవర్ధక మందులు వాడవద్దు.",
            "follow_up_question": "మీకు నీరసం ఎన్ని రోజుల నుంచి ఉంది మరియు శారీరక కష్టం ఎక్కువైందా?"
        }
    }
}

def get_unsupported_topic_response(user_message: str, language: str) -> Dict[str, Any]:
    """
    Returns an honest, respectful explanation when a topic is NOT in the local library,
    directing the user to a clinical professional rather than returning an unrelated answer.
    """
    if language == "te":
        return {
            "concern_summary": f"మీరు అడిగిన అంశం: '{user_message.strip()}'",
            "possible_explanations": [
                "ఈ నిర్దిష్ట ఆరోగ్య అంశం మా స్థానిక ఆఫ్‌లైన్ విద్యా లైబ్రరీలో ప్రస్తుతం అందుబాటులో లేదు.",
                "తప్పుడు లేదా సంబంధం లేని సమాచారం ఇవ్వకుండా ఉండేందుకు, అర్హత కలిగిన వైద్యుడిని సంప్రదించాలని మేము సూచిస్తున్నాము."
            ],
            "common_symptoms": [
                "ఖచ్చితమైన లక్షణాల విశ్లేషణ కోసం క్లినికల్ పరీక్ష అవసరం."
            ],
            "home_care": [
                "స్వచ్ఛమైన కాచి చల్లార్చిన నీరు పుష్కలంగా తాగుతూ ఉండండి",
                "తగినంత శారీరక విశ్రాంతి తీసుకోండి",
                "ఎటువంటి గుర్తు తెలియని ఇంటి మందులు లేదా చిట్కాలను ప్రయత్నించవద్దు"
            ],
            "when_to_see_doctor": [
                "ఖచ్చితమైన వైద్య సలహా కోసం మీ సమీప ప్రాథమిక ఆరోగ్య కేంద్రం (PHC) లేదా కమ్యూనిటీ డాక్టర్‌ను సంప్రదించండి",
                "లక్షణాలు తీవ్రమైతే లేదా అసౌకర్యం పెరిగితే వెంటనే ఆసుపత్రికి వెళ్లండి"
            ],
            "warning_signs": [
                "తీవ్రమైన ఛాతీ నొప్పి, శ్వాస ఆడకపోవడం, తీవ్ర రక్తస్రావం లేదా స్పృహ కోల్పోవడం వంటి అత్యవసర లక్షణాలు ఉంటే 108కి కాల్ చేయండి."
            ],
            "about_medicines": "ఏవైనా మందులు లేదా చికిత్సలు తీసుకునే ముందు ఎల్లప్పుడూ రిజిస్టర్డ్ మెడికల్ ప్రాక్టీషనర్‌ను సంప్రదించండి.",
            "language": "te",
            "source": "local_fallback",
            "is_emergency": False,
            "follow_up_question": "మీకు తలనొప్పి, జ్వరం, దగ్గు, కడుపు నొప్పి లేదా నీరసం వంటి సాధారణ సమస్యలు ఏమైనా ఉన్నాయా?"
        }
    elif language == "hi":
        return {
            "concern_summary": f"आपके द्वारा पूछा गया विषय: '{user_message.strip()}'",
            "possible_explanations": [
                "यह विशिष्ट स्वास्थ्य विषय हमारे स्थानीय शैक्षिक पुस्तकालय में शामिल नहीं है।",
                "गलत या असंबंधित जानकारी देने से बचने के लिए हम योग्य चिकित्सक से मिलने की सलाह देते हैं।"
            ],
            "common_symptoms": [
                "सटीक जानकारी और लक्षणों की जांच के लिए प्रत्यक्ष डॉक्टरी परामर्श आवश्यक है।"
            ],
            "home_care": [
                "स्वच्छ उबला पानी पर्याप्त मात्रा में पिएं",
                "पर्याप्त आराम और अच्छी नींद लें",
                "किसी भी अज्ञात या असुरक्षित घरेलू नुस्खे को न आजमाएं"
            ],
            "when_to_see_doctor": [
                "सटीक जांच और सलाह के लिए अपने निकटतम प्राथमिक स्वास्थ्य केंद्र (PHC) या योग्य डॉक्टर से संपर्क करें",
                "यदि तकलीफ बढ़ रही हो तो बिना देरी किए अस्पताल जाएं"
            ],
            "warning_signs": [
                "सीने में तेज दर्द, सांस लेने में अत्यधिक परेशानी, तेज बुखार या अचानक बेहोशी होने पर तुरंत 108 पर संपर्क करें।"
            ],
            "about_medicines": "किसी भी दवा का सेवन केवल पंजीकृत चिकित्सक की देखरेख में ही करें।",
            "language": "hi",
            "source": "local_fallback",
            "is_emergency": False,
            "follow_up_question": "क्या आपको सिरदर्द, बुखार, खांसी, पेट दर्द या कमजोरी जैसी कोई आम समस्या भी महसूस हो रही है?"
        }
    else:
        return {
            "concern_summary": f"Health question: '{user_message.strip()}'",
            "possible_explanations": [
                "This specific health concern is not covered in our local educational library.",
                "To ensure your safety and avoid inaccurate guesses, we recommend consulting a healthcare clinician."
            ],
            "common_symptoms": [
                "Accurate symptom evaluation requires a clinical assessment and examination."
            ],
            "home_care": [
                "Drink plenty of clean, boiled room-temperature water",
                "Get sufficient physical rest and adequate sleep",
                "Avoid unverified remedies or self-medication"
            ],
            "when_to_see_doctor": [
                "Consult a qualified physician or your nearest Primary Health Centre (PHC) for proper medical advice",
                "Seek medical attention promptly if your symptoms are persistent or worsening"
            ],
            "warning_signs": [
                "Severe chest pain, struggle to breathe, uncontrollable bleeding, or loss of consciousness require immediate emergency care (Call 108 / 112)."
            ],
            "about_medicines": "All medications and prescriptions must be evaluated and prescribed by a licensed clinician.",
            "language": "en",
            "source": "local_fallback",
            "is_emergency": False,
            "follow_up_question": "Are you experiencing any common symptoms such as headache, fever, cough, stomach pain, or fatigue?"
        }

def _topic_scores(message: str) -> List[tuple[str, int]]:
    """Score one best phrase per topic, preventing synonym pile-up."""
    low = re.sub(r"\s+", " ", message.lower()).strip()
    for misspelling, correction in (("headacke", "headache"), ("feaver", "fever"), ("caugh", "cough"), ("stomache", "stomach"), ("diarhea", "diarrhea")):
        low = re.sub(rf"\b{misspelling}\b", correction, low)

    scores = []
    for topic_key, keywords in TOPIC_KEYWORDS.items():
        best_score = 0
        for keyword in keywords:
            phrase = re.sub(r"\s+", " ", keyword.lower()).strip()
            if re.match(r"^[a-zA-Z\s]+$", phrase):
                matched = re.search(r"\b" + re.escape(phrase) + r"\b", low)
            else:
                matched = re.search(re.escape(phrase), low)
            if matched:
                # Prefer specific phrases, but let a second clear symptom survive
                # when the query describes more than one concern.
                best_score = max(best_score, len(phrase) + 5)
        if best_score:
            scores.append((topic_key, best_score))
    return sorted(scores, key=lambda item: item[1], reverse=True)


def match_topic_keys(message: str) -> List[str]:
    """Return the best supported concern and a second co-occurring concern, if clear."""
    scores = _topic_scores(message)
    if not scores:
        return []
    selected = [scores[0][0]]
    selected.extend(key for key, score in scores[1:3] if score >= scores[0][1] * 0.5)
    return selected


def match_topic_key(message: str) -> str:
    """
    Intelligently identifies the best matching topic key using word boundaries
    and keyword scoring, completely preventing false matches on common substrings.
    """
    matches = match_topic_keys(message)
    return matches[0] if matches else "unsupported"


def _combine_topic_guidance(topic_keys: List[str], language: str) -> Dict[str, Any]:
    entries = [KNOWLEDGE_BASE[key][language] for key in topic_keys]
    result = dict(entries[0])
    summary_prefix = {"en": "Also reported: ", "hi": "इसके साथ यह भी बताया गया: ", "te": "ఇవితో పాటు తెలిపిన లక్షణం: "}[language]
    result["concern_summary"] = result["concern_summary"] + " " + summary_prefix + " ".join(entry["concern_summary"] for entry in entries[1:])
    for field in ("possible_explanations", "common_symptoms", "home_care", "when_to_see_doctor", "warning_signs"):
        combined = []
        for entry in entries:
            for value in entry.get(field, []):
                if value not in combined:
                    combined.append(value)
        result[field] = combined[:8]
    result["about_medicines"] = " ".join(dict.fromkeys(entry["about_medicines"] for entry in entries))
    result["follow_up_question"] = next((entry.get("follow_up_question") for entry in entries if entry.get("follow_up_question")), None)
    return result

def get_educational_guidance(message: str, language: str = "en") -> Dict[str, Any]:
    """
    Main fallback handler. Matches user message against knowledge base,
    returning structured educational content in the requested language.
    """
    lang = language.lower() if language.lower() in ["en", "hi", "te"] else "en"

    # Check if message is too brief / empty
    stripped = message.strip()
    if len(stripped) < 4:
        if lang == "te":
            return {
                "concern_summary": "వివరణ చాలా చిన్నదిగా ఉంది.",
                "possible_explanations": ["మరింత స్పష్టమైన సమాచారం లేకుండా సరైన మార్గదర్శకత్వం ఇవ్వలేము."],
                "common_symptoms": [],
                "home_care": ["మీరు ఎలా భావిస్తున్నారో దయచేసి మరికొన్ని వివరాలతో వివరించండి."],
                "when_to_see_doctor": ["మీకు ఏవైనా తీవ్రమైన సమస్యలు ఉంటే వెంటనే వైద్యుడిని సంప్రదించండి."],
                "warning_signs": ["తీవ్ర శ్వాస ఇబ్బంది లేదా ఛాతీ నొప్పి ఉంటే వెంటనే 108కి కాల్ చేయండి."],
                "about_medicines": "మందుల సమాచారం కోసం అర్హత కలిగిన వైద్యుడిని సంప్రదించండి.",
                "language": lang,
                "source": "local_fallback",
                "is_emergency": False,
                "follow_up_question": "మీకు ఏ భాగంలో సమస్యగా ఉంది? తలనొప్పా, జ్వరమా, దగ్గా లేదా కడుపు నొప్పా?"
            }
        elif lang == "hi":
            return {
                "concern_summary": "विवरण बहुत संक्षिप्त है।",
                "possible_explanations": ["अधिक जानकारी के बिना स्पष्ट मार्गदर्शन देना संभव नहीं है।"],
                "common_symptoms": [],
                "home_care": ["कृपया अपने स्वास्थ्य के बारे में कुछ और विस्तार से बताएं।"],
                "when_to_see_doctor": ["किसी भी गंभीर तकलीफ के लिए तुरंत डॉक्टर से मिलें।"],
                "warning_signs": ["सीने में तेज दर्द या सांस लेने में परेशानी होने पर तुरंत आपातकालीन सहायता लें।"],
                "about_medicines": "दवाओं के लिए केवल योग्य डॉक्टर से परामर्श करें।",
                "language": lang,
                "source": "local_fallback",
                "is_emergency": False,
                "follow_up_question": "आपको किस प्रकार की समस्या हो रही है? जैसे सिरदर्द, बुखार, खांसी या पेट दर्द?"
            }
        else:
            return {
                "concern_summary": "Description is very brief.",
                "possible_explanations": ["More details are needed to provide relevant educational guidance."],
                "common_symptoms": [],
                "home_care": ["Please describe your symptoms with a few more words."],
                "when_to_see_doctor": ["Seek clinical care for any severe, persistent, or worsening symptoms."],
                "warning_signs": ["Seek urgent medical attention for severe chest pain, breathlessness, or collapse."],
                "about_medicines": "Prescriptions and drug advice require a qualified doctor.",
                "language": lang,
                "source": "local_fallback",
                "is_emergency": False,
                "follow_up_question": "Could you describe what you are feeling, such as headache, fever, cough, or stomach pain?"
            }

    matched_keys = match_topic_keys(message)

    if matched_keys and all(key in KNOWLEDGE_BASE and lang in KNOWLEDGE_BASE[key] for key in matched_keys):
        data = _combine_topic_guidance(matched_keys, lang) if len(matched_keys) > 1 else KNOWLEDGE_BASE[matched_keys[0]][lang]
        return {
            "concern_summary": data["concern_summary"],
            "possible_explanations": data["possible_explanations"],
            "common_symptoms": data["common_symptoms"],
            "home_care": data["home_care"],
            "when_to_see_doctor": data["when_to_see_doctor"],
            "warning_signs": data["warning_signs"],
            "about_medicines": data["about_medicines"],
            "language": lang,
            "source": "local_fallback",
            "is_emergency": False,
            "follow_up_question": data.get("follow_up_question")
        }

    # Step 2: Try real-time Wikipedia Medical Knowledge Search for any health topic
    try:
        from services.wikipedia_service import build_wikipedia_guidance
        wiki_result = build_wikipedia_guidance(message, lang)
        if wiki_result:
            return wiki_result
    except Exception as e:
        pass

    # Step 3: If unsupported and Wikipedia lookup returned nothing, return friendly follow-up
    return get_unsupported_topic_response(message, lang)
