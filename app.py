import streamlit as st
import pickle
import pandas as pd
import requests


def fetch_poster(movie_id):
    # st.write("Fetching poster for:", movie_id)
    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=37609a934f43cc906bb8489721b0e4fb"
    )
    # st.write("Response received")
    data = response.json()
    return "https://image.tmdb.org/t/p/w185/" + data['poster_path']



def recommend(movie):
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movies_list2 = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

        recommended_movies=[]
        recommended_movies_posters=[]
        for i in movies_list2:
            movie_id=movies.iloc[i[0]]['movie_id']
            recommended_movies.append(movies.iloc[i[0]]['title'])
            recommended_movies_posters.append(fetch_poster(movie_id))
        return recommended_movies,recommended_movies_posters


movies_list=pickle.load(open('movie_dict (1).pkl','rb'))
movies=pd.DataFrame(movies_list)
similarity=pickle.load(open('similarity (1).pkl','rb'))
st.title('Movie Recommendor System')

selected_movie_name=st.selectbox('Select Movie',movies['title'].values)

if st.button('Recommend'):
        names, posters = recommend(selected_movie_name)

        for i in range(len(names)):
            st.subheader(names[i])
            st.image(posters[i])
            st.markdown("---")  # optional divider
