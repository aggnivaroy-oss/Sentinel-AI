# 🛡️ SentinelAI - Full Offline Multilingual AI Cybersecurity

SentinelAI is a production-quality AI-powered phishing, scam, and fake website detection system. Built for the Codorra 2026 Hackathon, it features offline-first detection, multilingual support (English, Hindi, Bengali, Tamil), and a futuristic cybersecurity UI.

## 🚀 Key Features
- **Offline AI Detection**: Local ML models for phishing and scam analysis.
- **Multilingual Support**: UI and voice warnings in 4 languages.
- **PWA Ready**: Installable and works without internet.
- **Browser Extension**: Real-time protection while you browse.
- **QR & Text Scanner**: Extract and analyze links from images and messages.

## 🛠️ Tech Stack
- **Frontend**: Next.js 14, Tailwind CSS, Framer Motion, `next-pwa`, `next-intl`.
- **Backend**: FastAPI (Python 3.10+), SQLite/MongoDB.
- **AI/ML**: Scikit-learn, ONNX, HuggingFace, Gemini API (Online mode).

## 📂 Project Structure
- `/frontend`: Next.js PWA application.
- `/backend`: FastAPI server and local analysis engine.
- `/extension`: Chrome Extension (SentinelAI Shield).
- `/ai_models`: Serialized ML models for offline use.

## 🚦 Quick Start
### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## 🔒 License
MIT - Codorra 2026 Hackathon
