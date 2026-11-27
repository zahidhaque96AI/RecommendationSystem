import streamlit as st
'''
    recommend_by_name(movie, movies)
    movie   : name of the movie got selected from the selection box
    movies  : DataFrame loaded from the pickle file
    similarities    : similarities matrics
'''

def recommend_by_name(movie, movies, similarities):
       
    # Find the index of the selected movie
    movie_index = movies[
        movies['title'] == movie
    ].index[0]
    
    # Get similarity scores for the selected movie
    distances = similarities[movie_index]
    
    # Get top 5 movies based on the similarity score
    movie_list = sorted(
        enumerate(distances), 
        reverse=True, 
        key= lambda x : x[1]
    )[1:6]
    
    recommendations = []
    
    for i in movie_list:
        recommendations.append(movies.loc[i[0]].title)
        
    return recommendations
   

def __get_recommended_movies(movie_indices, movies, similarities):

    recommend_movies = {}
    # movie_indices contains list of indices qualified for the gerne
    for movie_index in movie_indices:
        distance =  similarities[movie_index]

    movie_list = sorted(
        enumerate(distance), reverse=True, key= lambda x : x[1]
    )[1:6]

    for index, score in movie_list:
        recommend_movies[index] = max(
            recommend_movies.get(index, 0), 
                score
    )

    # Sort recommendations by similarity score
    movie_list = sorted(
        recommend_movies.items(),
        key= lambda x : x[1],
        reverse = True
    )[:10]

    recommendations = []
    
    for index, score in movie_list:
        recommendations.append(movies.loc[index, "title"])
        
    return recommendations
        
        
def recommend_by_genre(genre, movies, similarities):
    # Find movies containing the requested genre in tags
    movie_indices = movies[
        movies['tags'].str.contains(
            genre, case=False, na=False
        )
    ].index
    
    if len(movie_indices) == 0:
        print("No movies found for this genre")
        return
    
    return __get_recommended_movies(movie_indices, movies, similarities)  
    
    
def recommend_by_year(year, movies, similarities):
    
    year = str(year)
    movie_data = movies[movies['tags'].str.contains(year, case=False, na=False)]

    if movie_data.empty:
        print("no movie found for the year: + year")
        return
    
    movie_indices = movie_data.index
    return __get_recommended_movies(movie_indices, movies, similarities)
