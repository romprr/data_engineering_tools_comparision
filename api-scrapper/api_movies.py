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
            new_genres.append(str(genre['id']))
        jsonMovie['genres'] = new_genres
        
        new_productions = []
        for production in jsonMovie['production_companies'] :
            new_productions.append(str(production['id']))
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

    def strip_cast_gen(self, cast : dict) :
        cast2 = cast.copy()
        cast2.pop('order') 
        cast2.pop('character') 
        cast2.pop('credit_id') 
        cast2.pop('profile_path') 
        cast2.pop('cast_id') 
        
        return cast2
    
    def strip_cast_movie(self, cast : dict) :
        cast_movie = cast.copy()
        cast_movie.pop('name')
        cast_movie.pop('original_name')
        cast_movie.pop('popularity')
        cast_movie.pop('profile_path')
        cast_movie.pop('gender')
        cast_movie.pop('adult')
        cast_movie.pop('id')
        
        return cast_movie
        
        
    
    def saveDataToJson(self, movie : dict, genres : list = [], cast : list = [], production : list = []) :
        if movie != {} :
            with open(os.path.join(Credentials.get_data(), 'movies.json'), 'r', encoding='utf8') as movie_file_read:
                movie_data = json.load(movie_file_read)
            movie_id = movie.pop('id')
            movie_data[str(movie_id)] = movie
            
            movie['cast'] = {}
            
            for person in cast :
                movie['cast'][str(person['id'])] = self.strip_cast_movie(person)
            
            with open(os.path.join(Credentials.get_data(), 'movies.json'), 'w', encoding='utf8') as movie_file_write:
                json.dump(movie_data, movie_file_write, indent=4)
        
        if genres != [] :
            with open(os.path.join(Credentials.get_data(), 'genres.json'), 'r', encoding='utf8') as genres_file_read:
                genres_data = json.load(genres_file_read)
            
            
            with open(os.path.join(Credentials.get_data(), 'genres.json'), 'w', encoding='utf8') as genres_file_write:
                for genre in genres :
                    genres_data[str(genre['id'])] = genre['name']
                json.dump(genres_data, genres_file_write, indent=4)
        
        if cast != [] :
            with open(os.path.join(Credentials.get_data(), 'cast.json'), 'r', encoding='utf8') as cast_file_read :
                cast_data = json.load(cast_file_read)
            
            with open(os.path.join(Credentials.get_data(), 'cast.json'), 'w', encoding='utf8') as cast_file_write:
                for person in cast :
                    person_id = person.pop('id')
                    cast_data[str(person_id)] = self.strip_cast_gen(person)
                
                json.dump(cast_data, cast_file_write, indent=4)
        
        if production != [] :
            with open(os.path.join(Credentials.get_data(), 'productions.json'), 'r', encoding='utf8') as production_file_read:
                production_data = json.load(production_file_read)
            
            with open(os.path.join(Credentials.get_data(), 'productions.json'), 'w', encoding='utf8') as production_file_write:
                for company in production :
                    company_id = company['id']
                    production_data[str(company_id)] = company
                json.dump(production_data, production_file_write, indent=4)
        # print('Saved one')
    
    def loadMultiple(self, number:int = 10) :
        with open(os.path.join(Credentials.get_data(), 'clean_ids.txt'), 'r', encoding='utf8') as ids_file:
            count = 0
            for movie_id in ids_file:
                if count == number :
                    break
                count+= 1
                movie, cast, genre, production = self.loadFullMovieData(int(movie_id))
                self.saveDataToJson(movie, genre, cast, production)
    
    
    def loadAll(self) :
        with open(os.path.join(Credentials.get_data(), 'clean_ids.txt'), 'r', encoding='utf8') as ids_file:
            for movie_id in ids_file:
                movie, cast, genre, production = self.loadFullMovieData(int(movie_id))
                self.saveDataToJson(movie, genre, cast, production)
        print('All data is now loaded !')
                
        
            