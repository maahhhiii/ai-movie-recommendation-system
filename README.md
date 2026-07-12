# 🎬 AI Movie Recommendation System

## 📌 Overview

The AI Movie Recommendation System is a content-based recommendation application built using **Python**, **Scikit-learn**, and **Streamlit**. It recommends similar movies based on their genres, keywords, cast, director, and overview using **TF-IDF Vectorization** and **Cosine Similarity**.

This project demonstrates the complete machine learning workflow, including data preprocessing, feature engineering, model creation, recommendation generation, and deployment through an interactive Streamlit web application.

---

## 🚀 Features

- 🎥 Content-Based Movie Recommendation
- 📂 Uses TMDB Movie Dataset
- 🔍 Movie Search
- ⭐ Top-N Movie Recommendations
- 🧠 TF-IDF Vectorization
- 📊 Cosine Similarity Algorithm
- 🌐 Interactive Streamlit Interface
- 💾 Model Saved Using Joblib
- 📁 Clean Modular Project Structure

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit

```bash
git clone https://github.com/your-username/AI-Movie-Recommendation-System.git
cd AI-Movie-Recommendation-System
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Train the Model

```bash
python src/train.py
```

This creates:

```
model/similarity.pkl
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Open the browser:

```
http://localhost:8501
```

---

## 🧠 How It Works

1. Load the movie dataset.
2. Select important movie attributes:
   - Genres
   - Keywords
   - Cast
   - Director
   - Overview
3. Combine all text features.
4. Convert text into numerical vectors using **TF-IDF Vectorizer**.
5. Compute similarity using **Cosine Similarity**.
6. Save the similarity matrix.
7. Recommend the most similar movies based on the selected title.

---

## 📷 Application Workflow

```
Movie Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Feature Engineering
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Cosine Similarity Matrix
      │
      ▼
Save Model
      │
      ▼
Streamlit Web App
      │
      ▼
Movie Recommendations
```

---

## 📊 Machine Learning Concepts Used

- Natural Language Processing (TF-IDF)
- Feature Engineering
- Cosine Similarity
- Content-Based Recommendation System
- Text Vectorization

---

## 🎯 Future Improvements

- Display Movie Posters (TMDB API)
- Genre-Based Filtering
- Search Suggestions
- IMDb Ratings
- Release Year Filter
- Similarity Percentage
- User Authentication
- Deploy on Streamlit Cloud

---

## 👨‍💻 Author

**Mahi**

Computer Science Engineering Student

---

## 📄 License

This project is developed for educational and portfolio purposes.
