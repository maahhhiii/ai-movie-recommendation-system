import os
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import load_data

# Load dataset
df = load_data()

# Combine text columns
df["combined_features"] = (
    df["genres"] + " " +
    df["keywords"] + " " +
    df["cast"] + " " +
    df["director"] + " " +
    df["overview"]
)

print("Creating TF-IDF matrix...")

vectorizer = TfidfVectorizer(stop_words="english")

feature_vectors = vectorizer.fit_transform(df["combined_features"])

print("Calculating similarity matrix...")

similarity = cosine_similarity(feature_vectors)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "model")

os.makedirs(MODEL_DIR, exist_ok=True)

MODEL_PATH = os.path.join(MODEL_DIR, "similarity.pkl")

joblib.dump((similarity, df), MODEL_PATH)

print("Model saved successfully!")
print(MODEL_PATH)