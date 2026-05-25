import streamlit as st
import pickle
import pandas as pd

# Page setup
st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS
st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(to bottom, #000000, #0b0f1a);
        color: white;
    }

    .title {
        text-align: center;
        font-size: 70px;
        font-weight: bold;
        color: #ff4b4b;
        margin-top: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 24px;
        color: #d1d1d1;
        margin-bottom: 40px;
    }

    .movie-card {
        background: #141414;
        padding: 25px;
        border-radius: 20px;
        text-align: center;
        border: 1px solid #2c2c2c;
        transition: 0.3s;
        box-shadow: 0px 4px 15px rgba(255,75,75,0.2);
        margin-bottom: 20px;
    }

    .movie-card:hover {
        transform: scale(1.05);
        box-shadow: 0px 6px 25px rgba(255,75,75,0.6);
    }

    .movie-title {
        font-size: 22px;
        font-weight: bold;
        color: white;
        margin-top: 10px;
    }

    .stButton>button {
        width: 100%;
        background: linear-gradient(to right, #ff416c, #ff4b2b);
        color: white;
        font-size: 20px;
        border-radius: 15px;
        height: 3.5em;
        border: none;
        font-weight: bold;
    }

    .stButton>button:hover {
        background: linear-gradient(to right, #ff4b2b, #ff416c);
        transform: scale(1.02);
    }

    .footer {
        text-align: center;
        margin-top: 50px;
        color: gray;
        font-size: 16px;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# Load trained files
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Recommendation function
def recommend(movie):

    movie_index = movies[
        movies['title'] == movie
    ].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:7]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies

# Hero Section
st.markdown(
    "<div class='title'>🎬 CineMatch AI</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Your Personal AI-Powered Movie Universe 🍿</div>",
    unsafe_allow_html=True
)

# Banner
st.image(
    "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?q=80&w=1200&auto=format&fit=crop",
    width=1200
)

st.markdown("## 🔥 Discover Movies Like Your Favorites")

# Dropdown
selected_movie = st.selectbox(
    "🎥 Choose Your Favorite Movie",
    movies['title'].values
)

# Recommendation button
if st.button("🚀 Show Recommendations"):

    recommendations = recommend(selected_movie)

    st.markdown("## 🍿 Recommended Movies")

    cols = st.columns(3)

    for index, movie in enumerate(recommendations):

        with cols[index % 3]:

            st.markdown(
                f"""
                <div class='movie-card'>
                    <div style='font-size:50px;'>🎞️</div>
                    <div class='movie-title'>{movie}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

# Sidebar
st.sidebar.title("🎬 CineMatch AI")

st.sidebar.success("AI Movie Recommendation System")

st.sidebar.markdown(
    """
    ### ⚡ Technologies Used

    - NLP
    - TF-IDF Vectorization
    - Cosine Similarity
    - Machine Learning
    - Streamlit

    ### 🎯 Features

    ✅ Smart Recommendations
    ✅ AI-Based Similarity
    ✅ Modern Cinematic UI
    ✅ Real Movie Dataset
    """
)

# Footer
st.markdown(
    "<div class='footer'>🍿 Made with Python, AI & Streamlit</div>",
    unsafe_allow_html=True
)