import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

import joblib

from feature_extractor import analyzer

# =========================
# LOAD DATASET
# =========================

print("\nLoading dataset...\n")

df = pd.read_csv(
    "datasets/phishing_urls.csv",
    on_bad_lines="skip",
    encoding_errors="ignore"
)

print(df.head())

print("\nDataset loaded successfully.")

# =========================
# EXTRACT FEATURES + LABELS
# =========================

print("\nExtracting features...\n")

X = []
y = []

skipped = 0

for index, row in df.iterrows():

    try:

        # =========================
        # URL + LABEL
        # =========================

        url = str(row["URL"]).strip()

        label = str(row["Label"]).strip().lower()

        # Skip empty URLs

        if len(url) < 5:
            skipped += 1
            continue

        # =========================
        # FEATURE EXTRACTION
        # =========================

        features = analyzer.extract_features(url)

        # Ensure features valid

        if not features:
            skipped += 1
            continue

        X.append(features)

        # =========================
        # LABEL CONVERSION
        # =========================

        if label == "good":

            y.append(0)

        elif label == "bad":

            y.append(1)

        else:

            skipped += 1

            X.pop()

            continue

    except Exception:

        skipped += 1

        continue

# =========================
# VERIFY DATA
# =========================

print("\n=========================")
print("DATA PREPROCESSING")
print("=========================\n")

print("Valid samples:", len(X))

print("Valid labels:", len(y))

print("Skipped samples:", skipped)

# Ensure alignment

if len(X) != len(y):

    raise Exception(
        f"Mismatch detected: X={len(X)} y={len(y)}"
    )

# =========================
# TRAIN TEST SPLIT
# =========================

print("\nSplitting dataset...\n")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training samples:", len(X_train))

print("Testing samples:", len(X_test))

# =========================
# CREATE MODEL
# =========================

print("\nCreating model...\n")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

# =========================
# TRAIN MODEL
# =========================

print("\nTraining model...\n")

model.fit(X_train, y_train)

print("\nModel training completed.")

# =========================
# TEST MODEL
# =========================

print("\nTesting model...\n")

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

# =========================
# PERFORMANCE REPORT
# =========================

print("\n=========================")
print("MODEL PERFORMANCE")
print("=========================\n")

print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:\n")

print(classification_report(
    y_test,
    predictions
))

print("\nConfusion Matrix:\n")

print(confusion_matrix(
    y_test,
    predictions
))

# =========================
# SAVE MODEL
# =========================

joblib.dump(model, "model.pkl")

print("\n=========================")
print("MODEL SAVED")
print("=========================\n")

print("Saved as: model.pkl")