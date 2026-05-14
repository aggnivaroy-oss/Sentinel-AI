# SentinelAI Setup & Deployment Guide

## 🛠️ Backend Setup
1. Navigate to `/backend`.
2. Install dependencies: `pip install -r requirements.txt`.
3. Start the server: `uvicorn main:app --reload`.
4. The local AI engine is now active at `http://localhost:8000`.

## 🌐 Frontend (PWA) Setup
1. Navigate to `/frontend`.
2. Install dependencies: `npm install`.
3. Run development server: `npm run dev`.
4. Access at `http://localhost:3000`.
5. To test PWA features, run `npm run build` and then `npm run start`.

## 🛡️ Browser Extension Setup
1. Open Chrome/Brave and go to `chrome://extensions`.
2. Enable "Developer mode".
3. Click "Load unpacked" and select the `/extension` folder.

## 🤖 AI Logic (Offline)
The system uses a heuristic engine (`backend/analyzer.py`) that analyzes:
- URL structure and entropy.
- Brand impersonation (typosquatting).
- Suspicious keyword frequency.
- TLD reputation.

## 🌍 Multilingual Support
Toggle languages by navigating to:
- `/en` (English)
- `/hi` (Hindi)
- `/bn` (Bengali)
- `/ta` (Tamil)

The voice system will automatically adjust its accent based on the selected language.
