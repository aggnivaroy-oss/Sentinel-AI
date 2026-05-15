import pandas as pd

from sklearn.model_selection import train_test_split

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report

import joblib

from text_analyzer import analyzer

# =========================
# LOAD ORIGINAL DATASET
# =========================

print("\nLoading datasets...\n")

df1 = pd.read_csv(
    "datasets/spam.csv",
    encoding="latin-1"
)

df1 = df1[["v1", "v2"]]

df1.columns = ["label", "message"]

# =========================
# LOAD CUSTOM DATASET
# =========================

df2 = pd.read_csv(
    "datasets/custom_scams.csv"
)

# =========================
# COMBINE DATASETS
# =========================

df = pd.concat([df1, df2])

print(df.head())

# =========================
# CLEAN TEXT
# =========================

print("\nCleaning text...\n")

df["message"] = df["message"].apply(
    analyzer.clean_text
)

# =========================
# LABEL CONVERSION
# =========================

df["label"] = df["label"].map({
    "ham": 0,
    "spam": 1
})

# =========================
# FEATURES + LABELS
# =========================

X = df["message"]

y = df["label"]

# =========================
# TF-IDF VECTORIZATION
# =========================

print("\nVectorizing text...\n")

vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

X = vectorizer.fit_transform(X)

# =========================
# TRAIN TEST SPLIT
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =========================
# CREATE MODEL
# =========================

print("\nTraining model...\n")

model = LogisticRegression()

model.fit(X_train, y_train)

# =========================
# TEST MODEL
# =========================

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\n=========================")
print("MODEL PERFORMANCE")
print("=========================\n")

print("Accuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report:\n")

print(classification_report(
    y_test,
    predictions
))

# =========================
# SAVE MODEL
# =========================

joblib.dump(model, "text_model.pkl")

joblib.dump(vectorizer, "vectorizer.pkl")

print("\nModel saved successfully.")