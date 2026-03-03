# 🎬 Movie Recommender System

A content-based Movie Recommendation System built using **Python and Streamlit** that suggests similar movies based on cosine similarity and fetches real-time posters using the TMDB API.

---

## 🚀 Live Demo

🔗 **Deployed Application:**  
(https://movies-recommender-system-by-abhas.streamlit.app/)
---

## 📌 Project Overview

This project implements a content-based filtering recommendation system that recommends movies similar to a selected title using a precomputed similarity matrix.

The system:
- Identifies similar movies using cosine similarity
- Fetches real-time movie posters from TMDB
- Displays recommendations in a clean, interactive Streamlit UI

---

## ✨ Features

- Content-based movie recommendation
- Top 5 similar movie suggestions
- Real-time TMDB API integration for posters
- Fallback handling for missing posters
- Secure API key management using `.env`
- Streamlit caching for optimized performance
- Clean, responsive 5-column layout UI

---

## 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- Pickle
- Requests
- TMDB API
- python-dotenv

---

## ⚙️ How It Works

1. Movie metadata and similarity matrix are loaded from `.pkl` files.
2. User selects a movie from the dropdown.
3. The system retrieves similarity scores for that movie.
4. Top 5 most similar movies are selected.
5. Posters are fetched dynamically using the TMDB API.
6. Recommendations are displayed with titles and posters.

---

## 📂 Repository Structure
```
Movie-Recommender-System/
│
├── app.py # Main Streamlit application
├── movies.pkl # Preprocessed movie dataset
├── similarity.pkl # Precomputed similarity matrix
├── requirements.txt # Project dependencies
├── .env # Environment variable file (API key)
└── README.md # Project documentation
```
---

## 🔐 Environment Variable Setup

Create a `.env` file in the root directory:
```
TMDB_KEY=your_tmdb_api_key_here
```

You can obtain your API key from:  
https://www.themoviedb.org/

---

## ▶️ Run Locally

Install dependencies:
```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📊 Future Improvements

- Add movie overview/description in recommendations
- Add genre-based filtering
- Add collaborative filtering approach
- Improve UI styling with custom themes

---

## ⚠️ Disclaimer

This project is built for educational and demonstration purposes only.
