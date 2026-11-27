
from recommendation_inputs import (
    movie_input,
    year_input,
    genre_input
)

from movie_recommender import (
    recommend_by_name,
    recommend_by_year,
    recommend_by_genre
)

recommendation_registry = {
    
     "Movie Name" : {
         "input": movie_input,
         "recommend": recommend_by_name
     },
     
     "Year" : {
         "input": year_input,
         "recommend": recommend_by_year
     },
     
     "Genre" : {
         "input": genre_input,
         "recommend": recommend_by_genre
     }
}