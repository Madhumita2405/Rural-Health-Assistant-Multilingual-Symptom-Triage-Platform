import React, { useState, useEffect, useMemo } from 'react';
import { 
  Search, 
  Filter, 
  BookOpen, 
  X, 
  Stethoscope, 
  Sparkles, 
  ShieldCheck, 
  CheckCircle2, 
  ArrowRight
} from 'lucide-react';
import { TRANSLATIONS } from '../translations';
import { getHealthTopics } from '../services/api';

// Fallback sample data in case backend is offline
const LOCAL_SAMPLE_TOPICS = [
  {
    id: "headache",
    title: "Headache (Primary & Tension)",
    title_hi: "सिरदर्द (सामान्य एवं तनाव सिरदर्द)",
    title_te: "తలనొప్పి (సాధారణ మరియు ఒత్తిడి తలనొప్పి)",
    category: "General Health",
    short_description: "A very common symptom often linked with stress, lack of sleep, dehydration, or eye strain.",
    short_description_hi: "अक्सर तनाव, नींद की कमी, पानी की कमी या आंखों पर जोर पड़ने से होने वाला सामान्य लक्षण।",
    short_description_te: "ఒత్తిడి, నిద్రలేమి, నీరు తక్కువగా తాగడం లేదా కంటి అలసట వల్ల వచ్చే సాధారణ సమస్య.",
    full_description: "Headaches can range from mild tension around the temples to throbbing pain. Most headaches are temporary and respond well to rest, hydration, and reduced screen or sunlight exposure.",
    common_symptoms: ["Dull aching head pain", "Tightness across forehead or back of head", "Mild sensitivity to glare", "Tenderness on neck muscles"],
    home_care: ["Drink 2 to 3 glasses of clean room-temperature water", "Rest in a quiet, cool room", "Apply a cool compress across forehead", "Avoid skipping meals"],
    when_to_see_doctor: ["Sudden thunderclap severe pain", "Headache with stiff neck or high fever", "Headache after injury"],
    prevention: ["Stay well hydrated", "Ensure 7-8 hours sound sleep", "Take regular breaks from bright mobile screens"],
    icon: "Headphones"
  },
  {
    id: "fever",
    title: "Fever & Temperature Management",
    title_hi: "बुखार और तापमान प्रबंधन",
    title_te: "జ్వరం మరియు శరీర ఉష్ణోగ్రత నిర్వహణ",
    category: "Infections",
    short_description: "A temporary rise in body temperature, usually an immune response fighting off an infection.",
    short_description_hi: "शरीर के तापमान में अस्थायी वृद्धि, जो आमतौर पर संक्रमण से लड़ने का प्राकृतिक संकेत है।",
    short_description_te: "శరీర ఉష్ణోగ్రత పెరగడం, ఇది సాధారణంగా ఇన్‌ఫెక్షన్‌తో పోరాడుతున్న రోగనిరోధక ప్రతిస్పందన.",
    full_description: "Fever is the body's natural defense mechanism against viral or bacterial infections. Monitoring temperature, maintaining fluid intake, and adequate rest are the main pillars of safe home care.",
    common_symptoms: ["Elevated temperature above 99.5°F", "Chills and shivering", "Body aches", "Lethargy"],
    home_care: ["Drink boiled water, ORS, tender coconut water", "Sponge forehead and neck with clean room-temperature water", "Wear loose cotton clothes", "Complete bed rest"],
    when_to_see_doctor: ["Fever lasting over 3 days", "Temperature above 103°F (39.4°C)", "Severe shivering (chills)", "Breathing difficulty or rash"],
    prevention: ["Frequent handwashing with soap", "Drink clean filtered or boiled water", "Prevent stagnant water near homes"],
    icon: "Thermometer"
  },
  {
    id: "cough-cold",
    title: "Cough & Common Cold",
    title_hi: "खांसी और सामान्य जुकाम",
    title_te: "దగ్గు మరియు సాధారణ జలుబు",
    category: "Respiratory",
    short_description: "Viral upper respiratory tract infection causing runny nose, sneezing, and throat irritation.",
    short_description_hi: "वायरस से होने वाला श्वसन संक्रमण जिससे बहती नाक, छींकें और गले में खराश होती है।",
    short_description_te: "ముక్కు కారడం, తుమ్ములు మరియు గొంతు మంటను కలిగించే సాధారణ వైరల్ ఇన్ఫెక్షన్.",
    full_description: "The common cold is a self-limiting viral infection of the upper respiratory tract. Antibiotics do not cure viral colds and safe home care provides comfort.",
    common_symptoms: ["Runny or blocked nose", "Sore throat", "Frequent sneezing", "Mild dry or loose cough"],
    home_care: ["Steam inhalation twice daily", "Warm salt water gargle (3 times daily)", "Warm ginger-tulsi tea or warm milk with turmeric", "Adequate rest"],
    when_to_see_doctor: ["Cough persisting beyond 2-3 weeks", "Coughing up rust-colored phlegm or blood", "Wheezing or difficulty breathing"],
    prevention: ["Cover mouth while coughing", "Wash hands regularly", "Avoid sharing personal towels or utensils"],
    icon: "Wind"
  },
  {
    id: "dehydration",
    title: "Dehydration & Fluid Balance",
    title_hi: "निर्जलीकरण और पानी की कमी",
    title_te: "డీహైడ్రేషన్ మరియు శరీర ద్రవాల సమతుల్యత",
    category: "Emergency & First Aid",
    short_description: "Loss of body fluids and electrolytes, very common during hot summer weather, vomiting, or diarrhea.",
    short_description_hi: "शरीर में पानी और इलेक्ट्रोलाइट्स की कमी, जो गर्मी, उल्टी या दस्त के दौरान आम है।",
    short_description_te: "ఎండ తీవ్రత, వాంతులు లేదా విరేచనాల సమయంలో శరీరంలో నీరు మరియు లవణాలు తగ్గడం.",
    full_description: "Dehydration occurs when the body loses more fluid than is consumed. In hot rural environments, agricultural workers and children with diarrhea are at high risk.",
    common_symptoms: ["Intense thirst and parched lips", "Dark yellow urine or infrequent urination", "Dizziness upon standing", "Fatigue"],
    home_care: ["Sip ORS solution frequently", "Tender coconut water, buttermilk (chaas/majjiga)", "Rest in shaded ventilated areas"],
    when_to_see_doctor: ["Persistent vomiting preventing fluid intake", "No urination for 8 hours in adults or 6 hours in infants", "Confusion or fainting"],
    prevention: ["Always carry boiled drinking water to fields", "Avoid direct midday sun", "Begin oral rehydration immediately during loose stools"],
    icon: "Droplets"
  },
  {
    id: "anemia",
    title: "Anemia (Iron Deficiency Awareness)",
    title_hi: "एनीमिया (खून की कमी की जागरूकता)",
    title_te: "రక్తహీనత (ఐరన్ లోపం అవగాహన)",
    category: "Nutrition & Blood",
    short_description: "A condition where blood lacks sufficient healthy red blood cells or hemoglobin, widespread among rural women and children.",
    short_description_hi: "रक्त में हीमोग्लोबिन या स्वस्थ लाल रक्त कोशिकाओं की कमी, विशेष रूप से महिलाओं और बच्चों में।",
    short_description_te: "రక్తంలో హిమోగ్లోబిన్ తక్కువగా ఉండటం, ముఖ్యంగా గ్రామీణ మహిళలు మరియు పిల్లలలో సాధారణం.",
    full_description: "Anemia results from inadequate iron, folic acid, vitamin B12, or chronic intestinal parasites. It impairs daily energy and health.",
    common_symptoms: ["Chronic fatigue and weakness", "Pale inner eyelids, tongue, and nail beds", "Shortness of breath on light walking", "Cold hands and feet"],
    home_care: ["Eat moringa (drumstick) leaves, spinach, and methi", "Include jaggery (gud/bellam) and roasted chana", "Consume Vitamin C foods (amla, lemon, guava) to boost absorption", "Avoid tea directly after meals"],
    when_to_see_doctor: ["Severe breathlessness even at rest", "Extreme weakness interfering with daily life", "Chest pain or irregular heartbeat"],
    prevention: ["Regular deworming guided by local health workers", "Balanced diverse diet with green vegetables and lentils", "Annual hemoglobin screening"],
    icon: "Heart"
  },
  {
    id: "digestive-discomfort",
    title: "Digestive Discomfort & Acidity",
    title_hi: "पाचन संबंधी असुविधा और एसिडिटी",
    title_te: "జీర్ణ సమస్యలు మరియు అసిడిటీ",
    category: "Gastrointestinal",
    short_description: "Bloating, gas, heartburn, or indigestion often caused by irregular meal timings, spicy food, or poor water hygiene.",
    short_description_hi: "पेट फूलना, गैस, सीने में जलन या अपच, जो अक्सर अनियमित भोजन या बहुत मसालेदार खाने से होता है।",
    short_description_te: "కడుపు ఉబ్బరం, గ్యాస్, గుండెల్లో మంట లేదా అజీర్ణం, ఇవి సమయానికి ఆహారం తీసుకోకపోవడం వల్ల రావచ్చు.",
    full_description: "Mild stomach discomfort usually resolves with mindful eating habits, adequate hydration, and simple dietary adjustments.",
    common_symptoms: ["Heartburn (burning sensation in chest/stomach)", "Fullness, gas, and bloating", "Mild stomach discomfort"],
    home_care: ["Sip boiled cumin (jeera) water", "Fresh buttermilk with roasted cumin", "Eat smaller meals at regular hours", "Avoid lying down immediately after meals"],
    when_to_see_doctor: ["Sudden severe stabbing abdominal pain", "Vomiting blood or black stools", "Pain with yellow eyes (jaundice)"],
    prevention: ["Chew food slowly", "Drink boiled clean water", "Avoid smoking, gutkha, and stale foods"],
    icon: "Sparkles"
  },
  {
    id: "diabetes-awareness",
    title: "Diabetes Awareness & Lifestyle Guidance",
    title_hi: "मधुमेह (डायबिटीज) जागरूकता एवं जीवनशैली",
    title_te: "మధుమేహం (డయాబెటిస్) అవగాహన మరియు జీవనశైలి",
    category: "Chronic Diseases",
    short_description: "Understanding high blood sugar levels, recognizing subtle warning signs, and maintaining a healthy lifestyle.",
    short_description_hi: "रक्त में शर्करा (शुगर) के उच्च स्तर को समझना, लक्षणों को पहचानना और स्वस्थ जीवनशैली अपनाना।",
    short_description_te: "రక్తంలో చక్కెర స్థాయిలు పెరగడం, లక్షణాలను గుర్తించడం మరియు ఆరోగ్యకరమైన జీవనశైలిని పాటించడం.",
    full_description: "Diabetes is a chronic metabolic condition where the body cannot effectively manage blood glucose. Early detection prevents heart, kidney, and vision complications.",
    common_symptoms: ["Frequent urination, especially at night", "Excessive thirst and hunger", "Slow healing wounds", "Blurry vision"],
    home_care: ["Daily 30 minutes brisk walking", "Replace white rice with millets (ragi, jowar, bajra)", "Eat leafy vegetables and bitter gourd", "Inspect feet daily"],
    when_to_see_doctor: ["Non-healing foot sores or ulcers", "Rapid unexplained weight loss", "Regular blood sugar check every 3 months"],
    prevention: ["Healthy weight maintenance", "Cut down refined sugar and sweets", "Annual health checkups over age 30"],
    icon: "Activity"
  },
  {
    id: "hypertension",
    title: "High Blood Pressure (Hypertension) Awareness",
    title_hi: "उच्च रक्तचाप (हाई ब्लड प्रेशर) जागरूकता",
    title_te: "అధిక రక్తపోటు (హై బీపీ) అవగాహన",
    category: "Chronic Diseases",
    short_description: "A silent condition where blood pushes against artery walls with consistently high pressure.",
    short_description_hi: "एक शांत स्थिति जिसमें धमनियों में रक्त का दबाव लगातार अधिक बना रहता है।",
    short_description_te: "రక్తనాళాలలో ఒత్తిడి నిరంతరం ఎక్కువగా ఉండే సమస్య. దీనిని నిశ్శబ్ద వ్యాధి అంటారు.",
    full_description: "Often called the silent killer, high blood pressure produces few early symptoms. Regular measurement at your local PHC is essential.",
    common_symptoms: ["Often completely symptomless", "Occasional morning headaches or neck stiffness", "Dizziness when very high"],
    home_care: ["Reduce salt, avoid salty pickles (achaar) and papads", "Walk 30 minutes 5 days a week", "Include bananas and coconut water", "Avoid bidi/tobacco"],
    when_to_see_doctor: ["Sudden chest tightness or pain", "Sudden weakness in arm or face (stroke warning)", "Severe headache with vision disturbance"],
    prevention: ["Limit salt to under 5 grams daily", "Keep active physically", "Routine BP monitoring twice a year"],
    icon: "Heart"
  },
  {
    id: "personal-hygiene",
    title: "Personal Hygiene & Infection Prevention",
    title_hi: "व्यक्तिगत स्वच्छता एवं संक्रमण से बचाव",
    title_te: "వ్యక్తిగత పరిశుభ్రత మరియు ఇన్‌ఫెక్షన్ల నివారణ",
    category: "Community Health",
    short_description: "Fundamental daily hygiene practices that stop infectious diseases from spreading across households.",
    short_description_hi: "दैनिक स्वच्छता की बुनियादी आदतें जो घरों और गांवों में संक्रामक रोगों को फैलने से रोकती हैं।",
    short_description_te: "ఇళ్లలో మరియు గ్రామాల్లో అంటువ్యాధులు వ్యాపించకుండా నిరోధించే రోజువారీ పరిశుభ్రత అలవాట్లు.",
    full_description: "Good hygiene is the foundation of community wellness. Handwashing with soap breaks the chain of diarrheal and respiratory infections.",
    common_symptoms: ["Poor hygiene leads to skin infections, boils, diarrhea, and worms"],
    home_care: ["Wash hands with soap for 20 seconds before food and after toilet", "Keep fingernails short and clean", "Daily bath with clean water", "Cover cooked food"],
    when_to_see_doctor: ["Persistent skin boils or spreading fungal ringworm", "Recurring intestinal worms in young children"],
    prevention: ["100% toilet usage, stop open defecation", "Teach children handwashing steps", "Sun-dry clothes and bedding"],
    icon: "ShieldCheck"
  },
  {
    id: "mosquito-prevention",
    title: "Mosquito-Borne Disease Prevention (Dengue, Malaria)",
    title_hi: "मच्छर जनित रोग रोकथाम (डेंगू, मलेरिया)",
    title_te: "దోమల ద్వారా వ్యాపించే వ్యాధుల నివారణ (డెంగ్యూ, మలేరియా)",
    category: "Infections",
    short_description: "Preventing mosquito breeding and recognizing symptoms of malaria, dengue, and chikungunya.",
    short_description_hi: "मच्छरों के पनपने को रोकना और मलेरिया, डेंगू व चिकनगुनिया के लक्षणों को पहचानना।",
    short_description_te: "దోమల పెరుగుదలను అరికట్టడం మరియు మలేరియా, డెంగ్యూ లక్షణాలను సకాలంలో గుర్తించడం.",
    full_description: "Mosquitoes transmit dangerous pathogens. Stagnant water around households and farms allows breeding and triggers seasonal outbreaks.",
    common_symptoms: ["Sudden high fever with intense shivering (malaria)", "Severe eye socket pain, joint pain (dengue)", "Tiny red skin spots", "Exhaustion"],
    home_care: ["Drink plentiful fluids (ORS, coconut water)", "Rest under a bed net to prevent spread", "Wear long-sleeved clothing", "Avoid self-medicating with aspirin/brufen"],
    when_to_see_doctor: ["Fever with severe chills (get blood smear test)", "Bleeding from gums or nose (dengue red flag)", "Persistent intense vomiting"],
    prevention: ["Empty stagnant water coolers, tires, and pots weekly", "Keep water tanks covered with tight lids", "Sleep under bed nets"],
    icon: "Bug"
  },
  {
    id: "clean-water",
    title: "Clean Drinking Water & Safe Sanitation",
    title_hi: "स्वच्छ पेयजल एवं सुरक्षित स्वच्छता",
    title_te: "సురక్షిత మంచినీరు మరియు పారిశుధ్యం",
    category: "Community Health",
    short_description: "Safe drinking water purification methods and safeguarding water sources from contamination.",
    short_description_hi: "पीने के पानी को शुद्ध करने के तरीके और जल स्रोतों को दूषित होने से बचाना।",
    short_description_te: "తాగునీటిని శుద్ధి చేసే పద్ధతులు మరియు నీటి వనరులను కలుషితం కాకుండా కాపాడుకోవడం.",
    full_description: "Waterborne infections including cholera, typhoid, and hepatitis A can be prevented through simple boiling and safe water storage.",
    common_symptoms: ["Watery diarrhea, typhoid fever, stomach cramps, jaundice"],
    home_care: ["Boil water vigorously for at least 1 minute", "Store in clean covered earthen pots or narrow-mouthed containers", "Use clean handled ladles to take water"],
    when_to_see_doctor: ["Sudden watery rice-water stools (cholera warning)", "High step-ladder fever with abdominal pain (typhoid)"],
    prevention: ["Keep cattle washing 30 meters away from borewells", "Use chlorine tablets distributed during rains", "Clean household water pots weekly"],
    icon: "Waves"
  },
  {
    id: "skin-health",
    title: "Common Skin Concerns & Rashes",
    title_hi: "सामान्य त्वचा समस्याएं एवं चकत्ते",
    title_te: "సాధారణ చర్మ సమస్యలు మరియు దద్దుర్లు",
    category: "Dermatology",
    short_description: "Recognizing heat rash, fungal ringworm, eczema, and skin irritation caused by sweat, dust, or farm allergens.",
    short_description_hi: "घमौरियां, दाद-खाज (फंगल इन्फेक्शन), एक्जिमा और धूल-पसीने से होने वाली त्वचा की जलन की पहचान।",
    short_description_te: "చెమటకాయలు, తామర (ఫంగల్ ఇన్ఫెక్షన్), ఎగ్జిమా మరియు దుమ్ము వల్ల వచ్చే చర్మపు దురదలు.",
    full_description: "In warm or humid environments, prolonged damp clothing, field dust, and heat frequently cause fungal infections, prickly heat, and contact dermatitis. Simple hygiene and ventilation prevent severe flare-ups.",
    common_symptoms: ["Red circular itchy patches (ringworm)", "Tiny prickling red bumps across neck or chest", "Intense itching worsening after sweating", "Dry cracked skin on hands/feet"],
    home_care: ["Keep affected skin clean, dry, and well-ventilated", "Wear loose clean cotton clothing", "Bathe with mild soap and dry gently with separate clean towel", "Avoid scratching to prevent secondary infections"],
    when_to_see_doctor: ["Rash spreading rapidly over large body areas", "Skin showing yellow crusting, pus discharge, or severe swelling", "Rash accompanied by fever or painful blisters"],
    prevention: ["Change sweaty clothes immediately after work", "Sun-dry work clothing regularly", "Avoid walking barefoot in damp mud"],
    icon: "Sparkles"
  },
  {
    id: "general-nutrition",
    title: "Balanced Daily Nutrition & Healthy Eating",
    title_hi: "संतुलित दैनिक आहार और पोषण",
    title_te: "సమతుల్య రోజువారీ పోషకాహారం",
    category: "Nutrition & Blood",
    short_description: "Everyday nutritional guidance using locally accessible grains, pulses, green leafy vegetables, and seasonal fruits.",
    short_description_hi: "स्थानीय अनाजों, दालों, हरी पत्तेदार सब्जियों और मौसमी फलों से भरपूर संतुलित दैनिक आहार।",
    short_description_te: "స్థానికంగా లభించే ధాన్యాలు, పప్పులు, ఆకుకూరలు మరియు పండ్లతో సమతుల్య ఆహార మార్గదర్శకాలు.",
    full_description: "Proper daily nutrition maintains energy, strengthens immune resistance against infections, and prevents chronic illnesses. Diverse meals do not require expensive foods; locally grown millets, pulses, and greens offer superior nutritional value.",
    common_symptoms: ["Poor nutrition leads to constant lethargy, frequent colds, and muscle weakness"],
    home_care: ["Eat a balanced plate: millets/grains, lentils/dal, and two portions of green vegetables", "Include roasted chana, peanuts, eggs, or curd for accessible protein", "Consume fresh local seasonal fruits like guava, papaya, and bananas", "Drink adequate clean drinking water throughout the day"],
    when_to_see_doctor: ["Unexplained rapid weight loss or complete loss of appetite", "Extreme physical weakness hindering daily work", "Severe vitamin deficiency symptoms like night blindness or bleeding gums"],
    prevention: ["Limit packaged snacks, gutkha, and excessively sugary drinks", "Wash vegetables thoroughly before cooking", "Eat meals at regular fixed hours"],
    icon: "Activity"
  }
];

export default function TopicsPage({ currentLang }) {
  const t = TRANSLATIONS[currentLang] || TRANSLATIONS.en;
  
  const [topics, setTopics] = useState(LOCAL_SAMPLE_TOPICS);
  const [selectedCategory, setSelectedCategory] = useState('ALL');
  const [searchQuery, setSearchQuery] = useState('');
  const [activeModalTopic, setActiveModalTopic] = useState(null);

  // Attempt to fetch fresh topics from backend API
  useEffect(() => {
    const fetchTopics = async () => {
      try {
        const data = await getHealthTopics();
        if (data && data.length >= 10) {
          // Merge full descriptions from local data for rich modal experience
          const merged = data.map(item => {
            const localMatch = LOCAL_SAMPLE_TOPICS.find(l => l.id === item.id);
            return {
              ...localMatch,
              ...item
            };
          });
          setTopics(merged);
        }
      } catch (err) {
        console.warn("Using local topics fallback:", err.message);
      }
    };
    fetchTopics();
  }, []);

  // Extract unique categories
  const categories = useMemo(() => {
    const set = new Set();
    LOCAL_SAMPLE_TOPICS.forEach(item => set.add(item.category));
    return ['ALL', ...Array.from(set)];
  }, []);

  // Filter topics by category and search
  const filteredTopics = useMemo(() => {
    return topics.filter(item => {
      const matchCat = selectedCategory === 'ALL' || item.category === selectedCategory;
      if (!matchCat) return false;

      if (!searchQuery.trim()) return true;

      const q = searchQuery.toLowerCase();
      const titleEn = item.title?.toLowerCase() || '';
      const titleHi = item.title_hi?.toLowerCase() || '';
      const titleTe = item.title_te?.toLowerCase() || '';
      const descEn = item.short_description?.toLowerCase() || '';
      const descHi = item.short_description_hi?.toLowerCase() || '';
      const descTe = item.short_description_te?.toLowerCase() || '';

      return titleEn.includes(q) || titleHi.includes(q) || titleTe.includes(q) ||
             descEn.includes(q) || descHi.includes(q) || descTe.includes(q);
    });
  }, [topics, selectedCategory, searchQuery]);

  const getTopicTitle = (item) => {
    if (currentLang === 'hi' && item.title_hi) return item.title_hi;
    if (currentLang === 'te' && item.title_te) return item.title_te;
    return item.title;
  };

  const getTopicDesc = (item) => {
    if (currentLang === 'hi' && item.short_description_hi) return item.short_description_hi;
    if (currentLang === 'te' && item.short_description_te) return item.short_description_te;
    return item.short_description;
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10 space-y-8">
      
      {/* Title & Introduction */}
      <div className="text-left space-y-2">
        <div className="inline-flex items-center gap-2 bg-[#E5F5ED] text-[#153E35] px-3.5 py-1.5 rounded-full text-xs font-bold uppercase tracking-wider">
          <BookOpen className="w-4 h-4 text-[#21856B]" />
          <span>{topics.length} Guides Available</span>
        </div>
        <h1 className="text-3xl sm:text-4xl font-extrabold text-[#153E35]">
          {t.topics.title}
        </h1>
        <p className="text-sm sm:text-base text-[#536B63] max-w-2xl">
          {t.topics.subtitle}
        </p>
      </div>

      {/* Search and Category Filters */}
      <div className="bg-white p-6 rounded-2xl border border-[#E2ECE6] shadow-xs space-y-5">
        
        {/* Search Bar */}
        <div className="relative">
          <label htmlFor="searchHealthTopics" className="sr-only">Search health topics</label>
          <Search className="w-5 h-5 text-[#536B63] absolute left-4 top-1/2 -translate-y-1/2" />
          <input
            id="searchHealthTopics"
            type="text"
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            placeholder={t.topics.searchPlaceholder}
            className="w-full pl-12 pr-4 py-3 bg-[#F8FAF8] border border-[#E2ECE6] rounded-xl text-sm sm:text-base text-[#20312B] placeholder:text-[#536B63]/60 focus:outline-hidden focus:border-[#21856B] focus:bg-white"
          />
          {searchQuery && (
            <button
              onClick={() => setSearchQuery('')}
              className="absolute right-4 top-1/2 -translate-y-1/2 text-xs font-bold text-[#536B63] hover:text-[#20312B]"
            >
              Clear
            </button>
          )}
        </div>

        {/* Category Pills */}
        <div className="flex items-center gap-2 overflow-x-auto pb-1 pt-1">
          <Filter className="w-4 h-4 text-[#536B63] shrink-0 mr-1" />
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={`px-3.5 py-1.5 rounded-xl text-xs sm:text-sm font-semibold whitespace-nowrap transition-all ${
                selectedCategory === cat
                  ? 'bg-[#21856B] text-white shadow-xs'
                  : 'bg-[#F0FAF5] text-[#153E35] hover:bg-[#E5F5ED] border border-[#C4DDD2]'
              }`}
            >
              {cat === 'ALL' ? t.topics.allCategories : cat}
            </button>
          ))}
        </div>

      </div>

      {/* Topics Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {filteredTopics.map((item) => (
          <div
            key={item.id}
            className="bg-white rounded-2xl p-6 border border-[#E2ECE6] shadow-xs hover:shadow-md hover:border-[#21856B] transition-all flex flex-col justify-between text-left group"
          >
            <div className="space-y-3">
              <div className="flex items-center justify-between gap-2">
                <span className="text-[11px] font-bold uppercase tracking-wider text-[#21856B] bg-[#E5F5ED] px-2.5 py-1 rounded-md">
                  {item.category}
                </span>
                <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              </div>

              <h3 className="text-lg font-bold text-[#153E35] group-hover:text-[#21856B] transition-colors">
                {getTopicTitle(item)}
              </h3>

              <p className="text-xs sm:text-sm text-[#536B63] line-clamp-3 leading-relaxed">
                {getTopicDesc(item)}
              </p>
            </div>

            <div className="pt-5 mt-4 border-t border-[#E2ECE6] flex items-center justify-between">
              <button
                onClick={() => setActiveModalTopic(item)}
                className="inline-flex items-center gap-1.5 text-xs sm:text-sm font-bold text-[#21856B] hover:text-[#1b6d57]"
              >
                <span>{t.topics.viewDetails}</span>
                <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
              </button>
            </div>
          </div>
        ))}
      </div>

      {filteredTopics.length === 0 && (
        <div className="bg-white p-12 rounded-2xl border border-[#E2ECE6] text-center space-y-3">
          <BookOpen className="w-10 h-10 text-[#536B63] mx-auto opacity-50" />
          <h4 className="text-lg font-bold text-[#153E35]">No health topics matched your search</h4>
          <p className="text-sm text-[#536B63]">Try adjusting your search query or choosing "All Categories".</p>
        </div>
      )}

      {/* Detailed Topic Modal */}
      {activeModalTopic && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50 backdrop-blur-xs animate-fadeIn">
          <div className="bg-white rounded-3xl max-w-2xl w-full max-h-[90vh] overflow-y-auto border border-[#E2ECE6] shadow-2xl relative text-left">
            
            {/* Modal Header */}
            <div className="sticky top-0 bg-white/95 backdrop-blur-md px-6 py-4 border-b border-[#E2ECE6] flex items-center justify-between z-10">
              <div>
                <span className="text-[11px] font-bold text-[#21856B] uppercase tracking-wider">
                  {activeModalTopic.category}
                </span>
                <h3 className="text-xl font-bold text-[#153E35]">
                  {getTopicTitle(activeModalTopic)}
                </h3>
              </div>
              <button
                onClick={() => setActiveModalTopic(null)}
                className="p-2 rounded-xl text-[#536B63] hover:bg-[#F0FAF5] hover:text-[#153E35]"
                aria-label="Close details"
              >
                <X className="w-6 h-6" />
              </button>
            </div>

            {/* Modal Body */}
            <div className="p-6 space-y-6">
              
              <p className="text-sm sm:text-base text-[#20312B] leading-relaxed">
                {activeModalTopic.full_description || getTopicDesc(activeModalTopic)}
              </p>

              {/* Symptoms */}
              {activeModalTopic.common_symptoms && activeModalTopic.common_symptoms.length > 0 && (
                <div className="space-y-2">
                  <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
                    <CheckCircle2 className="w-4 h-4 text-[#21856B]" />
                    {t.topics.symptomsTitle}
                  </h4>
                  <ul className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                    {activeModalTopic.common_symptoms.map((s, idx) => (
                      <li key={idx} className="text-xs sm:text-sm text-[#20312B] bg-[#F8FAF8] p-2.5 rounded-lg border border-[#E2ECE6]">
                        • {s}
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Safe Home Care */}
              {activeModalTopic.home_care && activeModalTopic.home_care.length > 0 && (
                <div className="space-y-2 bg-[#F0FAF5] p-4 rounded-xl border border-[#C4DDD2]">
                  <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
                    <Sparkles className="w-4 h-4 text-[#21856B]" />
                    {t.topics.homeCareTitle}
                  </h4>
                  <ul className="space-y-1.5 text-xs sm:text-sm text-[#20312B]">
                    {activeModalTopic.home_care.map((c, idx) => (
                      <li key={idx} className="flex items-start gap-2">
                        <span className="text-[#21856B] font-bold">✓</span>
                        <span>{c}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* When to consult doctor */}
              {activeModalTopic.when_to_see_doctor && activeModalTopic.when_to_see_doctor.length > 0 && (
                <div className="space-y-2 bg-amber-50 p-4 rounded-xl border border-amber-200">
                  <h4 className="text-sm font-bold text-amber-900 flex items-center gap-2">
                    <Stethoscope className="w-4 h-4 text-amber-700" />
                    {t.topics.doctorTitle}
                  </h4>
                  <ul className="space-y-1.5 text-xs sm:text-sm text-amber-950">
                    {activeModalTopic.when_to_see_doctor.map((d, idx) => (
                      <li key={idx} className="flex items-start gap-2">
                        <span className="text-amber-700 font-bold">•</span>
                        <span>{d}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Prevention */}
              {activeModalTopic.prevention && activeModalTopic.prevention.length > 0 && (
                <div className="space-y-2">
                  <h4 className="text-sm font-bold text-[#153E35] flex items-center gap-2">
                    <ShieldCheck className="w-4 h-4 text-[#21856B]" />
                    {t.topics.preventionTitle}
                  </h4>
                  <ul className="space-y-1 text-xs sm:text-sm text-[#536B63]">
                    {activeModalTopic.prevention.map((p, idx) => (
                      <li key={idx}>• {p}</li>
                    ))}
                  </ul>
                </div>
              )}

              {/* Footer disclaimer */}
              <div className="text-[11px] text-[#536B63] bg-gray-50 p-3 rounded-lg border border-gray-200">
                Educational awareness guide. Does not substitute consultation with a healthcare clinician.
              </div>

            </div>

            {/* Modal Footer */}
            <div className="px-6 py-4 border-t border-[#E2ECE6] flex justify-end">
              <button
                onClick={() => setActiveModalTopic(null)}
                className="bg-[#21856B] hover:bg-[#1b6d57] text-white text-xs sm:text-sm font-bold px-5 py-2.5 rounded-xl transition-all"
              >
                {t.topics.closeModal}
              </button>
            </div>

          </div>
        </div>
      )}

    </div>
  );
}
