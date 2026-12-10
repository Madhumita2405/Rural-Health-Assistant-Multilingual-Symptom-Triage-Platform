"""
Rural Health Assistant - Health Topics Data
Comprehensive, verified educational health topics for rural and community health awareness.
Available in English, Telugu, and Hindi.
Strictly free of pregnancy and breastfeeding content.
"""

HEALTH_TOPICS = [
    {
        "id": "headache",
        "title": "Headache (Primary & Tension)",
        "title_hi": "सिरदर्द (सामान्य एवं तनाव सिरदर्द)",
        "title_te": "తలనొప్పి (సాధారణ మరియు ఒత్తిడి తలనొప్పి)",
        "category": "General Health",
        "category_hi": "सामान्य स्वास्थ्य",
        "category_te": "సాధారణ ఆరోగ్యం",
        "short_description": "A very common symptom often linked with stress, lack of sleep, dehydration, or eye strain.",
        "short_description_hi": "अक्सर तनाव, नींद की कमी, पानी की कमी या आंखों पर जोर पड़ने से होने वाला सामान्य लक्षण।",
        "short_description_te": "ఒత్తిడి, నిద్రలేమి, నీరు తక్కువగా తాగడం లేదా కంటి అలసట వల్ల వచ్చే సాధారణ సమస్య.",
        "full_description": "Headaches can range from mild tension around the temples to throbbing pain. Most headaches are temporary and respond well to rest, hydration, and reduced screen or sunlight exposure. However, sudden severe headaches require medical evaluation.",
        "common_symptoms": [
            "Dull aching head pain",
            "Sensation of tightness or pressure across forehead or back of head",
            "Mild sensitivity to bright light or loud noise",
            "Tenderness on scalp, neck, and shoulder muscles"
        ],
        "home_care": [
            "Drink 2 to 3 glasses of clean room-temperature water",
            "Rest in a quiet, dimly lit, and cool room",
            "Apply a cool or warm compress to forehead or neck",
            "Gentle neck and shoulder stretching exercises",
            "Avoid skipping meals and ensure 7-8 hours of sound sleep"
        ],
        "when_to_see_doctor": [
            "Headache described as 'worst headache of your life' (thunderclap onset)",
            "Accompanied by stiff neck, high fever, confusion, or difficulty speaking",
            "Followed by a head injury or fall",
            "Accompanied by weakness, numbness, or loss of vision on one side",
            "Headaches occurring more than 3 times a week continuously"
        ],
        "prevention": [
            "Stay well hydrated throughout the day, especially in hot weather",
            "Maintain regular sleep hours and avoid irregular meal times",
            "Take frequent breaks from screens and near work to prevent eye strain",
            "Practice stress-relief breathing exercises"
        ],
        "icon": "Headphones"
    },
    {
        "id": "fever",
        "title": "Fever & Temperature Management",
        "title_hi": "बुखार और तापमान प्रबंधन",
        "title_te": "జ్వరం మరియు శరీర ఉష్ణోగ్రత నిర్వహణ",
        "category": "Infections",
        "category_hi": "संक्रमण",
        "category_te": "ఇన్‌ఫెక్షన్లు",
        "short_description": "A temporary rise in body temperature, usually an immune response fighting off an infection.",
        "short_description_hi": "शरीर के तापमान में अस्थायी वृद्धि, जो आमतौर पर संक्रमण से लड़ने का प्राकृतिक संकेत है।",
        "short_description_te": "శరీర ఉష్ణోగ్రత పెరగడం, ఇది సాధారణంగా ఇన్‌ఫెక్షన్‌తో పోరాడుతున్న రోగనిరోధక ప్రతిస్పందన.",
        "full_description": "Fever is the body's natural defense mechanism against viral or bacterial infections. Monitoring temperature, maintaining fluid intake, and adequate rest are the main pillars of safe home care.",
        "common_symptoms": [
            "Elevated body temperature above 99.5°F (37.5°C)",
            "Chills and shivering",
            "Sweating and generalized body ache",
            "Loss of appetite and lethargy"
        ],
        "home_care": [
            "Drink plenty of fluids: clean boiled water, ORS, coconut water, or light dal soup",
            "Sponge forehead and neck with clean room-temperature water (do not use ice or cold water)",
            "Wear light, loose-fitting cotton clothing and avoid heavy blankets",
            "Get complete physical rest and eat easy-to-digest porridge or soft rice"
        ],
        "when_to_see_doctor": [
            "Fever exceeding 103°F (39.4°C) or lasting more than 3 continuous days",
            "Accompanied by severe throat pain, difficulty breathing, or chest discomfort",
            "Accompanied by skin rash, constant vomiting, or severe drowsiness",
            "Accompanied by severe shivering chills (get malaria testing)"
        ],
        "prevention": [
            "Wash hands frequently with soap and clean water before eating",
            "Drink only boiled or filtered water",
            "Keep surroundings clean to prevent mosquito and bacterial breeding"
        ],
        "icon": "Thermometer"
    },
    {
        "id": "cough-cold",
        "title": "Cough & Common Cold",
        "title_hi": "खांसी और सामान्य जुकाम",
        "title_te": "దగ్గు మరియు సాధారణ జలుబు",
        "category": "Respiratory",
        "category_hi": "श्वसन तंत्र",
        "category_te": "శ్వాసకోశ ఆరోగ్యం",
        "short_description": "Viral upper respiratory tract infection causing runny nose, sneezing, and throat irritation.",
        "short_description_hi": "वायरस से होने वाला श्वसन संक्रमण जिससे बहती नाक, छींकें और गले में खराश होती है।",
        "short_description_te": "ముక్కు కారడం, తుమ్ములు మరియు గొంతు మంటను కలిగించే సాధారణ వైరల్ ఇన్ఫెక్షన్.",
        "full_description": "The common cold is a self-limiting viral infection of the nose and throat. Antibiotics do not work against viruses and should never be taken without a doctor's prescription. Simple home care provides comfort.",
        "common_symptoms": [
            "Runny or congested nose",
            "Scratchy or sore throat",
            "Frequent sneezing and mild dry cough",
            "Mild fatigue and low-grade warmth"
        ],
        "home_care": [
            "Steam inhalation twice daily with plain boiled water",
            "Warm saline water gargling (half teaspoon salt in warm water) 3 times a day",
            "Warm fluids like ginger tea, tulsi water, or warm turmeric milk",
            "Elevate head with an extra pillow while sleeping to ease congestion",
            "Cover mouth and nose while coughing or sneezing"
        ],
        "when_to_see_doctor": [
            "Cough lasting longer than 2 to 3 weeks (rule out tuberculosis or bronchitis)",
            "Coughing up yellow/green thick phlegm, rust-colored mucus, or blood",
            "Difficulty breathing, wheezing, or whistling sound while breathing",
            "Severe pain in the chest or persistent ear pain"
        ],
        "prevention": [
            "Practice respiratory hygiene by sneezing into elbows or clean tissues",
            "Avoid sharing personal towels, utensils, or handkerchiefs",
            "Wash hands with soap after being in crowded public areas"
        ],
        "icon": "Wind"
    },
    {
        "id": "dehydration",
        "title": "Dehydration & Fluid Balance",
        "title_hi": "निर्जलीकरण और पानी की कमी",
        "title_te": "డీహైడ్రేషన్ మరియు శరీర ద్రవాల సమతుల్యత",
        "category": "Emergency & First Aid",
        "category_hi": "प्राथमिक चिकित्सा",
        "category_te": "ప్రథమ చికిత్స",
        "short_description": "Loss of body fluids and electrolytes, very common during hot summer weather, vomiting, or diarrhea.",
        "short_description_hi": "शरीर में पानी और इलेक्ट्रोलाइट्स की कमी, जो गर्मी, उल्टी या दस्त के दौरान आम है।",
        "short_description_te": "ఎండ తీవ్రత, వాంతులు లేదా విరేచనాల సమయంలో శరీరంలో నీరు మరియు లవణాలు తగ్గడం.",
        "full_description": "Dehydration happens when your body loses more fluids than you take in. In rural communities and hot climates, dehydration is a primary risk during summer labor, agricultural work, and acute diarrhea.",
        "common_symptoms": [
            "Extreme thirst and dry mouth or cracked lips",
            "Dark yellow or amber-colored urine, or urinating very infrequently",
            "Dizziness, lightheadedness when standing up quickly",
            "Fatigue, sunken eyes, and dry skin"
        ],
        "home_care": [
            "Drink Oral Rehydration Solution (ORS) in sips frequently",
            "If commercial ORS is unavailable: mix 6 level teaspoons sugar + 1/2 teaspoon salt in 1 liter clean water",
            "Drink tender coconut water, diluted buttermilk (chaas/majjiga), or rice kanji",
            "Rest in shaded, well-ventilated areas away from direct sun"
        ],
        "when_to_see_doctor": [
            "Inability to keep any liquids down due to continuous vomiting",
            "Confusion, extreme lethargy, fainting, or rapid weak pulse",
            "No urination for more than 8 hours in adults",
            "Cold extremities or weak rapid pulse"
        ],
        "prevention": [
            "Always carry boiled drinking water while working in fields or traveling",
            "Avoid prolonged direct exposure to midday sun (12 PM to 3:30 PM)",
            "Start oral fluids immediately at the first sign of loose motions"
        ],
        "icon": "Droplets"
    },
    {
        "id": "anemia",
        "title": "Anemia (Iron Deficiency Awareness)",
        "title_hi": "एनीमिया (खून की कमी की जागरूकता)",
        "title_te": "రక్తహీనత (ఐరన్ లోపం అవగాహన)",
        "category": "Nutrition & Blood",
        "category_hi": "पोषण एवं रक्त",
        "category_te": "పోషకాహారం మరియు రక్తం",
        "short_description": "A condition where blood lacks sufficient healthy red blood cells or hemoglobin, leading to chronic weakness.",
        "short_description_hi": "रक्त में हीमोग्लोबिन या स्वस्थ लाल रक्त कोशिकाओं की कमी, जिससे लगातार कमजोरी बनी रहती है।",
        "short_description_te": "రక్తంలో హిమోగ్లోబిన్ తక్కువగా ఉండటం వల్ల నిరంతరం నీరసం మరియు అలసట రావడం.",
        "full_description": "Anemia results from inadequate iron, folic acid, or vitamin B12 in regular meals, or intestinal worm infestations. It impairs daily energy levels, physical stamina, and cognitive focus.",
        "common_symptoms": [
            "Constant extreme tiredness and weakness",
            "Pale skin, pale inner eyelids, nails, and pale tongue",
            "Shortness of breath on mild exertion or climbing stairs",
            "Brittle nails, dizziness, and cold hands and feet"
        ],
        "home_care": [
            "Eat locally available iron-rich greens: drumstick leaves (moringa), spinach, fenugreek greens",
            "Include jaggery (gud/bellam), roasted chana, sesame seeds, and dates/raisins in daily diet",
            "Consume Vitamin C rich foods (amla, lemon, guava) with meals to boost iron absorption",
            "Cook in traditional cast iron utensils where possible",
            "Avoid drinking strong tea or coffee immediately after meals as it blocks iron absorption"
        ],
        "when_to_see_doctor": [
            "Severe fatigue making normal daily work impossible",
            "Shortness of breath even when resting, or irregular heartbeat / palpitations",
            "Extreme dizziness or frequent fainting spells",
            "Periodic deworming consultation at your nearest Primary Health Centre (PHC)"
        ],
        "prevention": [
            "Periodic deworming with albendazole as guided by local health workers",
            "Diverse balanced diet with fresh dark green leafy vegetables and pulses",
            "Annual hemoglobin checks at local health camps or dispensary"
        ],
        "icon": "Heart"
    },
    {
        "id": "digestive-discomfort",
        "title": "Digestive Discomfort & Acidity",
        "title_hi": "पाचन संबंधी असुविधा और एसिडिटी",
        "title_te": "జీర్ణ సమస్యలు మరియు అసిడిటీ",
        "category": "Gastrointestinal",
        "category_hi": "पाचन तंत्र",
        "category_te": "జీర్ణకోశ ఆరోగ్యం",
        "short_description": "Bloating, gas, heartburn, or indigestion often caused by irregular meal timings, spicy food, or poor water hygiene.",
        "short_description_hi": "पेट फूलना, गैस, सीने में जलन या अपच, जो अक्सर अनियमित भोजन या बहुत मसालेदार खाने से होता है।",
        "short_description_te": "కడుపు ఉబ్బరం, గ్యాస్, గుండెల్లో మంట లేదా అజీర్ణం, ఇవి సమయానికి ఆహారం తీసుకోకపోవడం వల్ల రావచ్చు.",
        "full_description": "Mild stomach discomfort is common and usually resolves with mindful eating habits, adequate hydration, and simple dietary adjustments. It is important to separate mild acidity from severe abdominal emergencies.",
        "common_symptoms": [
            "Burning sensation in the chest or upper abdomen (heartburn)",
            "Feeling uncomfortably full after normal meals",
            "Excessive burping, bloating, or mild stomach rumbling",
            "Mild nausea without continuous vomiting"
        ],
        "home_care": [
            "Eat smaller, frequent meals instead of heavy solitary meals",
            "Sip warm water or water infused with boiled cumin seeds (jeera water)",
            "Drink fresh buttermilk with a pinch of roasted cumin and rock salt",
            "Avoid lying down immediately after eating; wait at least 2 hours before bed",
            "Reduce intake of excessively oily, stale, or highly spicy fried foods"
        ],
        "when_to_see_doctor": [
            "Severe, sharp, or sudden stabbing abdominal pain that worsens rapidly",
            "Vomiting blood or passing black, tarry stools",
            "Unexplained rapid weight loss or difficulty swallowing food",
            "Abdominal pain accompanied by yellowing of eyes (jaundice)"
        ],
        "prevention": [
            "Eat at fixed times every day and chew food slowly and thoroughly",
            "Maintain clean drinking water habits to prevent intestinal parasites",
            "Avoid smoking, gutkha, and excessive alcohol consumption"
        ],
        "icon": "Sparkles"
    },
    {
        "id": "diabetes-awareness",
        "title": "Diabetes Awareness & Lifestyle Guidance",
        "title_hi": "मधुमेह (डायबिटीज) जागरूकता एवं जीवनशैली",
        "title_te": "మధుమేహం (డయాబెటిస్) అవగాహన మరియు జీవనశైలి",
        "category": "Chronic Diseases",
        "category_hi": "दीर्घकालिक रोग",
        "category_te": "దీర్ఘకాలిక వ్యాధులు",
        "short_description": "Understanding high blood sugar levels, recognizing subtle warning signs, and maintaining a healthy lifestyle.",
        "short_description_hi": "रक्त में शर्करा (शुगर) के उच्च स्तर को समझना, लक्षणों को पहचानना और स्वस्थ जीवनशैली अपनाना।",
        "short_description_te": "రక్తంలో చక్కెర స్థాయిలు పెరగడం, లక్షణాలను గుర్తించడం మరియు ఆరోగ్యకరమైన జీవనశైలిని పాటించడం.",
        "full_description": "Diabetes is a chronic condition where the body cannot produce enough insulin or effectively use the insulin it makes. Early detection through simple blood tests at local health centers prevents severe complications in the heart, eyes, kidneys, and feet.",
        "common_symptoms": [
            "Excessive thirst and frequent urination, especially at night",
            "Unexplained weight loss despite normal or increased hunger",
            "Slow-healing cuts, wounds, or sores",
            "Blurry vision and frequent skin or fungal infections"
        ],
        "home_care": [
            "Engage in at least 30 minutes of brisk walking or physical work daily",
            "Replace refined white rice and sugary sweets with whole grains, millets (ragi, jowar, bajra)",
            "Eat plenty of fresh vegetables, bitter gourd (karela), methi leaves, and legumes",
            "Inspect feet daily for small cuts, blisters, or cracking",
            "Take prescribed medications on time and never alter dosages without consulting your doctor"
        ],
        "when_to_see_doctor": [
            "Fruity-smelling breath, deep rapid breathing, or severe nausea (medical emergency)",
            "Any non-healing sore or black discoloration on feet or toes",
            "Sudden blurry vision or loss of sensation in feet",
            "Get regular fasting and post-meal blood sugar checks every 3 months"
        ],
        "prevention": [
            "Maintain a healthy body weight through daily physical movement",
            "Limit sugar, sweetened beverages, packaged snacks, and sweets",
            "Schedule annual health checkups if you are above 30 years of age"
        ],
        "icon": "Activity"
    },
    {
        "id": "hypertension",
        "title": "High Blood Pressure (Hypertension) Awareness",
        "title_hi": "उच्च रक्तचाप (हाई ब्लड प्रेशर) जागरूकता",
        "title_te": "అధిక రక్తపోటు (హై బీపీ) అవగాహన",
        "category": "Chronic Diseases",
        "category_hi": "दीर्घकालिक रोग",
        "category_te": "దీర్ఘకాలిక వ్యాధులు",
        "short_description": "A silent condition where blood pushes against artery walls with consistently high pressure.",
        "short_description_hi": "एक शांत स्थिति जिसमें धमनियों में रक्त का दबाव लगातार अधिक बना रहता है।",
        "short_description_te": "రక్తనాళాలలో ఒత్తిడి నిరంతరం ఎక్కువగా ఉండే సమస్య. దీనిని నిశ్శబ్ద వ్యాధి అంటారు.",
        "full_description": "Hypertension is often called the 'silent killer' because it usually produces no noticeable symptoms until organ damage occurs. Routine blood pressure measurement at your local PHC or dispensary is vital.",
        "common_symptoms": [
            "Often completely symptomless in early and moderate stages",
            "Occasional morning headaches or neck tension",
            "Occasional dizziness or nosebleeds when blood pressure is extremely high",
            "Shortness of breath on walking uphill or climbing steps"
        ],
        "home_care": [
            "Significantly cut down table salt and salty foods like pickles (achaar/ooragaya) and papads",
            "Walk briskly for 30 minutes 5 days a week",
            "Include potassium-rich foods like bananas, green leafy vegetables, and coconut water",
            "Practice relaxation techniques and deep diaphragmatic breathing",
            "Avoid tobacco, bidi, cigarettes, and alcohol"
        ],
        "when_to_see_doctor": [
            "Sudden chest pain, pressure, or tightness spreading to jaw or left arm (Call emergency immediately)",
            "Sudden severe headache accompanied by blurred vision or confusion",
            "Sudden weakness or numbness in face, arm, or leg (possible stroke sign)",
            "Have your blood pressure checked at least twice a year"
        ],
        "prevention": [
            "Keep daily salt intake below 1 level teaspoon (5 grams)",
            "Maintain healthy body weight and avoid sedentary habits",
            "Manage stress through regular rest and community activities"
        ],
        "icon": "Heart"
    },
    {
        "id": "personal-hygiene",
        "title": "Personal Hygiene & Infection Prevention",
        "title_hi": "व्यक्तिगत स्वच्छता एवं संक्रमण से बचाव",
        "title_te": "వ్యక్తిగత పరిశుభ్రత మరియు ఇన్‌ఫెక్షన్ల నివారణ",
        "category": "Community Health",
        "category_hi": "सामुदायिक स्वास्थ्य",
        "category_te": "సామాజిక ఆరోగ్యం",
        "short_description": "Fundamental daily hygiene practices that stop infectious diseases from spreading across households.",
        "short_description_hi": "दैनिक स्वच्छता की बुनियादी आदतें जो घरों और गांवों में संक्रामक रोगों को फैलने से रोकती हैं।",
        "short_description_te": "ఇళ్లలో మరియు గ్రామాల్లో అంటువ్యాధులు వ్యాపించకుండా నిరోధించే రోజువారీ పరిశుభ్రత అలవాట్లు.",
        "full_description": "Good hygiene is the most cost-effective healthcare intervention. Proper handwashing, sanitary disposal of waste, and nail hygiene save countless lives from diarrheal and respiratory illnesses.",
        "common_symptoms": [
            "Poor hygiene contributes to recurring boils, skin fungus, worms, and stomach infections"
        ],
        "home_care": [
            "Wash hands thoroughly with soap for at least 20 seconds before cooking, before eating, and after using toilet",
            "Keep fingernails trimmed short and clean",
            "Bathe daily with clean water and wear washed, sun-dried clothing",
            "Store cooked food covered and consume within safe hours",
            "Maintain clean living areas and sweep floors regularly"
        ],
        "when_to_see_doctor": [
            "Persistent skin infections, spreading ringworm, or pus-filled abscesses",
            "Recurring worm infections in family members",
            "Eye redness with thick discharge (conjunctivitis)"
        ],
        "prevention": [
            "Promote 100% toilet usage and stop open defecation",
            "Teach children the proper steps of handwashing with soap",
            "Sun-dry bedding, mattresses, and clothes regularly to kill mites"
        ],
        "icon": "ShieldCheck"
    },
    {
        "id": "mosquito-prevention",
        "title": "Mosquito-Borne Disease Prevention (Dengue, Malaria)",
        "title_hi": "मच्छर जनित रोग रोकथाम (डेंगू, मलेरिया)",
        "title_te": "దోమల ద్వారా వ్యాపించే వ్యాధుల నివారణ (డెంగ్యూ, మలేరియా)",
        "category": "Infections",
        "category_hi": "संक्रमण",
        "category_te": "ఇన్‌ఫెక్షన్లు",
        "short_description": "Preventing mosquito breeding and recognizing symptoms of malaria, dengue, and chikungunya.",
        "short_description_hi": "मच्छरों के पनपने को रोकना और मलेरिया, डेंगू व चिकनगुनिया के लक्षणों को पहचानना।",
        "short_description_te": "దోమల పెరుగుదలను అరికట్టడం మరియు మలేరియా, డెంగ్యూ లక్షణాలను సకాలంలో గుర్తించడం.",
        "full_description": "Mosquitoes transmit dangerous pathogens causing high fever, joint pain, and bleeding complications. Stagnant water around homes is the primary breeding site.",
        "common_symptoms": [
            "Sudden high fever with intense shivering (chills in malaria)",
            "Severe pain behind the eyes, intense backache, and joint pain (breakbone fever in dengue)",
            "Tiny red spots or rash appearing on the skin",
            "Extreme physical exhaustion and nausea"
        ],
        "home_care": [
            "Drink plenty of fluids (coconut water, ORS, fresh soups) to maintain hydration",
            "Rest completely under a mosquito net to prevent infecting other household members",
            "Wear long-sleeved clothes and full trousers, especially at dawn and dusk",
            "Never self-medicate with aspirin or ibuprofen as they increase bleeding risks in dengue"
        ],
        "when_to_see_doctor": [
            "High fever with severe chills lasting more than 24 hours (get a malaria blood slide or rapid test)",
            "Bleeding from gums, nose, or tiny blood spots under skin (critical dengue sign)",
            "Persistent severe vomiting or intense abdominal pain",
            "Extreme dizziness or cold clammy skin"
        ],
        "prevention": [
            "Empty water from coolers, tires, coconut shells, and broken pots once a week (Dry Day observance)",
            "Keep water storage tanks and drums tightly covered with lids or fine mesh",
            "Sleep inside insecticide-treated bed nets (ITNs)",
            "Cooperate with local village health workers during spraying operations"
        ],
        "icon": "Bug"
    },
    {
        "id": "clean-water",
        "title": "Clean Drinking Water & Safe Sanitation",
        "title_hi": "स्वच्छ पेयजल एवं सुरक्षित स्वच्छता",
        "title_te": "సురక్షిత మంచినీరు మరియు పారిశుధ్యం",
        "category": "Community Health",
        "category_hi": "सामुदायिक स्वास्थ्य",
        "category_te": "సామాజిక ఆరోగ్యం",
        "short_description": "Safe drinking water purification methods and safeguarding water sources from contamination.",
        "short_description_hi": "पीने के पानी को शुद्ध करने के तरीके और जल स्रोतों को दूषित होने से बचाना।",
        "short_description_te": "తాగునీటిని శుద్ధి చేసే పద్ధతులు మరియు నీటి వనరులను కలుషితం కాకుండా కాపాడుకోవడం.",
        "full_description": "Waterborne diseases such as cholera, typhoid, hepatitis A, and dysentery are preventable through boiling, filtering, and chlorination of community water supplies.",
        "common_symptoms": [
            "Contaminated water causes watery loose stools, typhoid fever, stomach cramps, and jaundice"
        ],
        "home_care": [
            "Boil drinking water vigorously for at least 1 minute and let it cool naturally",
            "Store drinking water in narrow-mouthed clean vessels with clean covers",
            "Use a ladle with a long handle to draw water; never dip hands directly into the storage pot",
            "Use chlorine tablets (halazone) as distributed by village panchayat during monsoons"
        ],
        "when_to_see_doctor": [
            "Sudden profuse rice-water-like stools (cholera warning - requires urgent medical IV fluids)",
            "High fever with stomach pain and step-ladder temperature rise (typhoid)",
            "Deep yellow urine and pale stools with yellow eyes"
        ],
        "prevention": [
            "Keep cattle, washing of clothes, and bathing at least 30 meters away from handpumps and wells",
            "Keep garbage disposal pits away from ground water sources",
            "Clean home water storage containers weekly"
        ],
        "icon": "Waves"
    },
    {
        "id": "skin-health",
        "title": "Common Skin Concerns & Rashes",
        "title_hi": "सामान्य त्वचा समस्याएं एवं चकत्ते",
        "title_te": "సాధారణ చర్మ సమస్యలు మరియు దద్దుర్లు",
        "category": "Dermatology",
        "category_hi": "त्वचा रोग",
        "category_te": "చర్మ ఆరోగ్యం",
        "short_description": "Recognizing heat rash, fungal ringworm, eczema, and skin irritation caused by sweat, dust, or farm allergens.",
        "short_description_hi": "घमौरियां, दाद-खाज (फंगल इन्फेक्शन), एक्जिमा और धूल-पसीने से होने वाली त्वचा की जलन की पहचान।",
        "short_description_te": "చెమటకాయలు, తామర (ఫంగల్ ఇన్ఫెక్షన్), ఎగ్జిమా మరియు దుమ్ము వల్ల వచ్చే చర్మపు దురదలు.",
        "full_description": "In agricultural and humid rural settings, prolonged damp clothing, field dust, and heat frequently cause fungal infections (ringworm), prickly heat, and contact dermatitis. Simple hygiene and ventilation prevent severe flare-ups.",
        "common_symptoms": [
            "Red, circular, itchy patches with raised borders (fungal ringworm)",
            "Tiny prickling red bumps across back, neck, or chest (heat rash)",
            "Intense itching that worsens at night or after sweating",
            "Dry, peeling, or cracked skin on hands and feet"
        ],
        "home_care": [
            "Keep affected skin clean, completely dry, and well-ventilated",
            "Wear loose, clean, washed cotton clothing and avoid synthetic fabrics",
            "Bathe with mild soap and dry gently with a clean towel; do not share towels",
            "Apply pure coconut oil or calamine lotion for mild soothing of dry irritation",
            "Avoid scratching as it causes secondary bacterial infections"
        ],
        "when_to_see_doctor": [
            "Rash spreading rapidly across large areas of the body",
            "Skin showing yellow crusting, pus discharge, or intense warmth/swelling (bacterial infection)",
            "Rash accompanied by fever or painful blisters",
            "Severe itching unresponsive to basic cleanliness for over a week"
        ],
        "prevention": [
            "Change out of sweaty clothes immediately after field work",
            "Wash and sun-dry work clothes regularly",
            "Avoid walking barefoot in damp soil or cattle sheds"
        ],
        "icon": "Sparkles"
    },
    {
        "id": "general-nutrition",
        "title": "Balanced Daily Nutrition & Healthy Eating",
        "title_hi": "संतुलित दैनिक आहार और पोषण",
        "title_te": "సమతుల్య రోజువారీ పోషకాహారం",
        "category": "Nutrition & Wellness",
        "category_hi": "पोषण एवं तंदुरुस्ती",
        "category_te": "పోషకాహారం మరియు ఆరోగ్యం",
        "short_description": "Everyday nutritional guidance using locally accessible grains, pulses, green leafy vegetables, and seasonal fruits.",
        "short_description_hi": "स्थानीय अनाजों, दालों, हरी पत्तेदार सब्जियों और मौसमी फलों से भरपूर संतुलित दैनिक आहार।",
        "short_description_te": "స్థానికంగా లభించే ధాన్యాలు, పప్పులు, ఆకుకూరలు మరియు పండ్లతో సమతుల్య ఆహార మార్గదర్శకాలు.",
        "full_description": "Proper nutrition maintains energy for daily physical labor, strengthens immune resistance against infections, and prevents chronic illnesses. Diverse meals do not require expensive foods; locally grown millets, pulses, and greens offer superior nutritional value.",
        "common_symptoms": [
            "Poor nutrition leads to constant lethargy, frequent seasonal colds, brittle hair, and poor muscle stamina"
        ],
        "home_care": [
            "Eat a diverse plate: one portion grain (millet/rice), one portion dal/lentils, and two portions seasonal vegetables",
            "Include traditional millets (ragi, jowar, bajra) several times a week for higher fiber and minerals",
            "Consume affordable proteins: roasted chana, peanuts, eggs, curd, and sprouts",
            "Eat fresh local fruits like papaya, guava, and bananas instead of packaged processed snacks",
            "Drink plenty of clean water throughout the day"
        ],
        "when_to_see_doctor": [
            "Unexplained rapid weight loss or persistent loss of appetite",
            "Extreme physical weakness preventing daily activities",
            "Severe vitamin deficiency symptoms like night blindness or bleeding gums"
        ],
        "prevention": [
            "Avoid processed packaged junk snacks and excessively sugary drinks",
            "Wash raw vegetables thoroughly with clean water before cooking",
            "Eat meals at regular fixed hours"
        ],
        "icon": "Activity"
    }
]

def get_all_topics():
    """Return all health topics."""
    return HEALTH_TOPICS

def get_topic_by_id(topic_id: str):
    """Find a specific health topic by ID."""
    for topic in HEALTH_TOPICS:
        if topic["id"].lower() == topic_id.lower():
            return topic
    return None
