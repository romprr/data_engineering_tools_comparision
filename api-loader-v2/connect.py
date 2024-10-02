import clickhouse_connect
from clickhouse_driver import Client
import sys
import json

CLICKHOUSE_HOSTNAME = '10.31.32.62'
CLICKHOUSE_USER = 'but3'
CLICKHOUSE_PASSWORD = 'but3'

client = clickhouse_connect.get_client(
    host=CLICKHOUSE_HOSTNAME, 
    port=8123, 
    username=CLICKHOUSE_USER, 
    password=CLICKHOUSE_PASSWORD
)

print("connecté à " + CLICKHOUSE_HOSTNAME + "\n")

def createDatabaseStructure():
    # Création de la DB
    client.query('CREATE DATABASE IF NOT EXISTS Movies;')
    
    # Création de la partie Films
    client.query(f"CREATE TABLE IF NOT EXISTS listeFilms(
                    'movie_id'              Int256,
                    'Budget'                Int256,
                    'title'                 String,
                    'genre_id'              Int256,
                    'original_language'     String,
                    'original_title'        String,
                    'popularity'            Int256,
                    'release_date'          DateTime,
                    'revenue'               Int256,
                    'runtime'               Int256,
                    'status'                String,
                    'vote_average'          Float32,
                    'vote_count'            Int256
                );")
    client.query(f"CREATE TABLE IF NOT EXISTS listeGenresFilm(
                    'id'    Int256,
                    'name'  String
                );")
    client.query(f"CREATE TABLE IF NOT EXISTS movies_genres(
                    'movie_id'  Int256,
                    'genre_id'  Int256
                );")
    
    # Création de la partie Série
    client.query(f"CREATE TABLE IF NOT EXISTS listeSeries(
                    'id'                    Int256,
                    'name'                  String,
                    'created_by'            String,
                    'first_air_date'        DateTime,
                    'languages'             String,
                    'last_air_date'         DateTime,
                    'next_episode_to_air'   String,
                    'number_of_episode'     Int256,
                    'number_of_season'      Int256,
                    'original_language'     String,
                    'original_name'         String,
                    'popularity'            Float32,
                    'vote_average'          Float32,
                    'vote_count'            Int256
                 );")
    client.query(f"CREATE TABLE IF NOT EXISTS listeGenresSerie(
                    'id'    Int256,
                    'name'  String
                );")
    client.query(f"CREATE TABLE IF NOT EXISTS series_genres(
                    'serie_id'  Int256,
                    'genre_id'  Int256
                 );")
    
    #Création de la liste d'Acteur
    client.query(f"CREATE TABLE IF NOT EXISTS listeActeur(
                    'actor_id'              Int256,
                    'name'                  String,
                    'birthday'              DateTime,
                    'deathday'              DateTime,
                    'gender'                Int256,
                    'known_for_department'  String,
                    'place_of_birth'        String
                );")
    client.query(f"CREATE TABLE IF NOT EXISTS listeFilmCredit(
                 'actor_id'     Int256,
                 'movie_id'     Int256,
                 'character'    String
                 )")
    client.query(f"CREATE TABLE IF NOT EXISTS listeSerieCredit(
                 'actor_id'     Int256,
                 'serie_id'     Int256,
                 'character'    String
                 )")
    
    #Création de la partie boite de prod
    client.query(f"CREATE TABLE IF NOT EXISTS listeProdCompany(
                    'id'                    Int256,
                    'name'                  String,
                    'description'           String,
                    'headquarters'          String,
                    'origin_country'        String
                 );")
    client.query(f"CREATE TABLE IF NOT EXISTS movie_company(
                 'movie_id'       Int256,
                 'company_id'     Int256
                 );")
    client.query(f"CREATE TABLE IF NOT EXISTS serie_company(
                 'serie_id'       Int256,
                 'company_id'     Int256
                 );")
    
    print("--------------Vérification de la création des tables--------------")
    print(client.query("SHOW DATABASES ILIKE '%Mov%';"))
    print(client.query('SHOW TABLES FROM Movies;'))

def load_corpus(data : dict, type_file : str):
    match type_file:
        case 'movie' :
            for movie_id in data.keys():
                insert_1_movie(movie_id, data[movie_id], 'listeFilms')
                if data[movie_id] == 'genres':
                    for genre in data[movie_id]:
                        movie_genre(movie_id, genre['id'], 'movies_genres')
                if data[movie_id] == 'production_companies':
                    for prod in data[movie_id]:
                        movie_company(movie_id, prod['id'], 'movie_company')
        
        case 'serie' :
            for serie_id in data.keys():
                insert_1_serie(serie_id, data[serie_id], 'listeSeries')
                if data[serie_id] == 'genres':
                    for genre in data[serie_id]:
                        serie_genre(serie_id, genre['id'], 'series_genres')
                if data[serie_id] == 'production_company':
                    for prod in data[movie_id]:
                        serie_company(serie_id, prod['id'], 'serie_company')
    
        case 'film_genre' :
            for film_genre_id in data.keys():
                insert_1_movie_type(film_genre_id, data[film_genre_id], 'listeGenresFilm')
        
        case 'serie_genre' :
            for serie_genre_id in data.keys():
                insert_1_serie_type(serie_genre_id, data[serie_genre_id], 'listeGenresSerie')
        
        case 'acteur_film' :
            for acteur in data:
                insert_1_acteur(acteur, 'listeActeur')
        case 'movieActor' :
            for actorId in data.keys():
                insert_1_movie_actor(actorId, data[actorId], 'listeFilmCredit')
        case 'serieActor' : 
            for actorId in data.keys():
                insert_1_serie_actor(actorId, data[actorId], 'listeSerieCredit')
        case 'company' :
            for companyId in data.key():
                insert_1_company(companyId, data[companyId], 'listeProdCompany')

def insert_1_movie(movie_id : str, movie : dict, table : str):
    client.query(
        f"INSERT INTO {table} (
                    {movie_id},
                    {movie['title']},
                    {movie['budget']},
                    {movie['genres']['id']},
                    {movie['original_language']}, 
                    {movie['original_title']}, 
                    {movie['popularity']}, 
                    {movie['release_date']}, 
                    {movie['revenue>']}, 
                    {movie['runtime']}, 
                    {movie['status']}, 
                    {movie['vote_average']}, 
                    {movie['vote_count']});")

def movie_genre(movieId : str, genreId : str, table : str):
    client.query(
        f"INSERT INTO {table} (
            {movieId},
            {genreId});")

def insert_1_movie_type(film_genre_id : str, genre_film : dict, table : str):
    client.query(
        f"INSERT INTO {table} (
            {film_genre_id},
            {genre_film});")

def serie_genre(serieId : str, genreId : str, table : str):
    client.query(
        f"INSERT INTO {table} (
            {serieId},
            {genreId});")

def insert_1_serie(serie_id : str, serie : dict, table : str):
    client.query(f"INSERT INTO {table} (
                    {serie_id},
                    {serie['name']},
                    {serie['created_by']},
                    {serie['first_air_date']},
                    {serie['languages']},
                    {serie['last_air_date']},
                    {serie['next_episode_to_air']},
                    {serie['number_of_episode']},
                    {serie['number_of_season']},
                    {serie['original_language']},
                    {serie['original_name']},
                    {serie['popularity']},
                    {serie['vote_average']},
                    {serie['vote_count']});")

def insert_1_serie_type(serie_genre_id : str, genre_serie : dict, table : str):
    client.query(
        f"INSERT INTO {table} (
            {serie_genre_id},
            {genre_serie['name']});")

def insert_1_movie_actor(actorId : str, movie : dict, table : str):
    client.query(f"INSERT INTO {table} (
                    {actorId},
                    {movie['id']},
                    {movie['character']})")

def insert_1_acteur(acteur : dict, table : str):
    client.query(
        f"INSERT INTO {table} (
            {acteur['id']},
            {acteur['name']},
            {acteur['birthday']},
            {acteur['deathday']},
            {acteur['gender']},
            {acteur['known_for_department']},
            {acteur['place_of_birth']});")

def insert_1_serie_actor(actorId : str, serie : dict, table : str):
    client.query(f"INSERT INTO {table} (
                    {actorId},
                    {serie['id']},
                    {serie['character']})")

def insert_1_company(companyId : str, company : dict, table : str):
    client.query(f"INSERT INTO {table}(
                    {companyId},
                    {company['name']},
                    {company['description']},
                    {company['headquarters']},
                    {company['origin_country']});")

def movie_company(movieId : str, companyId : str, table : str):
    client.query(f"INSERT INTO {table}(*
                    {movieId},
                    {companyId});")
    
def serie_company(serieId : str, companyId : str, table : str):
    client.query(f"INSERT INTO {table}(
                    {serieId},
                    {companyId});")