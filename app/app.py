import streamlit as st
import pickle
import pandas as pd
import requests
import os
from dotenv import load_dotenv


# ===================== LOAD ENV =====================
load_dotenv()
API_KEY = os.getenv("TMDB_KEY")

if not API_KEY:
    st.error("API key not found. Please check your .env file.")
    st.stop()


# ===================== LOAD DATA =====================
@st.cache_data
def load_data():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    movies = pickle.load(open(os.path.join(BASE_DIR, "movies.pkl"), "rb"))
    similarity = pickle.load(open(os.path.join(BASE_DIR, "similarity.pkl"), "rb"))

    return movies, similarity

movies, similarity = load_data()


# ===================== POSTER FUNCTION =====================
@st.cache_data(show_spinner=False)
def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}"

    try:
        response = requests.get(url, timeout=5)

        if response.status_code != 200:
            return "https://via.placeholder.com/500x750?text=No+Poster"

        data = response.json()
        poster_path = data.get("poster_path")

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

    except requests.exceptions.RequestException:
        pass

    return "https://via.placeholder.com/500x750?text=Poster+Unavailable"


# ===================== RECOMMEND FUNCTION =====================
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names = []
    posters = []

    for i in movie_list:
        movie_id = movies.iloc[i[0]]["movie_id"]
        names.append(movies.iloc[i[0]]["title"])
        posters.append(fetch_poster(movie_id))

    return names, posters


# ===================== UI =====================
st.markdown("<h1 style='text-align:center;'>🎬 Movie Recommender System</h1>", unsafe_allow_html=True)
st.divider()

selected_movie = st.selectbox(
    "Select a movie",
    movies['title'].values
)


# ===================== BUTTON =====================
if st.button("Recommend"):

    with st.spinner("Finding best movies for you..."):
        names, posters = recommend(selected_movie)

    st.markdown("## 🎯 Recommended For You")

    cols = st.columns(5, gap="large")

    for col, name, poster in zip(cols, names, posters):
        with col:
            st.image(poster, width="stretch")
            st.markdown(
                f"<p style='text-align:center; font-weight:600'>{name}</p>",
                unsafe_allow_html=True
            )
