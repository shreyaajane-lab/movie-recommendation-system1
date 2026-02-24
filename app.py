import streamlit as st
import pickle
import pandas as pd
import requests

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #141414;
}

/* Text */
h1 {
    color: #ffffff !important;
    font-weight: 800 !important;
    font-size: 42px !important;
    text-shadow: 0 2px 10px rgba(0,0,0,0.7);
}
h2, h3, h4, h5, h6, p, label {
    color: white;
}

/* Button */
div.stButton > button {
    background-color: #2c2f33;
    color: white;
    border-radius: 10px;
    padding: 10px 22px;
    font-size: 15px;
    font-weight: 600;
    border: 1px solid #444;
    transition: 0.3s;
}

div.stButton > button:hover {
    background-color: #3a3f45;
    transform: translateY(-2px);
}

/* Movie title */
.movie-title {
    font-size: 15px;
    font-weight: 600;
    text-align: center;
    margin-top: 8px;
}

/* Poster hover */
img {
    border-radius: 12px;
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

img:hover {
    transform: scale(1.03);
    box-shadow: 0px 8px 25px rgba(0,0,0,0.6);
}

.custom-label {
    color: #ffffff !important;
    font-size: 20px !important;
    font-weight: 800 !important;
    margin-bottom: 8px;
    letter-spacing: 0.4px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.7);
}

</style>
""", unsafe_allow_html=True)


# Fetch poster from TMDB
def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=ce094ef88bbb9647f739d4d2a19bda7f&language=en-US"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Poster"

    except Exception as e:
        print("Poster fetch error:", e)
        return "https://via.placeholder.com/500x750?text=Error"


# Recommendation logic
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    # Skip first movie (itself)
    movies_list = sorted(list(enumerate(distances)),
                         reverse=True,
                         key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# Load data
movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl','rb'))


# UI
st.title("Movie Recommendation System 🎬")
st.write("Discover movies similar to your taste 🍿")

st.markdown(
    "<p class='custom-label'>🎬 What kind of movies do you like?</p>",
    unsafe_allow_html=True
)

selected_movie_name = st.selectbox(
    "What kind of movies do you like?",
    movies['title'].values,
    label_visibility="collapsed"
)


# Button Click
if st.button("Recommend"):

    with st.spinner("Finding movies you’ll love 🍿..."):
        names, posters = recommend(selected_movie_name)

    # Show Selected Movie First
    selected_movie_id = movies[movies['title'] == selected_movie_name].movie_id.values[0]
    selected_poster = fetch_poster(selected_movie_id)

    st.subheader("Selected Movie")
    st.image(selected_poster, width=250)
    st.write(selected_movie_name)

    st.subheader("Recommended Movies")

    # Show Recommendations
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.image(posters[0])
        st.text(names[0])

    with col2:
        st.image(posters[1])
        st.text(names[1])

    with col3:
        st.image(posters[2])
        st.text(names[2])

    with col4:
        st.image(posters[3])
        st.text(names[3])

    with col5:
        st.image(posters[4])
        st.text(names[4])


st.divider()

st.markdown("""
<p style="text-align:center; color:#777; font-size:14px;">
Built with ❤️ using Streamlit & Machine Learning
</p>
""", unsafe_allow_html=True)
