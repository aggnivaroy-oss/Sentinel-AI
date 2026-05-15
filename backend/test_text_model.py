import joblib

from text_analyzer import analyzer

# =========================
# LOAD MODEL
# =========================

model = joblib.load("text_model.pkl")

vectorizer = joblib.load("vectorizer.pkl")

print("\n=========================")
print("SentinelAI Scam Detector")
print("=========================\n")

while True:

    text = input("Enter SMS/Email: ")

    # Exit condition

    if text.lower() == "exit":
        break

    # =========================
    # CLEAN TEXT
    # =========================

    cleaned = analyzer.clean_text(text)

    # =========================
    # VECTORIZATION
    # =========================

    vector = vectorizer.transform([cleaned])

    # =========================
    # PREDICTION
    # =========================

    prediction = model.predict(vector)[0]

    probability = model.predict_proba(vector)[0][1]

    risk_score = round(probability * 100, 2)

    # =========================
    # RESULTS
    # =========================

    print("\n=========================")

    print("Risk Score:", risk_score)

    if risk_score >= 70:

        print("Status: SCAM")

        print("AI Analysis:")

        print(
            "This message contains patterns commonly used in phishing or scam attacks."
        )

    elif risk_score >= 40:

        print("Status: SUSPICIOUS")

        print("AI Analysis:")

        print(
            "This message contains some suspicious language patterns."
        )

    else:

        print("Status: SAFE")

        print("AI Analysis:")

        print(
            "No major scam indicators detected."
        )

    print("=========================\n")