import os
import joblib

# Get project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load similarity matrix and dataframe
MODEL_PATH = os.path.join(BASE_DIR, "model", "similarity.pkl")
similarity, df = joblib.load(MODEL_PATH)


def recommend(movie_name, top_n=5):
    """
    Recommend similar movies based on the selected movie.
    """

    movie_name = movie_name.lower().strip()

    matches = df[df["title"].str.lower() == movie_name]

    if matches.empty:
        return None

    movie_index = matches.index[0]

    similarity_scores = list(enumerate(similarity[movie_index]))

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommended_movies = []

    for movie in similarity_scores[1:top_n + 1]:
        recommended_movies.append(df.iloc[movie[0]]["title"])

    return recommended_movies