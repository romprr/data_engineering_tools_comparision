import clickhouse_connect
from clickhouse_driver import Client
from datetime import datetime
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

def deleteDBTables():
    client.query('USE Movies;')
    client.query('DROP TABLE IF EXISTS listeFilms;')
    client.query('DROP TABLE IF EXISTS listeGenresFilm;')
    client.query('DROP TABLE IF EXISTS movies_genres;')
    client.query('DROP TABLE IF EXISTS listeSeries;')
    client.query('DROP TABLE IF EXISTS listeGenresSerie;')
    client.query('DROP TABLE IF EXISTS series_genres;')
    client.query('DROP TABLE IF EXISTS listeActeur;')
    client.query('DROP TABLE IF EXISTS listeFilmCredit;')
    client.query('DROP TABLE IF EXISTS listeSerieCredit;')
    client.query('DROP TABLE IF EXISTS listeProdCompany;')
    client.query('DROP TABLE IF EXISTS movie_company;')
    client.query('DROP TABLE IF EXISTS serie_company;')

def createDatabaseStructure():
    deleteDBTables()
    # Création de la DB
    client.query('CREATE DATABASE IF NOT EXISTS Movies;')
    client.query('USE Movies;')
    
    # Création de la partie Films
    client.query("""CREATE TABLE IF NOT EXISTS listeFilms(
                movie_id              Int256,
                title                 String,
                budget                Int256,
                original_language     String,
                original_title        String,
                popularity            Int256,
                release_date          Nullable(Date32),
                revenue               Int256,
                runtime               Int256,
                status                String,
                vote_average          Float64,
                vote_count            Int256
                )
                ENGINE = MergeTree()
                 ORDER BY movie_id
                PRIMARY KEY movie_id;
                """)
    client.query("""CREATE TABLE IF NOT EXISTS listeGenresFilm(
                    id    Int256,
                    name  String
                )ENGINE = MergeTree()
                ORDER BY id
                PRIMARY KEY id;
                """)
    client.query("""CREATE TABLE IF NOT EXISTS movies_genres(
                    movie_id  Int256,
                    genre_id  Int256
                )ENGINE = MergeTree()
                ORDER BY (movie_id, genre_id)
                PRIMARY KEY (movie_id, genre_id);""")
    
    # Création de la partie Série
    client.query("""CREATE TABLE IF NOT EXISTS listeSeries(
                    id                    Int256,
                    name                  String,
                    created_by            String,
                    first_air_date        DateTime,
                    languages             String,
                    last_air_date         DateTime,
                    next_episode_to_air   String,
                    number_of_episode     Int256,
                    number_of_season      Int256,
                    original_language     String,
                    original_name         String,
                    popularity            Float32,
                    vote_average          Float32,
                    vote_count            Int256
                ) ENGINE = MergeTree()
                ORDER BY id
                PRIMARY KEY id;""")
    client.query("""CREATE TABLE IF NOT EXISTS listeGenresSerie(
                    id    Int256,
                    name  String
                ) ENGINE = MergeTree()
                ORDER BY id
                PRIMARY KEY id;""")
    client.query("""CREATE TABLE IF NOT EXISTS series_genres(
                    serie_id  Int256,
                    genre_id  Int256
                 ) ENGINE = MergeTree()
                ORDER BY (serie_id, genre_id)
                PRIMARY KEY (serie_id, genre_id);""")
    
    #Création de la liste d'Acteur
    client.query("""CREATE TABLE IF NOT EXISTS listeActeur(
                    actor_id              Int256,
                    name                  String,
                    birthday              DateTime,
                    deathday              DateTime,
                    gender                Int256,
                    known_for_department  String,
                    place_of_birth        String
                ) ENGINE = MergeTree()
                ORDER BY actor_id
                PRIMARY KEY actor_id;""")
    client.query("""CREATE TABLE IF NOT EXISTS listeFilmCredit(
                 actor_id     Int256,
                 movie_id     Int256,
                 character    String
                 ) ENGINE = MergeTree()
                ORDER BY (actor_id, movie_id)
                PRIMARY KEY (actor_id, movie_id)""")
    client.query("""CREATE TABLE IF NOT EXISTS listeSerieCredit(
                 actor_id     Int256,
                 serie_id     Int256,
                 character    String
                 ) ENGINE = MergeTree()
                ORDER BY (actor_id, serie_id)
                PRIMARY KEY (actor_id, serie_id)""")
    
    #Création de la partie boite de prod
    client.query("""CREATE TABLE IF NOT EXISTS listeProdCompany(
                    id                    Int256,
                    name                  String,
                    description           String,
                    headquarters          String,
                    origin_country        String
                 ) ENGINE = MergeTree()
                ORDER BY id
                PRIMARY KEY id;""")
    client.query("""CREATE TABLE IF NOT EXISTS movie_company(
                 movie_id       Int256,
                 company_id     Int256
                 ) ENGINE = MergeTree()
                ORDER BY (movie_id, company_id)
                PRIMARY KEY (movie_id, company_id);""")
    client.query("""CREATE TABLE IF NOT EXISTS serie_company(
                 serie_id       Int256,
                 company_id     Int256
                 ) ENGINE = MergeTree()
                ORDER BY (serie_id, company_id)
                PRIMARY KEY (serie_id, company_id);""")
    
    print("--------------Vérification de la création de la base--------------")
    client.query("SHOW DATABASES ILIKE '%Mov%';")
    client.query('SHOW TABLES FROM Movies;')

def load_corpus(data : dict, type_file : str, create : bool):
    if create:
        createDatabaseStructure()
    match type_file:
        case 'movie' :
            for movie_id in data.keys():
                __insert_1_movie(movie_id, data[movie_id], 'listeFilms')
                if data[movie_id] == 'genres':
                    for genre in data[movie_id]:
                        __movie_genre(movie_id, genre['id'], 'movies_genres')
                if data[movie_id] == 'production_companies':
                    for prod in data[movie_id]:
                        __movie_company(movie_id, prod['id'], 'movie_company')
        
        case 'serie' :
            for serie_id in data.keys():
                __insert_1_serie(serie_id, data[serie_id], 'listeSeries')
                if data[serie_id] == 'genres':
                    for genre in data[serie_id]:
                        __serie_genre(serie_id, genre['id'], 'series_genres')
                if data[serie_id] == 'production_company':
                    for prod in data[movie_id]:
                        __serie_company(serie_id, prod['id'], 'serie_company')
    
        case 'film_genre' :
            for film_genre_id in data.keys():
                __insert_1_movie_type(film_genre_id, data[film_genre_id], 'listeGenresFilm')
        
        case 'serie_genre' :
            for serie_genre_id in data.keys():
                __insert_1_serie_type(serie_genre_id, data[serie_genre_id], 'listeGenresSerie')
        
        case 'acteur_film' :
            for acteur in data:
                __insert_1_acteur(acteur, 'listeActeur')
        case 'movieActor' :
            for actorId in data.keys():
                __insert_1_movie_actor(actorId, data[actorId], 'listeFilmCredit')
        case 'serieActor' : 
            for actorId in data.keys():
                __insert_1_serie_actor(actorId, data[actorId], 'listeSerieCredit')
        case 'company' :
            for companyId in data.key():
                __insert_1_company(companyId, data[companyId], 'listeProdCompany')

def convert_str_to_date(release_date : datetime) -> datetime:
    try:
        return datetime.strptime(release_date, '%Y-%m-%d').date()
    except (ValueError, TypeError):
        print(f"Invalid date format for {release_date}, setting to None value.")
        return None

def __insert_1_movie(movie_id : str, movie : dict, table : str):
    data = [movie_id, 
            movie['title'], 
            int(movie['budget']),
            movie['original_language'], 
            movie['original_title'], 
            int(movie['popularity']), 
            convert_str_to_date(movie['release_date']), 
            int(movie['revenue']), 
            int(movie['runtime']),
            movie['status'],
            float(movie['vote_average']),
            int(movie['vote_count'])]
    print(data, data[6], type(data[6]))
    client.insert(table, [data], column_names=['movie_id', 'title', 'budget', 'original_language', 'original_title', 'popularity', 'release_date', 'revenue', 'runtime', 'status', 'vote_average', 'vote_count'], database='Movies')
    print('--------------- Film inséré ---------------')

def __movie_genre(movieId : str, genreId : str, table : str):
    data = [movieId, genreId]
    client.insert(table, data, ['movie_id', 'genre_id'])

def __insert_1_movie_type(film_genre_id : str, genre_film : dict, table : str):
    data = [film_genre_id, genre_film]
    client.insert(table, data, ['id', 'name'])

def __serie_genre(serieId : str, genreId : str, table : str):
    data = [serieId, genreId]
    client.insert(table, data, ['serie_id', 'genre_id'])

def __insert_1_serie(serie_id : str, serie : dict, table : str):
    data = [serie_id, 
            serie['name'], 
            serie['created_by'], 
            serie['first_air_date'],
            serie['languages'],
            serie['last_air_date'],
            serie['next_episode_to_air'],
            serie['number_of_episode'],
            serie['number_of_season'],
            serie['original_language'],
            serie['original_name'],
            serie['popularity'],
            serie['vote_average'],
            serie['vote_count']]
    client.insert(table, data, ['id', 'name', 'created_by', 'first_air_date', 'languages', 'last_air_date', 'next_episode_to_air', 'number_of_episode', 'number_of_season', 'original_language', 'original_name', 'popularity', 'vote_average', 'vote_count'])

def __insert_1_serie_type(serie_genre_id : str, genre_serie : dict, table : str):
    data = [serie_genre_id, genre_serie['name']]
    client.insert(table, data, ['id', 'name'])

def __insert_1_movie_actor(actorId : str, movie : dict, table : str):
    data = [actorId, movie['id'], movie['character']]
    client.insert(table, data, ['actor_id', 'movie_id', 'character'])

def __insert_1_acteur(acteur : dict, table : str):
    data = [acteur['id'], acteur['name'], acteur['birthday'], acteur['deathday'], acteur['gender'], acteur['known_for_department'], acteur['place_of_birth']]
    client.insert(table, data, ['actor_id', 'name', 'birthday', 'deathday', 'gender', 'known_for_department', 'place_of_birth'])

def __insert_1_serie_actor(actorId : str, serie : dict, table : str):
    data = [actorId, serie['id'], serie['character']]
    client.insert(table, data, ['actor_id', 'serie_id', 'character'])

def __insert_1_company(companyId : str, company : dict, table : str):
    data = [companyId, company['name'], company['description'], company['headquarters'], company['origin_country']]
    client.insert(table, data, ['id', 'name', 'description', 'headquarters', 'origin_country'])

def __movie_company(movieId : str, companyId : str, table : str):
    data = [movieId, companyId]
    client.insert(table, data, ['movie_id', 'company_id'])
    
def __serie_company(serieId : str, companyId : str, table : str):
    data = [serieId, companyId]
    client.insert(table, data, ['serie_id', 'company_id'])
