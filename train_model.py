import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline

# Load dataset
df = pd.read_csv("data/careers.csv")

X = df["skills"]
y = df["career"]

# ML Pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", RandomForestClassifier(n_estimators=100))
])

# Train model
model.fit(X, y)

# Save model
joblib.dump(model, "models/career_model.pkl")

print("✅ Model trained and saved successfully!")