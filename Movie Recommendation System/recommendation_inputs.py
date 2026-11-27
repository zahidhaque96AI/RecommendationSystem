import streamlit as st

def movie_input(movies):
    return st.selectbox (
         label= 'Enter the movie name',
         options=sorted(movies['title'].tolist()),
         index=None,
         placeholder="Select movie"
    )
    
def year_input(movies):
    years = sorted (
        movies['released_year']
        .dropna()
        .unique()
        .tolist()
    )
    
    return st.selectbox(
        "Select release year",
        options= years,
        index=None,
        placeholder="Select year"
    )
    
def genre_input(movies):
    genres = [
        "Action",
        "Drama",
        "Comedy",
        "Thriller",
        "Adventure",
        "Science Fiction",
        "Fantasy",
        "Crime"
    ]
    return st.selectbox(
        "Select genre",
        options= sorted(genres),
        index=None,
        placeholder="Select genre"
    )