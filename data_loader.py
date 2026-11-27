
import streamlit as st
import pickle
import joblib

@st.cache_data
def load_movies():
    with open('movie.pickle', 'rb') as m:
        return pickle.load(m) 
    
@st.cache_resource
def load_similarity():
    return joblib.load('similarity.joblib')