import streamlit as st
import pickle
import pandas as pd
import requests

# Load model
movies = pickle.load(open("movies.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))


# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Netflix Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# TMDB API Key
# -------------------------------
API_KEY = "7787b513fb52be7aecfbfb9820a37da9"

# -------------------------------
# Fetch Poster
# -------------------------------
import requests

API_KEY = "7787b513fb52be7aecfbfb9820a37da9"

def fetch_poster(movie_id):

    try:

        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}"

        response = requests.get(url, timeout=10)

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:

            return "https://image.tmdb.org/t/p/w500" + poster_path

    except Exception as e:

        print(e)

    return "https://via.placeholder.com/500x750?text=No+Poster"

# -------------------------------
# Recommendation Function
# -------------------------------
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movie_list:

        movie_id = movies.iloc[i[0]]["movie_id"]

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        recommended_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movies, recommended_posters

# -------------------------------
# CSS
# -------------------------------
st.markdown("""
<style>

.stApp{
    background-color:#0E1117;
}

h1{
    text-align:center;
    color:#E50914;
    font-size:48px;
}

h3{
    color:white;
}

.stSelectbox label{
    color:white;
    font-size:20px;
}

div.stButton > button{
    width:100%;
    background:#E50914;
    color:white;
    border:none;
    border-radius:10px;
    height:55px;
    font-size:20px;
    font-weight:bold;
}

div.stButton > button:hover{
    background:#b20710;
}

.movie-title{
    text-align:center;
    color:white;
    font-size:18px;
    font-weight:bold;
    padding-top:10px;
}

</style>
""", unsafe_allow_html=True)

# Sidebar

st.sidebar.title("🎬 Movie Recommender")

st.sidebar.markdown("---")

st.sidebar.write("### About")

st.sidebar.write("""
This Movie Recommendation System suggests 5 similar movies using
Content-Based Filtering.

**Technologies Used**

- Python
- Pandas
- Scikit-learn
- Streamlit
- TMDB API
""")

st.sidebar.markdown("---")

st.sidebar.success("ML Project")

# -------------------------------
# Title
# -------------------------------
st.markdown("<h1>🎬 Netflix Movie Recommender</h1>", unsafe_allow_html=True)

st.write("")

st.write("Choose a movie and discover similar movies instantly.")

# -------------------------------
# Dropdown
# -------------------------------
selected_movie = st.selectbox(
    "🎥 Select a Movie",
    movies["title"].values
)

# -------------------------------
# Recommend Button
# -------------------------------

if st.button("🍿 Recommend Movies"):

    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for i in range(5):

        with cols[i]:

            st.image(posters[i], use_container_width=True)

            st.markdown(
                f"""
                <div style='text-align:center;
                            color:white;
                            font-size:18px;
                            font-weight:bold;
                            padding-top:10px;
                            min-height:60px'>
                    {names[i]}
                </div>
                """,
                unsafe_allow_html=True
            )