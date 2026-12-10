# 🌿 Rural Health Assistant

> **A beginner-friendly, accessible, and multilingual health information web application providing safe, non-diagnostic symptom guidance and educational support in English, Hindi (हिन्दी), and Telugu (తెలుగు) with browser text-to-speech.**

---

## 📋 Table of Contents
1. [Project Overview](#-project-overview)
2. [Key Features](#-key-features)
3. [Technology Stack](#-technology-stack)
4. [Folder Structure](#-folder-structure)
5. [Prerequisites](#-prerequisites)
6. [Windows Setup & Installation (PowerShell)](#-windows-setup--installation-powershell)
   - [Backend Setup](#1-backend-setup)
   - [Frontend Setup](#2-frontend-setup)
7. [Running the Application](#-running-the-application)
8. [Configuring LLM_API_KEY & Environment Variables](#-configuring-llm_api_key--environment-variables)
   - [How to Set Up LLM_API_KEY](#how-to-set-up-llm_api_key)
   - [Safe Error & Fallback Handling](#safe-error--fallback-handling)
   - [Optional MongoDB Integration](#optional-mongodb-integration)
9. [Pages Overview](#-pages-overview)
   - [1. Home Page (`/`)](#1-home-page-)
   - [2. AI Health Assistant (`/assistant`)](#2-ai-health-assistant-assistant)
   - [3. Symptom Guidance Form (`/guidance`)](#3-symptom-guidance-form-guidance)
   - [4. Health Library (`/topics`)](#4-health-library-topics)
   - [5. Dashboard (`/dashboard`)](#5-dashboard-dashboard)
   - [6. About Page (`/about`)](#6-about-page-about)
10. [API Endpoints Reference](#-api-endpoints-reference)
11. [How the AI & Safety System Works](#-how-the-ai--safety-system-works)
    - [Emergency Red Flag Detection](#1-emergency-red-flag-detection)
    - [Optional Cloud LLM Mode](#2-optional-cloud-llm-mode)
    - [Multilingual Educational Fallback Knowledge Base](#3-multilingual-educational-fallback-knowledge-base)
12. [Multilingual & Text-to-Speech Architecture](#-multilingual--text-to-speech-architecture)
13. [Educational Data & ML Demonstrations](#-educational-data--ml-demonstrations)
14. [Running Backend Automated Tests](#-running-backend-automated-tests)
15. [College Viva & Presentation Guide](#-college-viva--presentation-guide)
16. [Troubleshooting Guide](#-troubleshooting-guide)
17. [Medical Disclaimer](#-medical-disclaimer)

---

## 🌟 Project Overview

**Rural Health Assistant** is designed to address healthcare accessibility and information barriers in rural and underserved communities. In many rural areas:
- Patients struggle to articulate medical concerns using complex clinical terms.
- Online search engines frequently present terrifying worst-case scenarios, generate panic, or recommend unscientific remedies.
- High rates of illiteracy or lack of regional language digital resources prevent elders and community members from getting timely advice.

Rural Health Assistant solves this by allowing users to **describe concerns in their own words** using natural language, automatically analyzing the input, prioritizing emergency safety, and providing structured, plain-language home care in **English**, **Hindi (हिन्दी)**, and **Telugu (తెలుగు)**.

---

## ✨ Key Features

- **Free-Text Natural Language Input**: No rigid symptom checklists or mandatory dropdowns. Users describe symptoms naturally (e.g., *"I have a headache and feel tired"*, *"मुझे बुखार और खांसी है"*, *"నాకు తలనొప్పిగా ఉంది"*).
- **Dedicated Symptom Guidance Form (`/guidance`)**: Allows users to enter free-text symptoms along with optional duration and severity level for tailored educational guidance.
- **Structured Health Explanations**:
  - *Your Concern*: Clear summary of what was reported.
  - *Possible Explanations*: Everyday factors, clearly stated as possibilities rather than diagnoses.
  - *Common Symptoms*: Corroborating signs for awareness.
  - *Safe Home Care*: Non-drug hydration, resting, cooling sponges, and nutrition.
  - *When to See a Doctor*: Clear clinical consultation milestones.
  - *Emergency Warning Signs*: Red flags requiring immediate hospital admission.
  - *About Medicines*: Clarifies that drug prescriptions and dosages require a licensed clinician.
- **Immediate Emergency Red-Flag Detection**: Pre-filters acute emergencies (severe chest pain, stroke symptoms, severe breathing failure, uncontrolled bleeding) and routes to national emergency helplines (**108 / 112**).
- **3-Language Multilingual Support**: English, Hindi, and Telugu with native script rendering.
- **Browser Text-to-Speech (TTS)**: Built-in `window.speechSynthesis` reads answers aloud in the selected language with play and stop controls.
- **Browser Speech-to-Text**: Where supported, English, Hindi, and Telugu dictation can fill the existing assistant and symptom-guidance text fields. Typed input remains available when the browser does not support dictation.
- **13 Verified Health Topic Guides**: Headache, Fever, Cough & Cold, Dehydration, Anemia, Digestive Health, Diabetes, High Blood Pressure, Hygiene, Mosquito Prevention, Clean Water, Common Skin Concerns, and Balanced Nutrition with real-time search and category filtering.
- **Zero API-Key Dependency**: Works out of the box in complete offline/demo fallback mode without requiring an OpenAI key or a running MongoDB database.

---

## 🛠 Technology Stack

### Frontend
- **React.js 19** with **Vite** (Ultra-fast development server & bundler)
- **Tailwind CSS v4** (Custom healthcare palette: `#21856B` primary green, `#153E35` dark green, `#E5F5ED` mint)
- **React Router v7** (Multi-page client-side navigation)
- **Axios** (REST API client)
- **Lucide React** (Clean medical and interface iconography)
- **Web Speech API** (`SpeechSynthesis` & `SpeechSynthesisUtterance`)

### Backend
- **Python 3.10+** (FastAPI, Uvicorn, Pydantic v2)
- **Requests & Python-Dotenv** (Environment and optional LLM communication)
- **PyMongo** (Optional MongoDB connector with local fallback)

### Educational ML Modules
- **Pandas & NumPy**: CSV loading, slicing, and category aggregation
- **Scikit-learn**: Pedagogical `DecisionTreeClassifier` demonstration

### Testing
- **Pytest** with **FastAPI TestClient** (13 comprehensive automated tests)

---

## 📁 Folder Structure

```
Healthcare System/
├── backend/
│   ├── data/
│   │   ├── health_topics.py          # 13 detailed verified health topics in en, hi, te
│   │   └── health_topics.csv         # CSV dataset for Pandas analysis
│   ├── db/
│   │   ├── __init__.py
│   │   └── mongodb.py                # Optional PyMongo connector with local fallback
│   ├── ml_demo/
│   │   ├── pandas_demo.py            # Standalone Pandas & NumPy analysis script
│   │   └── symptom_classifier_demo.py# Educational Scikit-learn Decision Tree script
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── chat.py                   # POST /api/chat route
│   │   ├── triage.py                 # POST /api/triage route (Symptom Guidance)
│   │   ├── topics.py                 # GET /api/topics & GET /api/topics/{id}
│   │   └── stats.py                  # GET /api/stats
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── chat.py                   # Pydantic ChatRequest & ChatResponse schemas
│   │   ├── triage.py                 # Pydantic TriageRequest & TriageResponse schemas
│   │   └── topic.py                  # Pydantic TopicSummary & TopicDetail schemas
│   ├── services/
│   │   ├── __init__.py
│   │   ├── chatbot.py                # Pipeline coordinating emergency, LLM & fallback
│   │   ├── emergency_detector.py     # Rule-based emergency keyword detector in 3 langs
│   │   ├── health_guidance.py        # Comprehensive multilingual fallback knowledge base
│   │   └── triage_service.py         # Dedicated symptom triage service
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_api.py               # 13 automated tests using pytest & TestClient
│   ├── .env.example                  # Backend environment template
│   ├── main.py                       # FastAPI application entry point with CORS
│   └── requirements.txt              # Backend dependencies
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.jsx            # Header with logo, links, language dropdown
│   │   │   ├── Footer.jsx            # Footer with disclaimers, helplines, quick links
│   │   │   └── ResponseCard.jsx      # Structured response card with TTS controls
│   │   ├── hooks/
│   │   │   └── useSpeech.js          # Web Speech API hook for multilingual voice playback
│   │   ├── pages/
│   │   │   ├── HomePage.jsx          # Landing page (Hero, features, 3 steps, CTAs)
│   │   │   ├── AssistantPage.jsx     # AI chat assistant with free-text input & prompts
│   │   │   ├── GuidancePage.jsx      # Symptom Guidance form with duration & severity
│   │   │   ├── TopicsPage.jsx        # 13 health topic guides with search & modal view
│   │   │   ├── DashboardPage.jsx     # Session metrics & quick action cards
│   │   │   └── AboutPage.jsx         # Clean app-focused information & disclaimers
│   │   ├── services/
│   │   │   └── api.js                # Axios client connecting to FastAPI
│   │   ├── translations/
│   │   │   └── index.js              # Complete UI dictionary in English, Hindi, and Telugu
│   │   ├── App.jsx                   # React Router & state management
│   │   ├── index.css                 # Tailwind CSS v4 & custom healthcare theme
│   │   └── main.jsx                  # React DOM root entry
│   ├── index.html                    # HTML entry point with Google Fonts
│   ├── package.json                  # Frontend dependencies and scripts
│   └── vite.config.js                # Vite build configuration with Tailwind plugin
├── .gitignore
└── README.md
```

---

## 💻 Prerequisites

Ensure you have installed on Windows:
1. **Python 3.10+** (Confirm with `python --version`)
2. **Node.js v18+** with npm (Confirm with `node --version` and `npm --version`)

---

## 🚀 Windows Setup & Installation (PowerShell)

### 1. Backend Setup

Open a PowerShell terminal in the project directory:

```powershell
# Navigate into backend directory
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\backend"

# (Optional but recommended) Create and activate a Python virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install required Python dependencies
pip install -r requirements.txt

# Create .env from template if not already present
Copy-Item .env.example .env
```

### 2. Frontend Setup

In a second PowerShell window:

```powershell
# Navigate into frontend directory
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\frontend"

# Install Node dependencies
npm install

# Create .env from template if needed
Copy-Item .env.example .env
```

---

## 🏃 Running the Application

### Step 1: Start the FastAPI Backend
In the backend PowerShell terminal:

```powershell
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\backend"
python main.py
```
> The backend server will start at: **http://localhost:8000**
> Interactive Swagger API docs are available at: **http://localhost:8000/docs**

### Step 2: Start the React Frontend
In the frontend PowerShell terminal:

```powershell
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\frontend"
npm run dev
```
> The frontend application will start at: **http://localhost:5173**
> Open your browser and navigate to **http://localhost:5173**

---

## ⚙️ Configuring LLM_API_KEY & Environment Variables

Rural Health Assistant supports any OpenAI-compatible Chat Completion API (including OpenAI, Groq, OpenRouter, Together AI, or local Ollama).

### How to Set Up LLM_API_KEY

Open `backend/.env` in any text editor:

```ini
PORT=8000
MONGODB_URI=
MONGODB_DATABASE=rural_health_assistant

# Enter your API key here:
LLM_API_KEY=sk-your-actual-api-key-here

# Compatible endpoint (Default: OpenAI)
LLM_API_URL=https://api.openai.com/v1/chat/completions

# Model to use (e.g., gpt-3.5-turbo, gpt-4o-mini, llama-3.1-70b-versatile)
LLM_MODEL=gpt-3.5-turbo
```

#### Example 1: OpenAI
```ini
LLM_API_KEY=sk-proj-...
LLM_API_URL=https://api.openai.com/v1/chat/completions
LLM_MODEL=gpt-3.5-turbo
```

#### Example 2: Groq (Ultra-fast & free tier available)
```ini
LLM_API_KEY=gsk_...
LLM_API_URL=https://api.groq.com/openai/v1/chat/completions
LLM_MODEL=llama-3.1-8b-instant
```

#### Example 3: OpenRouter
```ini
LLM_API_KEY=sk-or-v1-...
LLM_API_URL=https://openrouter.ai/api/v1/chat/completions
LLM_MODEL=meta-llama/llama-3.1-8b-instruct:free
```

### Safe Error & Fallback Handling
- **Configuration Reloading**: Backend settings are read at startup. Restart the backend after changing `backend/.env` for LLM or MongoDB settings to take effect.
- **Automatic Fallback**: If the key is missing, invalid (401), rate-limited (429), or times out, the backend **automatically and silently falls back** to the comprehensive local rule-based knowledge base. The user never sees a raw API crash.
- **Strict Privacy**: The backend masks API keys in logs (e.g. `sk-...1234`) and never exposes keys to the frontend.

### Optional MongoDB Integration
- By default, `MONGODB_URI` is blank, meaning the app runs in **Local In-Memory Mode** with zero external setup needed.
- If you provide a MongoDB connection string (e.g., `mongodb://localhost:27017` or MongoDB Atlas), the application will automatically connect, synchronize the 13 health topics, and purge any obsolete entries.

---

## 📄 Pages Overview

### 1. Home Page (`/`)
- Professional healthcare landing page with primary green palette.
- Logo: Medical cross + "Rural Health Assistant".
- Direct call-to-actions to "Ask AI About Your Health" and "Symptom Guidance".
- 3 feature highlights: Symptom Guidance, Multilingual Support, and Voice Responses.
- Simple 3-step usage explanation.

### 2. AI Health Assistant (`/assistant`)
- Free-text conversational input allowing users to express themselves naturally.
- Language switcher (English, Hindi, Telugu).
- Sample suggested prompts covering headaches, fevers, dehydration, skin irritation, and anemia.
- Response cards with structured sections (concern summary, possible explanations, common symptoms, safe home care, doctor advice, warning signs, medicine guidance).
- Built-in Text-to-Speech button.

### 3. Symptom Guidance Form (`/guidance`)
- Dedicated structured triage form:
  - Free-text input: "Describe your symptoms or health concern."
  - Optional duration input (e.g., "2 days", "1 week").
  - Optional severity selector: Mild, Moderate, Severe.
  - Language selector: English, Hindi, Telugu.
  - "Get Guidance" and "Clear" buttons.
- Returns comprehensive educational guidance taking duration and severity into account, with voice playback.

### 4. Health Library (`/topics`)
- 13 verified educational guides covering:
  1. Headache (Primary & Tension)
  2. Fever & Temperature Management
  3. Cough & Common Cold
  4. Dehydration & Fluid Balance
  5. Anemia (Iron Deficiency Awareness)
  6. Digestive Discomfort & Acidity
  7. Diabetes Awareness & Lifestyle Guidance
  8. High Blood Pressure (Hypertension) Awareness
  9. Personal Hygiene & Infection Prevention
  10. Mosquito-Borne Disease Prevention (Dengue, Malaria)
  11. Clean Drinking Water & Safe Sanitation
  12. Common Skin Concerns & Rashes
  13. Balanced Daily Nutrition & Healthy Eating
- Live search bar and category filtering.
- Interactive modal with full explanations, symptoms, safe home care, when to see a doctor, and prevention.

### 5. Dashboard (`/dashboard`)
- Real-time session metrics: questions asked in current session, active language, available guides count (13), and system operational mode.
- Quick action cards to open AI Assistant, Symptom Guidance, or Health Library.

### 6. About Page (`/about`)
Focused purely on the application and community context:
1. **About Rural Health Assistant**: Plain-language health guidance for underserved populations.
2. **Why This Application Was Created**: Overcoming language and geographic healthcare barriers.
3. **What the Application Does**: Free-text querying, symptom guidance, safe home care, multilingual support, TTS audio, and health library.
4. **How to Use the Application**: Simple 6-step walkthrough.
5. **Important Medical Disclaimer**: Non-diagnostic commitment and emergency numbers (108/112).

---

## 📡 API Endpoints Reference

| Method | Endpoint | Description | Request Body / Query |
|---|---|---|---|
| `GET` | `/api/health` | Health check & mode verification | None |
| `POST` | `/api/chat` | Analyze user's free-text concern | `{ "message": str, "language": "en"\|"hi"\|"te" }` |
| `POST` | `/api/triage` | Symptom Guidance triage form | `{ "symptoms": str, "duration": str?, "severity": str?, "language": "en"\|"hi"\|"te" }` |
| `GET` | `/api/topics` | List educational health topics | Optional: `?category=...&q=...` |
| `GET` | `/api/topics/{topic_id}` | Retrieve full topic details | `topic_id` path parameter |
| `GET` | `/api/stats` | System stats, topic counts, mode | None |

---

## 🧠 How the AI & Safety System Works

```mermaid
flowchart TD
    UserQuery["User Input (Free-Text, en/hi/te)"] --> EmergencyCheck{"Tier 1: Emergency Red Flag Detector"}
    EmergencyCheck -- "Severe signs found (Chest pain, Stroke, etc.)" --> EmergencyAlert["Immediate Emergency Protocol (Alert 108/112)"]
    EmergencyCheck -- "No emergency detected" --> LLMCheck{"Tier 2: Is LLM_API_KEY Configured?"}
    LLMCheck -- "Yes & API Responds" --> LLMResponse["Structured Non-Diagnostic LLM Output"]
    LLMCheck -- "No or API Failed" --> FallbackEngine["Tier 3: Local Multilingual Educational Knowledge Base"]
    FallbackEngine --> StructuredOutput["Structured Output (JSON)"]
    LLMResponse --> StructuredOutput
    EmergencyAlert --> StructuredOutput
```

### 1. Emergency Red Flag Detection
`emergency_detector.py` uses word-boundary regex (`\b`) across English, Hindi, and Telugu to identify acute life threats:
- Severe crushing chest pain (*सीने में तेज दर्द*, *గుండె నొప్పి*)
- Stroke signs, facial drooping, one-sided weakness
- Inability to breathe, choking, blue lips
- Profuse bleeding, loss of consciousness

When detected, it bypasses ordinary processing and activates the red emergency alert routing to **108 / 112**.

### 2. Optional Cloud LLM Mode
If `LLM_API_KEY` is configured, `chatbot.py` formats a prompt enforcing:
- Non-diagnostic language ("possible reasons include...", never "you have...")
- Safe home-care advice (hydration, rest, cooling)
- Explicit prohibition on prescription drugs
- Output strictly in the user's selected language

### 3. Multilingual Educational Fallback Knowledge Base
If no LLM key is configured, `health_guidance.py` applies token scoring across comprehensive knowledge bases covering 13 common conditions.
- **Word-boundary matching** ensures tokens like "ache" don't falsely match unrelated words.
- If a query is ambiguous, it returns an honest limitation notice with follow-up guidance instead of guessing or returning unrelated topics.

---

## 🔊 Multilingual & Text-to-Speech Architecture

- **UI Translations**: `frontend/src/translations/index.js` contains complete dictionaries in English, Hindi, and Telugu.
- **Text-to-Speech Hook**: `frontend/src/hooks/useSpeech.js` utilizes `window.speechSynthesis` and `SpeechSynthesisUtterance`.
  - Maps languages to BCP-47 locales: `en-IN`, `hi-IN`, `te-IN`.
  - Cancels prior utterances before speaking to prevent overlapping audio.
  - Requires **zero external speech API subscriptions** and works completely client-side.

---

## 📊 Educational Data & ML Demonstrations

### Pandas & NumPy Demonstration
```powershell
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\backend"
python ml_demo/pandas_demo.py
```

### Scikit-Learn Decision Tree Demonstration
```powershell
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\backend"
python ml_demo/symptom_classifier_demo.py
```

---

## 🧪 Running Backend Automated Tests

Run the complete test suite with pytest:

```powershell
cd "c:\Users\Madhumita Kanaparthy\Downloads\Healthcare System\backend"
python -m pytest tests/ -v
```

All 13 tests verify:
- Health check status (`/api/health`)
- Valid chat request in English
- Hindi fallback response
- Telugu fallback response
- Symptom guidance triage (`/api/triage`) with duration and severity
- Empty input validation (422)
- Unsupported language validation (422)
- Emergency warning sign detection in English and Telugu
- Absence of pregnancy or breastfeeding content across topics
- Health topics listing (`/api/topics`)
- Category filtering and search queries
- Topic detail retrieval (`/api/topics/{id}`)
- System stats endpoint (`/api/stats`)

---

## 🎓 College Viva & Presentation Guide

When presenting Rural Health Assistant to examiners:
1. **Safety First**: The application is an educational assistant, not a doctor. It enforces non-diagnostic phrasing, warns that medicines require licensed clinicians, and detects emergencies.
2. **Accessibility**: Free-text symptom input allows rural users to describe how they feel without knowing medical jargon, in their native language (English, Hindi, Telugu), with speech playback.
3. **Robust Fallback**: Dual-mode architecture ensures the application works seamlessly even with no internet connection or no LLM API key.
4. **Clean Code**: Well-commented, modular architecture using FastAPI and React without complicated black-box AI frameworks.

---

## ❓ Troubleshooting Guide

| Issue | Cause | Solution |
|---|---|---|
| `Could not connect to health assistant` in frontend | Backend is not running on port 8000 | Open a terminal, run `python main.py` in `backend/`, and verify `Uvicorn running on http://0.0.0.0:8000`. |
| `Speech synthesis not supported` | Browser does not support Web Speech API | Use modern Google Chrome, Microsoft Edge, or Firefox. |
| Voice speaks in English despite selecting Telugu/Hindi | Operating system lacks Indian language voices | Install Hindi/Telugu language pack in Windows Settings -> Time & Language -> Speech. |
| Port 8000 already in use | Another application is using port 8000 | Change `PORT=8001` in `backend/.env` and `VITE_API_BASE_URL=http://localhost:8001` in `frontend/.env`. |

---

## 🩺 Medical Disclaimer

> **IMPORTANT**: Rural Health Assistant is developed strictly for educational, informational, and college demonstration purposes. It is **NOT** a certified medical device and does **NOT** provide clinical diagnoses, personalized treatment plans, or prescription dosages. If you or someone you know is experiencing a life-threatening medical emergency, call **108** or **112** (in India) or visit your nearest hospital emergency department immediately.
