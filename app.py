
import streamlit as st
from data_loader import load_movies, load_similarity
from movie_recommender import recommend_by_name
from recommendation_inputs import year_input, genre_input
from recommendation_registry import recommendation_registry


# --------------------------------
# Page configuration
# --------------------------------
st.set_page_config(
    page_title="Movie Recommender",
    page_icon="🎬"
)

st.title("Movie recommendation system")

# --------------------------------
# Load application data
# --------------------------------
movies = load_movies()
similarities = load_similarity()

# --------------------------------
# Select recommendation method
# --------------------------------
method = st.radio(
    "How would you like recommendations?",
    options=list(recommendation_registry.keys()),
    horizontal=True
)

# --------------------------------
# Get selected configuration
# --------------------------------
config = recommendation_registry[method]

# --------------------------------
# Collect user input dynamically
# --------------------------------
selected_value = config["input"](movies)

# --------------------------------
# # Create a placeholder for recommendations
# --------------------------------
result_area = st.empty()

# --------------------------------
# Generate recommendations
# --------------------------------
if st.button("Recommend"):
    # Force the user to select the movie
    if selected_value is None:
        st.warning("Please select a value to get recommendations.")
        st.stop()
        
    recommendations = config["recommend"](selected_value, movies, similarities)
    
    # Display recommendations
    with result_area.container(border=True):
        st.subheader(f"Movies similar to {selected_value}")
    
        if recommendations:
            for recommendation in recommendations:
                st.write(f"🎬 {recommendation}")
        else:
             st.info("no recommendations found")