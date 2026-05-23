SpeakElevate AI 🎤
An AI-Powered Speech Analysis Platform that analyzes speech recordings, evaluates communication quality, generates AI-based speech improvements, and tracks speaking performance through an interactive dashboard.


🚀 Features
* 🎙 Speech Recording & Analysis
* 🧠 AI-Powered Speech Improvement
* 💡 Personalized AI Suggestions
* 📊 Confidence & Clarity Scoring
* 😊 Sentiment Analysis
* 🔍 Filler Word Detection
* 📈 Performance Tracking Dashboard
* 🔐 User Authentication System
* 🗂 Speech History Storage
* 🤖 Dynamic Topic Generation using Gemini API


🛠 Tech Stack
Frontend
* Streamlit

Backend
* FastAPI

AI / ML
* OpenAI Whisper
* Google Gemini API
* Scikit-learn
* NLP (NLTK, TextBlob)

Database
* MySQL
* SQLAlchemy ORM


🧠 How It Works
1. User records speech through Streamlit UI.
2. Audio is sent to FastAPI backend.
3. Whisper converts speech → text.
4. NLP & ML models analyze:
    * filler words
    * clarity
    * confidence
    * sentiment
5. Gemini API generates:
    * improved speech version
    * personalized speaking suggestions
6. Results are stored in MySQL database.
7. Dashboard visualizes user speaking progress.


⚙️ Installation
✅ Clone Repository
git clone <your-github-repo-link>
cd SpeakElevateAI

✅ Create Virtual Environment: python -m venv venv
➤ Activate Environment:
Mac/Linux: source venv/bin/activate
Windows: venv\Scripts\activate

✅ Install Dependencies :pip install -r requirements.txt
▶ Run Backend :uvicorn backend.main:app --reload
▶ Run Frontend :streamlit run frontend/Profile.py

✅ Environment Variables
➤ Create a .env file:
GEMINI_API_KEY=your_api_key
DATABASE_URL=mysql+pymysql://username:password@localhost/speakelevate

⭐ Project Highlights
* Built complete Full Stack AI application
* Integrated Speech Recognition + NLP + Generative AI
* Implemented Authentication & Database Storage
* Used Gemini API for intelligent speech enhancement
* Developed ML-based speech evaluation system