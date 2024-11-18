import json
import psycopg2
from dotenv import dotenv_values

config = dotenv_values(".env")

db_params = {
    'dbname': config['POSTGRES_DB'],
    'user': config['POSTGRES_USER'],
    'password': config['PSTGRS_PASSWORD'],
    'host': config['POSTGRES_HOST'],
    'port': config['POSTGRES_PORT']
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
            for movie_id in data.keys():
                insert_1_movie(movie_id, data[movie_id], 'listefilms')
                if data[movie_id] == 'genres':
                    for genre in data[movie_id]:
                        movie_genre(movie_id, genre['id'], 'movies_genres')
                if data[movie_id] == 'production_companies':
                    for prod in data[movie_id]:
                        movie_company(movie_id, prod['id'], 'movie_company')
        
        case 'tv_series' :
            for serie_id in data.keys():
                insert_1_serie(serie_id, data[serie_id], 'listeSeries')
                if data[serie_id] == 'genres':
                    for genre in data[serie_id]:
                        serie_genre(serie_id, genre['id'], 'series_genres')
                if data[serie_id] == 'production_company':
                    for prod in data[movie_id]:
                        serie_company(serie_id, prod['id'], 'serie_company')
    
        case 'movie_genres' :
            for film_genre_id in data.keys():
                insert_1_movie_type(film_genre_id, data[film_genre_id], 'listeGenresFilm')
        
        case 'tv_genres' :
            for serie_genre_id in data.keys():
                insert_1_serie_type(serie_genre_id, data[serie_genre_id], 'listeGenresSerie')
        
        case 'person' :
            for acteur in data.keys():
                insert_1_acteur(acteur, data[acteur], 'listeActeur')
        case 'person_movie_credits' :
            for actorId in data.keys():
                insert_1_movie_actor(actorId, data[actorId], 'listeFilmCredit')
        case 'person_tv_credits' : 
            for actorId in data.keys():
                insert_1_serie_actor(actorId, data[actorId], 'listeSerieCredit')
        case 'company' :
            for companyId in data.keys():
                insert_1_company(companyId, data[companyId], 'listeProdCompany')

def insert_1_movie(movie_id : dict, movie : dict, table : str):
    movie_parameters = (
        movie_id,
        movie['title'],
        movie['budget'],
        movie['original_language'],
        movie['original_title'],
        movie['popularity'],
        movie['release_date'] if movie['release_date'] else None,
        movie['revenue'],
        movie['runtime'],
        movie['status'],
        movie['vote_average'],
        movie['vote_count']
    )
    insert_query = f"""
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
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
    """

    try:
        cursor.execute(insert_query, movie_parameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données : {e}")
        conn.rollback()

def movie_genre(movieId: str, genreId: str, table: str):
    movieGenreParameters = (movieId, genreId)

    insert_query = f"""
    INSERT INTO {table} (movie_id, genre_id)
    VALUES (%s, %s);
    """

    try:
        cursor.execute(insert_query, movieGenreParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_genre : {e}")
        conn.rollback()

def insert_1_movie_type(film_genre_id: str, genre_film: dict, table: str):
    genreParameters = (film_genre_id, genre_film)

    insert_query = f"""
    INSERT INTO {table} (id, name)
    VALUES (%s, %s);
    """

    try:
        cursor.execute(insert_query, genreParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_type : {e}")
        conn.rollback()

def serie_genre(serieId: str, genreId: str, table: str):
    serieGenreParameters = (serieId, genreId)

    insert_query = f"""
    INSERT INTO {table} (serie_id, genre_id)
    VALUES (%s, %s);
    """

    try:
        cursor.execute(insert_query, serieGenreParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_genre : {e}")
        conn.rollback()

def insert_1_serie(serie_id: str, serie: dict, table: str):
    serieParameters = (
        serie_id,
        serie['name'],
        json.dumps(serie['created_by']) if serie['created_by'] else None,
        serie['first_air_date'] if serie['first_air_date'] else None,
        serie['languages'],
        serie['last_air_date'] if serie['last_air_date'] else None,
        serie['next_episode_to_air'],
        serie['number_of_episodes'],
        serie['number_of_seasons'],
        serie['original_language'],
        serie['original_name'],
        serie['popularity'],
        serie['vote_average'],
        serie['vote_count']
    )
    insert_query = f"""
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
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
    """

    try:
        cursor.execute(insert_query, serieParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie : {e}")
        conn.rollback()

def insert_1_serie_type(serie_genre_id: str, genre_serie: dict, table: str):
    genreParameters = (serie_genre_id, genre_serie)

    insert_query = f"""
    INSERT INTO {table} (id, name)
    VALUES (%s, %s);
    """

    try:
        cursor.execute(insert_query, genreParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_type : {e}")
        conn.rollback()

def insert_1_movie_actor(actorId: str, movies: dict, table: str):
    for movie in movies :
        movieActorParameters = (actorId, movie['id'], movie['character'])

        insert_query = f"""
        INSERT INTO {table} (actor_id, movie_id, character)
        VALUES (%s, %s, %s);
        """

        try:
            cursor.execute(insert_query, movieActorParameters)
            conn.commit()
        except Exception as e:
            print(f"Erreur lors de l'insertion des données dans la table movie_actor : {e}")
        conn.rollback()

def insert_1_acteur(id, acteur: dict, table: str):
    acteurParameters = (
        id,
        acteur['name'],
        acteur['birthday'] if acteur['birthday'] else None,
        acteur['deathday'] if acteur['deathday'] else None,
        acteur['gender'],
        acteur['known_for_department'],
        acteur['place_of_birth']
    )

    insert_query = f"""
    INSERT INTO {table} (
        actor_id,
        name,
        birthday,
        deathday,
        gender,
        known_for_department,
        place_of_birth
    ) VALUES (%s, %s, %s, %s, %s, %s, %s);
    """

    try:
        cursor.execute(insert_query, acteurParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table acteur : {e}")
        conn.rollback()

def insert_1_serie_actor(actorId: str, series: dict, table: str):
    for serie in series:
        serieActorParameters = (actorId, serie['id'], serie['character'])

        insert_query = f"""
        INSERT INTO {table} (actor_id, serie_id, character)
        VALUES (%s, %s, %s);
        """

        try:
            cursor.execute(insert_query, serieActorParameters)
            conn.commit()
        except Exception as e:
            print(f"Erreur lors de l'insertion des données dans la table serie_actor : {e}")
            conn.rollback()

def insert_1_company(companyId: str, company: dict, table: str):
    companyParameters = (
        companyId,
        company['name'],
        company['description'],
        company['headquarters'],
        company['origin_country']
    )

    insert_query = f"""
    INSERT INTO {table} (
        id,
        name,
        description,
        headquarters,
        origin_country
    ) VALUES (%s, %s, %s, %s, %s);
    """

    try:
        cursor.execute(insert_query, companyParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table company : {e}")
        conn.rollback()

def movie_company(movieId: str, companyId: str, table: str):
    movieCompanyParameters = (movieId, companyId)

    insert_query = f"""
    INSERT INTO {table} (movie_id, company_id)
    VALUES (%s, %s);
    """

    try:
        cursor.execute(insert_query, movieCompanyParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table movie_company : {e}")
        conn.rollback()

def serie_company(serieId: str, companyId: str, table: str):
    serieCompanyParameters = (serieId, companyId)

    insert_query = f"""
    INSERT INTO {table} (serie_id, company_id)
    VALUES (%s, %s);
    """

    try:
        cursor.execute(insert_query, serieCompanyParameters)
        conn.commit()
    except Exception as e:
        print(f"Erreur lors de l'insertion des données dans la table serie_company : {e}")
        conn.rollback()


def __get_genres(genres):
    return [genreId['id'] for genreId in genres ]