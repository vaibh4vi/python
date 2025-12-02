import streamlit as st

st.set_page_config(page_title="Letterboxd Demo", layout="wide")

# --- HEADER ---
st.title("🎬 Letterboxd Demo")
st.write("A simple mock interface inspired by Letterboxd.")

# --- SAMPLE MOVIE DATA ---
movies = [
    {
        "title": "Inception",
        "year": 2010,
        "rating": 4.5,
        "review": "Mind-bending and visually stunning.",
        "poster": "https://image.tmdb.org/t/p/w500/qmDpIHrmpJINaRKAfWQfftjCdyi.jpg"
    },
    {
        "title": "La La Land",
        "year": 2016,
        "rating": 4.0,
        "review": "A stylish and emotional musical.",
        "poster": "https://image.tmdb.org/t/p/w500/uDO8zWDhfWwoFdKS4fzkUJt0Rf0.jpg"
    },
    {
        "title": "The Dark Knight",
        "year": 2008,
        "rating": 5.0,
        "review": "One of the best superhero films ever made.",
        "poster": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg"
    }
]

# --- MOVIE LIST UI ---
st.subheader("Popular Films")

cols = st.columns(3)

for i, movie in enumerate(movies):
    with cols[i]:
        st.image(movie["poster"], use_column_width=True)
        st.markdown(f"### {movie['title']} ({movie['year']})")
        st.markdown(f"⭐ **{movie['rating']} / 5**")
        st.caption(movie["review"])

# --- LOG A REVIEW ---
st.subheader("Log a Review")
movie_choice = st.selectbox("Choose a movie:", [m["title"] for m in movies])
user_rating = st.slider("Your rating", 0.0, 5.0, 3.0, 0.5)
user_review = st.text_area("Your review")

if st.button("Submit Review"):
    st.success("Your review has been submitted! (Demo only)")
    st.write(f"**Movie:** {movie_choice}")
    st.write(f"**Rating:** ⭐ {user_rating}")
    st.write(f"**Review:** {user_review}")
