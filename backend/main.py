from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel

import joblib

from feature_extractor import analyzer
from text_analyzer import analyzer as text_analyzer

# =========================
# LOAD AI MODELS
# =========================

print("\nLoading SentinelAI models...\n")

url_model = joblib.load("model.pkl")

text_model = joblib.load("text_model.pkl")

vectorizer = joblib.load("vectorizer.pkl")

print("Models loaded successfully.\n")

# =========================
# CREATE FASTAPI APP
# =========================

app = FastAPI(
    title="SentinelAI Backend",
    description="AI-powered cybersecurity detection API",
    version="1.0"
)

# =========================
# ENABLE CORS
# =========================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# REQUEST MODELS
# =========================

class URLRequest(BaseModel):
    url: str


class TextRequest(BaseModel):
    text: str


# =========================
# TRUSTED DOMAINS
# =========================

trusted_domains = [

    "google.com",
    "youtube.com",
    "github.com",
    "microsoft.com",
    "amazon.com",
    "amazon.in",
    "openai.com",
    "chatgpt.com",
    "wikipedia.org",
    "linkedin.com",
    "paypal.com",
    "apple.com",
    "facebook.com",
    "instagram.com",
    "x.com",
    "twitter.com",
    "netflix.com"
]

# =========================
# URL PHISHING DETECTION
# =========================

@app.post("/scan-url")
def scan_url(data: URLRequest):

    try:

        url = data.url.strip()

        # =========================
        # FEATURE EXTRACTION
        # =========================

        features = analyzer.extract_features(url)

        # =========================
        # MODEL PREDICTION
        # =========================

        probability = url_model.predict_proba(
            [features]
        )[0][1]

        risk_score = round(
            probability * 100,
            2
        )

        # =========================
        # DOMAIN CLEANING
        # =========================

        clean_url = url.replace(
            "https://",
            ""
        ).replace(
            "http://",
            ""
        ).split("/")[0]

        clean_url = clean_url.replace(
            "www.",
            ""
        )

        # =========================
        # TRUSTED DOMAIN OVERRIDE
        # =========================

        if clean_url in trusted_domains:

            risk_score = min(
                risk_score,
                5
            )

        # =========================
        # STATUS DETECTION
        # =========================

        if risk_score >= 70:

            status = "danger"

            explanation = (
                "High phishing probability detected."
            )

        elif risk_score >= 40:

            status = "warning"

            explanation = (
                "Suspicious website behavior detected."
            )

        else:

            status = "safe"

            explanation = (
                "Website appears safe."
            )

        # =========================
        # RESPONSE
        # =========================

        return {

    "success": True,

    "type": "url_scan",

    "url": url,

    "risk_score": risk_score,

    "status": status,

    "ai_explanation": explanation,

    "reasons": [
        explanation
    ]
}

    except Exception as e:

        return {

            "success": False,

            "error": str(e)
        }


# =========================
# TEXT SCAM DETECTION
# =========================

@app.post("/scan-text")
def scan_text(data: TextRequest):

    try:

        text = data.text.strip()

        # =========================
        # CLEAN TEXT
        # =========================

        cleaned = text_analyzer.clean_text(text)

        # =========================
        # VECTORIZATION
        # =========================

        vector = vectorizer.transform(
            [cleaned]
        )

        # =========================
        # MODEL PREDICTION
        # =========================

        probability = text_model.predict_proba(
            vector
        )[0][1]

        risk_score = round(
            probability * 100,
            2
        )

        # =========================
        # STATUS DETECTION
        # =========================

        if risk_score >= 70:

            status = "scam"

            explanation = (
                "This message contains phishing/scam patterns."
            )

        elif risk_score >= 40:

            status = "suspicious"

            explanation = (
                "This message contains suspicious wording."
            )

        else:

            status = "safe"

            explanation = (
                "No major scam indicators detected."
            )

        # =========================
        # RESPONSE
        # =========================

        return {

            "success": True,

            "type": "text_scan",

            "text": text,

            "risk_score": risk_score,

            "status": status,

            "explanation": explanation
        }

    except Exception as e:

        return {

            "success": False,

            "error": str(e)
        }


# =========================
# ROOT ROUTE
# =========================

@app.get("/")
def root():

    return {

        "message": "SentinelAI Backend Running",

        "status": "online"
    }


# =========================
# HEALTH CHECK
# =========================

@app.get("/health")
def health_check():

    return {

        "backend": "running",

        "url_model": "loaded",

        "text_model": "loaded"
    }