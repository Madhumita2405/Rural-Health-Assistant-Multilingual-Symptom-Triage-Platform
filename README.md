# 🌿 Rural Health Assistant
### Multilingual Symptom Guidance & Healthcare Information Platform

Rural Health Assistant is a multilingual web application designed to make basic health information more accessible to rural and underserved communities. It allows users to describe their health concerns in natural language and receive structured, easy-to-understand educational guidance in **English, Hindi, and Telugu**.

The platform combines a React frontend with a Python FastAPI backend, an optional LLM integration, and a local health knowledge base to provide accessible and safety-focused health information.

---

## ✨ Features

- **Multilingual Health Assistant:** Interact in English, Hindi, and Telugu.
- **Symptom Guidance:** Enter symptoms, duration, and severity to receive structured educational guidance.
- **AI-Powered Responses:** Optional integration with OpenAI-compatible LLM APIs.
- **Rule-Based Fallback:** Provides locally available health guidance when an LLM API is not configured or unavailable.
- **Emergency Detection:** Identifies selected emergency warning signs and displays emergency guidance.
- **Health Library:** Explore 13 educational health topics with search and category filtering.
- **Speech Recognition:** Use browser-supported speech input to describe health concerns.
- **Text-to-Speech:** Listen to responses in the selected language.
- **Dashboard:** View session information and access application features.
- **Optional MongoDB Integration:** Supports MongoDB storage with a local fallback mode.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React.js, JavaScript, HTML5, CSS3 |
| Styling | Tailwind CSS |
| Routing | React Router |
| API Communication | Axios, REST APIs |
| Backend | Python, FastAPI |
| Data Validation | Pydantic |
| Database | MongoDB, PyMongo (optional) |
| AI Integration | OpenAI-compatible Chat Completion APIs |
| Data Analysis | Pandas, NumPy |
| ML Demonstrations | Scikit-learn |
| Speech Features | Web Speech API |
| Testing | Pytest, FastAPI TestClient |
| Development Tools | Git, GitHub, VS Code |

---

## 📁 Project Structure

```text
Healthcare-System/
│
├── backend/
│   ├── data/
│   │   ├── health_topics.py
│   │   └── health_topics.csv
│   │
│   ├── db/
│   │   └── mongodb.py
│   │
│   ├── ml_demo/
│   │   ├── pandas_demo.py
│   │   └── symptom_classifier_demo.py
│   │
│   ├── routes/
│   │   ├── chat.py
│   │   ├── stats.py
│   │   ├── topics.py
│   │   └── triage.py
│   │
│   ├── schemas/
│   │   ├── chat.py
│   │   ├── topic.py
│   │   └── triage.py
│   │
│   ├── services/
│   │   ├── chatbot.py
│   │   ├── emergency_detector.py
│   │   ├── health_guidance.py
│   │   ├── llm_responses.py
│   │   ├── triage_service.py
│   │   └── wikipedia_service.py
│   │
│   ├── tests/
│   │   └── test_api.py
│   │
│   ├── .env.example
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── hooks/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── translations/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── .env.example
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

Install the following before running the application:

- Python 3.10 or later
- Node.js 18 or later
- npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Healthcare-System.git
cd Healthcare-System
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Backend Setup

Open a terminal in the project directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows CMD:

```cmd
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your environment file:

```cmd
copy .env.example .env
```

### 3. Frontend Setup

Open a second terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create the frontend environment file:

```cmd
copy .env.example .env
```

---

## 🔑 Environment Configuration

The application supports optional LLM integration and MongoDB configuration.

Configure the backend settings in `backend/.env`:

```env
PORT=8000

LLM_API_KEY=
LLM_API_URL=https://api.openai.com/v1/chat/completions
LLM_MODEL=gpt-4o-mini

MONGODB_URI=
MONGODB_DATABASE=
```

- `LLM_API_KEY`: API key for an OpenAI-compatible language model provider.
- `LLM_API_URL`: Chat completion API endpoint.
- `LLM_MODEL`: Model identifier supported by your provider.
- `MONGODB_URI`: Optional MongoDB connection string.
- `MONGODB_DATABASE`: Database name.

**Note:** LLM and MongoDB configuration are optional. The application includes a local health guidance fallback when an LLM API is unavailable.

---

## ▶️ Running the Application

You need two terminals to run the backend and frontend.

### Start the Backend

From the `backend` directory, activate your virtual environment if necessary, then run:

```bash
python main.py
```

### Start the Frontend

From the `frontend` directory, run:

```bash
npm run dev
```
---

## 🧩 Application Modules

| Module | Description |
|---|---|
| Home | Introduction and navigation to application features |
| AI Health Assistant | Conversational interface for health-related questions |
| Symptom Guidance | Structured symptom input with duration and severity |
| Health Library | Educational health guides with search and filtering |
| Dashboard | Session metrics and quick access to features |
| About | Project information and safety details |

---

## 🧠 AI & Safety Architecture

The backend uses a layered approach to process user health concerns.

1. **Input Processing:** Receives the user's health concern and selected language.
2. **Emergency Detection:** Checks for selected emergency warning signs using multilingual, rule-based keyword detection.
3. **LLM Integration:** If configured, sends the request to an OpenAI-compatible language model API.
4. **Knowledge Base Fallback:** Uses locally available health guidance when the LLM service is unavailable or not configured.
5. **Structured Response:** Returns educational information with possible explanations, safe home-care guidance, and advice on when to consult a healthcare professional.

### Safety Considerations

- The application does not provide medical diagnoses.
- Emergency warning signs receive priority handling.
- Medication prescriptions and dosages are not provided.
- Users are advised to consult qualified healthcare professionals for medical concerns.

---

## 🧪 Running Tests

Navigate to the backend directory and execute:

```bash
python -m pytest tests/ -v
```

The test suite checks API functionality, multilingual responses, input validation, emergency warning detection, health topic retrieval, and application statistics.

---

## 🔮 Future Enhancements

- Expand multilingual health information.
- Improve speech recognition and voice accessibility.
- Enhance health topic coverage.
- Improve the user experience for low-bandwidth environments.
- Add further data-driven health analytics.

---

## 🩺 Medical Disclaimer

Rural Health Assistant is developed for educational, informational, and demonstration purposes only. It is not a certified medical device and does not provide clinical diagnoses, personalized treatment plans, or prescription dosages.

The information provided by this application should not replace professional medical advice. Always consult a qualified healthcare professional for medical concerns.

**For medical emergencies in India, call 108 or 112 or visit the nearest hospital emergency department.**

---

⭐ If you find this project useful, consider giving the repository a star.