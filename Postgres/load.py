import json
import psycopg2
import os
from psycopg2.extras import execute_values
from dotenv import load_dotenv

load_dotenv(override=True)

db_params = {
    'dbname': os.getenv('POSTEGRES_DB'),
    'user': os.getenv('POSTEGRES_USER'),
    'password': os.getenv('PSTGRS_PASSWORD'),
    'host': os.getenv('POSTEGRES_HOST'),
    'port': os.getenv('POSTEGRES_PORT')
}
conn = psycopg2.connect(**db_params)
cursor = conn.cursor()

# fonction de chargement de données des tables
def load_corpus(data, type_file):
    '''appelle la fonction nécéssaire pour load les données dans les tables correspondantes
    (nécessite un nommage spécifique des fichiers de données à charger)
    '''
    match type_file:
        case 'movie' :
            insert_movies(data, 'listeFilms')
            movie_genre(data, 'movies_genres')
            movie_company(data, 'movie_company')
        
        case 'tv_series' :
            insert_series(data, 'listeSeries')
            serie_genre(data, 'series_genres')
            serie_company(data, 'serie_company')
        
        case 'movie_genres' :
            insert_1_movie_type(data, 'listeGenresFilm')
        
        case 'tv_genres' :
            insert_1_serie_type(data, 'listeGenresSerie')
            
        case 'person' :
            insert_1_acteur(data, 'listeActeur')

        case 'person_movie_credits' :    
            insert_1_movie_actor(data, 'listeFilmCredit')

        case 'person_tv_credits':
            insert_1_serie_actor(data, 'listeSerieCredit')

        case 'person_tv_credits_2':
            insert_1_serie_actor(data, 'listeSerieCredit')

        case 'production_company' :
            insert_1_company(data, 'listeProdCompany')

def insert_movies(movies : dict, table : str):
    data = []
    data += [[
        movie_id,
        str(movies[movie_id]['title']),
        int(movies[movie_id]['budget']),
        str(movies[movie_id]['original_language']),
        str(movies[movie_id]['original_title']),
        int(movies[movie_id]['popularity']),
        str(movies[movie_id]['release_date']) if movies[movie_id]['release_date'] else None,
        int(movies[movie_id]['revenue']),
        int(movies[movie_id]['runtime']),
        movies[movie_id]['status'],
        float(movies[movie_id]['vote_average']),
        int(movies[movie_id]['vote_count'])]
        for movie_id in movies.keys()]
    query = f"""
    INSERT INTO {table} (
        id,
        title,
        budget,
        original_language,
        original_title,
        popularity,
        release_date,
        revenue,
        runtime,
        status,
        vote_average,
        vote_count
    ) VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données : {e}")
        conn.rollback()

def movie_genre(movieGenre: dict, table: str):
    data = []
    data += [[
        movie_id, 
        genre['id']]
        for movie_id in movieGenre.keys() if movieGenre[movie_id]['genres'] for genre in movieGenre[movie_id]['genres']]

    query = f"""
    INSERT INTO {table} (movie_id, genre_id)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_genre : {e}")
        conn.rollback()

def insert_1_movie_type(genre_movie: dict, table: str):
    data = []
    data += [
        [movie_genre_id, movieGenre[movie_genre_id]]
        for movieGenre in genre_movie for movie_genre_id in movieGenre.keys()]

    query = f"""
    INSERT INTO {table} (id, name)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_type : {e}")
        conn.rollback()

def serie_genre(serieGenre: dict, table: str):
    data = []
    data += [[
        serie_id, genre['id']]
        for serie_id in serieGenre.keys() if serieGenre[serie_id]['genres'] for genre in serieGenre[serie_id]['genres']]

    query = f"""
    INSERT INTO {table} (serie_id, genre_id)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_genre : {e}")
        conn.rollback()

def insert_series(series: dict, table: str):
    data = []
    data += [[
        serie_id,
        series[serie_id]['name'],
        series[serie_id]['created_by'] if series[serie_id]['created_by'] else None,
        series[serie_id]['first_air_date'] if series[serie_id]['first_air_date'] else None,
        series[serie_id]['languages'],
        series[serie_id]['last_air_date'] if series[serie_id]['last_air_date'] else None,
        series[serie_id]['number_of_episodes'],
        series[serie_id]['number_of_seasons'],
        series[serie_id]['original_language'],
        series[serie_id]['original_name'],
        series[serie_id]['popularity'],
        series[serie_id]['vote_average'],
        series[serie_id]['vote_count']
    ] for serie_id in series.keys()]
    
    query = f"""
    INSERT INTO {table} (
        id,
        name,
        created_by,
        first_air_date,
        languages,
        last_air_date,
        next_episode_to_air,
        number_of_episode,
        number_of_season,
        original_language,
        original_name,
        popularity,
        vote_average,
        vote_count
    ) VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie : {e}")
        conn.rollback()

def insert_1_serie_type(genre_serie: dict, table: str):
    data = []
    data += [[serie_genre_id, serieGenre[serie_genre_id]]
        for serieGenre in genre_serie for serie_genre_id in serieGenre.keys()]

    query = f"""
    INSERT INTO {table} (id, name)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_type : {e}")
        conn.rollback()

def insert_1_movie_actor(movieActor : dict, table: str):
    data = []   
    data += [[actor_id, cast['id'], None if not cast['character'] else cast['character']
    ] for actor_id in movieActor.keys() for actor in movieActor[actor_id] for cast in movieActor[actor_id]['cast']]

    query = f"""
    INSERT INTO {table} (actor_id, movie_id, character)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_actor : {e}")
    conn.rollback()

def insert_1_acteur(acteur: dict, table: str):
    data = []
    data += [[
        acteur_id,
        acteur[acteur_id]['name'],
        acteur[acteur_id]['birthday'] if acteur[acteur_id]['birthday'] else None,
        acteur[acteur_id]['deathday'] if acteur[acteur_id]['deathday'] else None,
        acteur[acteur_id]['gender'],
        acteur[acteur_id]['known_for_department'],
        acteur[acteur_id]['place_of_birth']
    ] for acteur_id in acteur.keys()]

    query = f"""
    INSERT INTO {table} (
        actor_id,
        name,
        birthday,
        deathday,
        gender,
        known_for_department,
        place_of_birth
    ) VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table acteur : {e}")
        conn.rollback()

def insert_1_serie_actor(serieActor: dict, table: str):
    data = []
    data += [[actor_id, cast['id'], None if not cast['character'] else cast['character']
        ] for actor_id in serieActor.keys() for actor in serieActor[actor_id] for cast in serieActor[actor_id]['cast']]

    query = f"""
    INSERT INTO {table} (actor_id, serie_id, character)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_actor : {e}")
        conn.rollback()

def insert_1_company(companies: dict, table: str):
    data = []
    data += [[
        company_id, 
            companies[company_id]['name'], 
            companies[company_id]['description'], 
            companies[company_id]['headquarters'], 
            companies[company_id]['origin_country']
    ] for company_id in companies.keys()]

    query = f"""
    INSERT INTO {table} (
        id,
        name,
        description,
        headquarters,
        origin_country
    ) VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table company : {e}")
        conn.rollback()

def movie_company(movieCompany: dict, table: str):
    data = []
    data += [[movie_id, prod['id']] 
    for movie_id in movieCompany.keys() if movieCompany[movie_id]['production_companies'] for prod in movieCompany[movie_id]['production_companies']]

    query = f"""
    INSERT INTO {table} (movie_id, company_id)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_company : {e}")
        conn.rollback()

def serie_company(serieCompany: dict, table: str):
    data = []
    data += [[serie_id, company['id']] 
    for serie_id in serieCompany.keys() if serieCompany[serie_id]['genres'] for company in serieCompany[serie_id]['genres']]

    query = f"""
    INSERT INTO {table} (serie_id, company_id)
    VALUES %s;
    """

    try:
        execute_values(cursor, query, data)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_company : {e}")
        conn.rollback()


def __get_genres(genres):
    return [genreId['id'] for genreId in genres ]