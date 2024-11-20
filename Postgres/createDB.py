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


# création des tables
multiple_queries = """

    CREATE TABLE IF NOT EXISTS listefilms (
    id                    BIGINT,
    Budget                BIGINT,
    title                 VARCHAR(255),
    original_language     VARCHAR(255),
    original_title        VARCHAR(255),
    popularity            BIGINT,
    release_date          TIMESTAMP         ,
    revenue               BIGINT,
    runtime               BIGINT,
    status                VARCHAR(255),
    vote_average          REAL,
    vote_count            BIGINT
);
CREATE TABLE IF NOT EXISTS listeSeries(
                    id                    BIGINT,
                    name                  VARCHAR(255),
                    created_by            JSONB,
                    first_air_date        TIMESTAMP NULL,
                    languages             VARCHAR(255),
                    last_air_date         TIMESTAMP NULL,
                    next_episode_to_air   JSON,
                    number_of_episode     BIGINT,
                    number_of_season      BIGINT,
                    original_language     VARCHAR(255),
                    original_name         VARCHAR(255),
                    popularity            REAL,
                    vote_average          REAL,
                    vote_count            BIGINT
);
CREATE TABLE IF NOT EXISTS listeGenresFilm(
    id    BIGINT,
    name  VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS movies_genres (
    movie_id  BIGINT,
    genre_id  BIGINT
);  
CREATE TABLE IF NOT EXISTS listeGenresSerie (
    id    BIGINT,
    name  VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS series_genres (
    serie_id  BIGINT,
    genre_id  BIGINT
);
CREATE TABLE IF NOT EXISTS listeActeur (
    actor_id              BIGINT,
    name                  VARCHAR(255),
    birthday              TIMESTAMP  NULL,
    deathday              TIMESTAMP  NULL,
    gender                BIGINT,
    known_for_department  VARCHAR(255),
    place_of_birth        VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS listeProdCompany (
    id                    BIGINT,
    name                  VARCHAR(255),
    description           TEXT,
    headquarters          VARCHAR(255),
    origin_country        VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS movie_company (
    movie_id              BIGINT,
    company_id            BIGINT
);
CREATE TABLE IF NOT EXISTS serie_company (
    serie_id              BIGINT,
    company_id            BIGINT
);
CREATE TABLE IF NOT EXISTS listeFilmCredit (
    actor_id              BIGINT,
    movie_id              BIGINT,
    character             VARCHAR(255)
);
CREATE TABLE IF NOT EXISTS listeSerieCredit (
    actor_id              BIGINT,
    serie_id              BIGINT,
    character             VARCHAR(255)
);
"""
cursor.execute(multiple_queries)
conn.commit()

cursor.close()
conn.close()