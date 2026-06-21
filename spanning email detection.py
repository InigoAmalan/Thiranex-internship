import re
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.pipeline import FeatureUnion
from sklearn.pipeline import Pipeline

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

import matplotlib.pyplot as plt
import seaborn as sns


# --------------------------------------------------
# Custom URL Feature Extractor
# --------------------------------------------------

class URLFeatures(BaseEstimator, TransformerMixin):

    def fit(self, X, y=None):
        return self

    def transform(self, X):

        features = []

        phishing_keywords = [
            "verify",
            "login",
            "account",
            "update",
            "bank",
            "secure",
            "password",
            "click",
            "urgent",
            "winner"
        ]

        for email in X:

            urls = re.findall(r'https?://\S+|www\.\S+', email)

            url_count = len(urls)

            suspicious_words = sum(
                word in email.lower()
                for word in phishing_keywords
            )

            long_url_count = sum(
                len(url) > 30
                for url in urls
            )

            digit_count = sum(
                c.isdigit()
                for c in email
            )

            features.append([
                url_count,
                suspicious_words,
                long_url_count,
                digit_count
            ])

        return np.array(features)


# --------------------------------------------------
# Load Dataset
# --------------------------------------------------

df = pd.read_csv("emails.csv")

X = df["text"]
y = df["label"]

# --------------------------------------------------
# Feature Engineering
# --------------------------------------------------

combined_features = FeatureUnion([

    (
        "text_features",
        TfidfVectorizer(
            stop_words="english",
            max_features=5000
        )
    ),

    (
        "url_features",
        URLFeatures()
    )
])

# --------------------------------------------------
# Model Pipeline
# --------------------------------------------------

model = Pipeline([
    ("features", combined_features),
    ("classifier", RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ))
])

# --------------------------------------------------
# Train/Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------------------------------
# Training
# --------------------------------------------------

model.fit(X_train, y_train)

# --------------------------------------------------
# Prediction
# --------------------------------------------------

y_pred = model.predict(X_test)

# --------------------------------------------------
# Evaluation
# --------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nAccuracy:", round(accuracy * 100, 2), "%")

print("\nClassification Report")
print(classification_report(y_test, y_pred))

# --------------------------------------------------
# Confusion Matrix
# --------------------------------------------------

cm = confusion_matrix(y_test, y_pred)

plt.figure(figsize=(6, 4))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Safe", "Phishing"],
    yticklabels=["Safe", "Phishing"]
)

plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.show()

# --------------------------------------------------
# Test New Email
# --------------------------------------------------

new_email = """
URGENT: Your bank account has been locked.
Click http://secure-bank-login-update.com
to verify your account immediately.
"""

prediction = model.predict([new_email])[0]

print("\nEmail Classification:", prediction.upper())