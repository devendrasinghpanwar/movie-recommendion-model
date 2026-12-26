import streamlit as st
import pickle 
import pandas as pd 
import requests
import os

movies_dict = pickle.load(open('movies_dict.pkl','rb'))
movies=pd.DataFrame(movies_dict)

st.write("Movie Recommender System  ") 
# option=st.selectbox('How would you like to be connected') 
# st.write(' you selectd',option)
selected_movie_name = st.selectbox("Pick one", movies['title'].values)  
st.write(selected_movie_name)

similarity=pickle.load(open('similarity.pkl','rb'))

def fetch_poster(movie_id):
   api_key = os.getenv("TMDB_API_KEY")
   if not api_key:
      raise RuntimeError("TMDB_API_KEY environment variable is not set")
   response = requests.get(
      'https://api.themoviedb.org/3/movie/{}'.format(movie_id),
      params={'api_key': api_key, 'language': 'en-US'},
      timeout=10,
   )
   response.raise_for_status()
   data=response.json()
   return "https://image.tmdb.org/t/p/w500/"+data['poster_path']



def recommend(movie):
  movie_index=movies[movies['title']==movie].index[0]
  distance=similarity[movie_index]
  movie_list=sorted(list(enumerate(distance)),reverse=True,key=lambda x:x[1])[1:6]

  recommend_movies=[] 
  recommend_poster_id=[] 


  for i in movie_list:

     movie_id=movies.iloc[i[0]].movie_id
     recommend_movies.append(movies.iloc[i[0]].title)
     recommend_poster_id.append(fetch_poster(movie_id))
  return recommend_movies,recommend_poster_id


if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)
    columns = st.columns(5)

    for column, name, poster in zip(columns, names, posters):
        with column:
            st.text(name)
            st.image(poster)


