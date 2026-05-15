import joblib

from feature_extractor import analyzer

# =========================
# LOAD MODEL
# =========================

model = joblib.load("model.pkl")

print("\nSentinelAI Phishing Detector Ready\n")

while True:

    url = input("Enter URL: ")

    try:

        # Extract features

        features = analyzer.extract_features(url)

        # Predict

        prediction = model.predict([features])[0]

        probability = model.predict_proba([features])[0][1]

        risk_score = round(probability * 100, 2)

        print("\n=========================")

        print("Risk Score:", risk_score)

        if risk_score >= 70:

            print("Status: DANGEROUS")

        elif risk_score >= 40:

            print("Status: WARNING")

        else:

            print("Status: SAFE")

        print("=========================\n")

    except Exception as e:

        print("\nError analyzing URL\n")

        print(e)