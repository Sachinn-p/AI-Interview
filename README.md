# AI Interview

[![CI](https://github.com/rahulprajapati08/AI-InterviewSim/actions/workflows/ci.yml/badge.svg)](https://github.com/rahulprajapati08/AI-InterviewSim/actions/workflows/ci.yml)
[![Docker Image](https://img.shields.io/badge/docker-ready-blue.svg)](https://hub.docker.com/)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)
[![React](https://img.shields.io/badge/frontend-react-61DAFB?logo=react&logoColor=white)](https://reactjs.org/)
[![Open Source](https://badgen.net/badge/status/open%20source/green)](https://github.com/rahulprajapati08/AI-InterviewSim)

# 🌟 AI InterviewSim
**Empowering the next generation of interview preparation through intelligence, interaction, and insight.**


---

## 🧭 Overview  
**AI InterviewSim** is a next-generation, full-stack platform that redefines how candidates prepare for interviews.  
By merging artificial intelligence, behavioral analytics, and immersive interaction, it replicates the rhythm of a real interview — guiding users from uncertainty to confidence.  

This system seamlessly integrates voice communication, coding challenges, and AI-driven behavioral insights within a refined, modern interface — offering not just a test of skill, but a journey of self-improvement.

---

## 🚀 Key Features  

- 🎙️ **Voice-to-Voice Interaction**  
  Engage in dynamic conversations with an AI recruiter that responds naturally in real-time, mimicking real interview dynamics.  

- 🧑‍💻 **Live Coding Environment**  
  Solve technical and DSA problems within an integrated editor featuring real-time evaluation and AI hints.  

- 📹 **Behavioral & Visual Analysis**  
  Advanced computer vision models assess eye contact, posture, and focus to mirror the scrutiny of real-world interviews.  

- 📊 **Confidence & Fluency Metrics**  
  AI interprets vocal tone, pacing, and clarity to quantify confidence, hesitation, and composure.  

- 📝 **Comprehensive Performance Reports**  
  Each session concludes with detailed analytics — highlighting strengths, pinpointing weaknesses, and tracking progress.  

- 🎯 **Smart Learning Recommendations**  
  Personalized topic and course suggestions help candidates refine their preparation strategy intelligently.  

- 🔐 **Secure & Scalable Architecture**  
  Powered by JWT-based authentication, microservices design, and CI/CD pipelines via GitHub Actions.  

---

## 🌈 Vision  
**AI InterviewSim** isn’t just a preparation tool — it’s a mirror reflecting your growth.  
It envisions a world where interview readiness is not about memorization, but transformation —  
where every mock session becomes a dialogue between human potential and artificial intelligence.  

---








## 🧠 Tech Stack

- **Backend**: FastAPI, LangChain, MongoDB
- **Frontend**: React.js + Vite
- **Voice**: Whisper , SpeechSynthesizer
- **LLM**: Groq (LLaMA 4, Qwen) 
- **Auth**: JWT
- **CI/CD**: GitHub Actions
- **Containerization**: Docker

---

## ⚙️ Setup Instructions

1. **Clone this repo:**
   ```bash
   git clone https://github.com/rahulprajapati08/AI-InterviewSim.git
   cd AI-InterviewSim
2. Create .env file:
    ```bash
    MONGO_URL=your_mongo_uri
    DB_NAME = your_db_name
    DEFAULT_GROQ_API_KEY=your_groq_key
3. Install Dependencies   
    ```bash
    cd backend
    pip install -r requirements.txt
4. Run the Server
   ```bash
   uvicorn app:app --reload --port 5000
5. Frontend (React)
   ```bash
   cd ai-interviewsim
    npm install
    npm run dev


