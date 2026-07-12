import streamlit as st
from src.preprocess import load_data
from src.recommend import recommend

# Page Configuration
st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.title("🎬 AI Movie Recommendation System")
st.write("Get movie recommendations based on your favorite movie!")

# Load Dataset
df = load_data()

# Movie List
movie_list = sorted(df["title"].dropna().unique())

# Dropdown
selected_movie = st.selectbox(
    "Select a Movie",
    movie_list
)

# Number of Recommendations
top_n = st.slider(
    "Number of Recommendations",
    min_value=1,
    max_value=10,
    value=5
)

# Recommend Button
if st.button("Recommend"):

    recommendations = recommend(selected_movie, top_n)

    if recommendations is None:
        st.error("Movie not found!")
    else:
        st.success("Recommended Movies")

        for i, movie in enumerate(recommendations, start=1):
            st.write(f"🎥 {i}. {movie}")

st.markdown("---")
st.caption("Developed using Python, Scikit-learn and Streamlit")