import requests
import dotenv
import os
from infos_loader import Credentials
import json

class MovieAPI() :
    
    def __init__(self) -> None:
        self.clean_ids_path = os.path.join(Credentials.get_data(), 'clean_ids.txt')
    
    def get_movie(self, id : int) -> dict :
        url = f'https://api.themoviedb.org/3/movie/{id}movie_id?language=en-US'

        headers = {
            "accept": "application/json",
            "Authorization": f'Bearer {Credentials.get_key()}'
        }

        response = requests.get(url, headers=headers)

        return response.json()
    
    def getProductionsFromMovie(self, jsonMovie : dict) -> list :
        return jsonMovie['production_companies']
    
    def getGenresFromMovie(self, jsonMovie : dict) -> list :        
        return jsonMovie['genres']
    
    def getMovieCast(self, movieId : int) -> list:
        url = f'https://api.themoviedb.org/3/movie/{movieId}/credits?language=en-US'

        headers = {
            "accept": "application/json",
            "Authorization": f'Bearer {Credentials.get_key()}' 
        }

        response = requests.get(url, headers=headers)

        return response.json()['cast']
    
    def stripJsonMovie(self, jsonMovie: dict) -> dict:
        
        new_genres = []
        for genre in jsonMovie['genres'] :
            new_genres.append(genre['id'])
        jsonMovie['genres'] = new_genres
        
        new_productions = []
        for production in jsonMovie['production_companies'] :
            new_productions.append(production['id'])
        jsonMovie['production_companies'] = new_productions
        
        new_countries = []
        for production in jsonMovie['production_countries'] :
            new_countries.append(production['name'])
        jsonMovie['production_countries'] = new_countries
        
        new_languages = []
        for production in jsonMovie['spoken_languages'] :
            new_languages.append(production['english_name'])
        jsonMovie['spoken_languages'] = new_languages
        
        jsonMovie.pop('adult')
        jsonMovie.pop('backdrop_path')
        jsonMovie.pop('poster_path')
        
        return jsonMovie
    
    def loadFullMovieData(self, movieId : int) -> dict :
        movie = self.get_movie(movieId)
        genres = self.getGenresFromMovie(movie)
        cast = self.getMovieCast(movieId)
        production = self.getProductionsFromMovie(movie)
        self.stripJsonMovie(movie)
        return movie, cast, genres, production
    
    def saveDataToJson(self, movie : dict, genres : list = [], cast : list = [], production : list = []) :
        if movie != {} :
            with open(os.path.join(Credentials.get_data(), 'movies.json'), 'r', encoding='utf8') as movie_file_read:
                movie_data = json.load(movie_file_read)
            movie_id = movie.pop('id')
            movie_data[str(movie_id)] = movie
            with open(os.path.join(Credentials.get_data(), 'movies.json'), 'w', encoding='utf8') as movie_file_write:
                json.dump(movie_data, movie_file_write, indent=4)
            print('movie saved !') 
        
        if genres != [] :
            with open(os.path.join(Credentials.get_data(), 'genres.json'), 'r', encoding='utf8') as genres_file_read:
                genres_data = json.load(genres_file_read)
            
            
            with open(os.path.join(Credentials.get_data(), 'genres.json'), 'w', encoding='utf8') as genres_file_write:
                for genre in genres :
                    genres_data[str(genre['id'])] = genre['name']
                json.dump(genres_data, genres_file_write, indent=4)
            print('genres saved !')
            
        
            