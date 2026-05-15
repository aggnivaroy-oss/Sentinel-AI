from pyzbar.pyzbar import decode

from PIL import Image

import joblib

from feature_extractor import analyzer

# =========================
# LOAD PHISHING MODEL
# =========================

model = joblib.load("model.pkl")

# =========================
# QR DETECTOR
# =========================

def analyze_qr(image_path):

    try:

        # Open image

        image = Image.open(image_path)

        # Decode QR

        decoded_objects = decode(image)

        if not decoded_objects:

            print("\nNo QR code detected.\n")

            return

        # =========================
        # READ QR CONTENT
        # =========================

        qr_data = decoded_objects[0].data.decode("utf-8")

        print("\n=========================")
        print("QR CONTENT")
        print("=========================\n")

        print(qr_data)

        # =========================
        # URL ANALYSIS
        # =========================

        features = analyzer.extract_features(qr_data)

        prediction = model.predict([features])[0]

        probability = model.predict_proba([features])[0][1]

        risk_score = round(probability * 100, 2)

        print("\n=========================")
        print("THREAT ANALYSIS")
        print("=========================\n")

        print("Risk Score:", risk_score)

        if risk_score >= 70:

            print("Status: DANGEROUS")

            print(
                "AI detected phishing indicators in this QR destination."
            )

        elif risk_score >= 40:

            print("Status: SUSPICIOUS")

            print(
                "This QR code may redirect to a suspicious website."
            )

        else:

            print("Status: SAFE")

            print(
                "No major phishing indicators detected."
            )

        print()

    except Exception as e:

        print("\nError analyzing QR code.\n")

        print(e)


# =========================
# MAIN LOOP
# =========================

while True:

    image_path = input(
        "\nEnter QR image path (or type exit): "
    )

    if image_path.lower() == "exit":
        break

    analyze_qr(image_path)
