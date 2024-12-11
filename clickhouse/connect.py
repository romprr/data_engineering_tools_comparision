import clickhouse_connect
from dotenv import load_dotenv
from datetime import datetime
import sys
import os

sys.path.append(os.path.abspath('benchmark'))

from Benchmark import Benchmark
class Clickhouse_db:

    def __init__(self, regenerate : bool) -> None:

        load_dotenv(override=True)
        self.client = clickhouse_connect.get_client(
        host=os.getenv('CLICKHOUSE_HOSTNAME'), 
        port=8123, 
        username=os.getenv('CLICKHOUSE_USER'), 
        password=os.getenv('CLICKHOUSE_PASSWORD')
        )   
        print("connecté à " + os.getenv(('CLICKHOUSE_HOSTNAME')) + "\n")

        if regenerate:
            print("Nouvelle génération de la base de données effectué")
            with Benchmark('Delete Table'):
                self.deleteDBTables()
            with Benchmark('Create Table'):
                self.createDatabaseStructure()

    def load_corpus(self, data : dict, type_file : str):
        match type_file:
            case 'movie' :
                self.__insert_movies(data, 'listeFilms')
                self.__movie_genre(data, 'movies_genres')
                self.__movie_company(data, 'movie_company')
            
            case 'tv_series' :
                self.__insert_series(data, 'listeSeries')
                self.__serie_genre(data, 'series_genres')
                self.__serie_company(data, 'serie_company')
        
            case 'movie_genres' :
                self.__insert_1_movie_type(data, 'listeGenresFilm')
            
            case 'tv_genres' :
                self.__insert_1_serie_type(data, 'listeGenresSerie')
            
            case 'person' :
                self.__insert_1_acteur(data, 'listeActeur')

            case 'person_movie_credits' :    
                self.__insert_1_movie_actor(data, 'listeFilmCredit')
            
            case 'person_movie_credits_2':
                self.__insert_1_movie_actor(data, 'listeFilmCredit')

            case 'person_tv_credits' :
                self.__insert_1_serie_actor(data, 'listeSerieCredit')

            case 'production_company' :
                self.__insert_1_company(data, 'listeProdCompany')


    def __insert_movies(self, movies : dict, table : str):
        data = []
        data += [[movie_id, 
                movies[movie_id]['title'], 
                int(movies[movie_id]['popularity']),
                str(movies[movie_id]['release_date']),
                int(movies[movie_id]['revenue']),
                int(movies[movie_id]['runtime']),
                movies[movie_id]['status'],
                float(movies[movie_id]['vote_average']),
                int(movies[movie_id]['vote_count']),
                int(movies[movie_id]['budget']),
                str(movies[movie_id]['original_language']),
                str(movies[movie_id]['original_title'])] 
                for movie_id in movies.keys()]
        with Benchmark('Insertion Films'):
            self.client.insert(table, data, column_names=['movie_id', 'title', 'popularity', 'release_date', 'revenue', 'runtime', 'status', 'vote_average', 'vote_count', 'budget', 'original_language', 'original_title', ], database='Movies')
        print('--------------- Films insérés ---------------')

    def __movie_genre(self, movieGenre : dict, table : str):
        data = []
        data += [[movie_id, genre['id']] for movie_id in movieGenre.keys() if movieGenre[movie_id]['genres'] for genre in movieGenre[movie_id]['genres']]
        with Benchmark('Insert relation movie-genre'):
            self.client.insert(table, data, ['movie_id', 'genre_id'], database='Movies')
        print('--------------- Relation films-genres insérés ---------------')

    def __movie_company(self, movieCompany : dict, table : str):
        data = [] 
        data += [[movie_id, prod['id']] for movie_id in movieCompany.keys() if movieCompany[movie_id]['production_companies'] for prod in movieCompany[movie_id]['production_companies']]
        with Benchmark('Insert relation movie-company'):
            self.client.insert(table, data, ['movie_id', 'company_id'], database='Movies')
        print('--------------- Relation films-company insérés ---------------')

    def __insert_1_movie_type(self, filmGenre : str, table : str):
        data = []
        data += [
        [movie_genre_id, movieGenre[movie_genre_id]]
        for movieGenre in filmGenre for movie_genre_id in movieGenre.keys()]
        with Benchmark('Insert movie genre'):
            self.client.insert(table, data, ['id', 'name'], database='Movies')
        print('--------------- Genres films insérés ---------------')

    def __serie_genre(self, serieGenre : str, table : str):
        data = []
        data += [[serie_id, genre['id']] for serie_id in serieGenre.keys() if serieGenre[serie_id]['genres'] for genre in serieGenre[serie_id]['genres']]
        with Benchmark('Insert relation serie-genre'):
            self.client.insert(table, data, ['serie_id', 'genre_id'], database='Movies')
        print('--------------- Relation serie-genres insérés ---------------')

    def __serie_company(self, serieCompany : str, table : str):
        data = []
        data = [[serie_id, company['id']] for serie_id in serieCompany.keys() if serieCompany[serie_id]['genres'] for company in serieCompany[serie_id]['genres']]
        with Benchmark('Insert relation serie-company'):
            self.client.insert(table, data, ['serie_id', 'company_id'], database='Movies')
        print('--------------- Relation serie-company insérés ---------------')

    def __insert_series(self, series : dict, table : str):
        data = []
        data += [[serie_id, 
                series[serie_id]['name'], 
                self.__getNameCreatedBy(series[serie_id]['created_by']), 
                str(series[serie_id]['first_air_date']),
                series[serie_id]['languages'],
                str(series[serie_id]['last_air_date']),
                series[serie_id]['number_of_seasons'],
                series[serie_id]['original_language'],
                series[serie_id]['original_name'],
                series[serie_id]['popularity'],
                series[serie_id]['vote_average'],
                series[serie_id]['vote_count']
                ] for serie_id in series.keys()]
        with Benchmark('Insert tv series'):        
            self.client.insert(table, data, ['id', 'name', 'created_by', 'first_air_date', 'languages', 'last_air_date', 'number_of_season', 'original_language', 'original_name', 'popularity', 'vote_average', 'vote_count'], database='Movies')
        print('--------------- Séries insérés ---------------')

    def __getNameCreatedBy(self, createdBy : dict):
        return [creators['name'] for creators in createdBy] if createdBy else []


    def __insert_1_serie_type(self, serieGenre : str, table : str):
        data = []
        data += [[serie_genre_id, serieGenre[serie_genre_id]]
            for serieGenre in serieGenre for serie_genre_id in serieGenre.keys()]
        with Benchmark('insert tv serie genre'):
            self.client.insert(table, data, ['id', 'name'], database='Movies')
        print('--------------- Genres séries insérés ---------------')

    def __insert_1_movie_actor(self, movieActor : dict, table : str):
        data = []
        data += [[actors['id'], movie_id, None if not actors['character'] else actors['character']
    ] for movie_id in movieActor.keys() for actors in movieActor[movie_id]['cast']]
        with Benchmark('Insert relation movie_actors'):    
            self.client.insert(table, data, ['actor_id', 'movie_id', 'character'], database='Movies')
        print('--------------- Relation movie-acteur insérés ---------------')

    def __insert_1_acteur(self, acteur : dict, table : str):
        data = []
        data += [[
            acteur_id, 
            acteur[acteur_id]['name'], 
            str(acteur[acteur_id]['birthday']), 
            str(acteur[acteur_id]['deathday']), 
            acteur[acteur_id]['gender'], 
            acteur[acteur_id]['known_for_department'], 
            acteur[acteur_id]['place_of_birth']
            ] for acteur_id in acteur.keys()]
        with Benchmark('insert actors'):
            self.client.insert(table, data, ['actor_id', 'name', 'birthday', 'deathday', 'gender', 'known_for_department', 'place_of_birth'], database='Movies')
        print('--------------- Acteurs insérés ---------------')

    def __insert_1_serie_actor(self, serieActor : dict, table : str):
        data = []
        data += [[actors['id'], serie_id, None if not actors['character'] else actors['character']
    ] for serie_id in serieActor.keys() for actors in serieActor[serie_id]['cast']]
        with Benchmark('Insert relation tv series_actors'):             
            self.client.insert(table, data, ['actor_id', 'serie_id', 'character'], database='Movies')
        print('--------------- Relation série-acteur insérés ---------------')

    def __insert_1_company(self, companies : dict, table : str):
        data = []
        data += [[
            company_id, 
            companies[company_id]['name'], 
            companies[company_id]['description'], 
            companies[company_id]['headquarters'], 
            companies[company_id]['origin_country']
            ] for company_id in companies.keys()]
        with Benchmark('Insert production company'):
            self.client.insert(table, data, ['id', 'name', 'description', 'headquarters', 'origin_country'], database='Movies')
        print('--------------- Prod company insérés ---------------')
        
    
    def deleteDBTables(self):
        self.client.query('CREATE DATABASE IF NOT EXISTS Movies;')
        self.client.query('USE Movies')
        self.client.query('DROP TABLE IF EXISTS listeFilms;')
        self.client.query('DROP TABLE IF EXISTS listeGenresFilm;')
        self.client.query('DROP TABLE IF EXISTS movies_genres;')
        self.client.query('DROP TABLE IF EXISTS listeSeries;')
        self.client.query('DROP TABLE IF EXISTS listeGenresSerie;')
        self.client.query('DROP TABLE IF EXISTS series_genres;')
        self.client.query('DROP TABLE IF EXISTS listeActeur;')
        self.client.query('DROP TABLE IF EXISTS listeFilmCredit;')
        self.client.query('DROP TABLE IF EXISTS listeSerieCredit;')
        self.client.query('DROP TABLE IF EXISTS listeProdCompany;')
        self.client.query('DROP TABLE IF EXISTS movie_company;')
        self.client.query('DROP TABLE IF EXISTS serie_company;')

    def createDatabaseStructure(self):
        # Création de la DB
        self.client.query('CREATE DATABASE IF NOT EXISTS Movies;')
        self.client.query('USE Movies;')
        
        # Création de la partie Films
        self.client.query("""CREATE TABLE IF NOT EXISTS listeFilms(
                    movie_id              Int64,
                    title                 String,
                    budget                Int64,
                    original_language     String,
                    original_title        String,
                    popularity            Int64,
                    release_date          Nullable(String),
                    revenue               Int64,
                    runtime               Int64,
                    status                String,
                    vote_average          Float64,
                    vote_count            Int64
                    )
                    ENGINE = MergeTree()
                    ORDER BY movie_id
                    PRIMARY KEY movie_id;
                    """)
        self.client.query("""CREATE TABLE IF NOT EXISTS listeGenresFilm(
                        id    Int64,
                        name  String
                    )ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;
                    """)
        self.client.query("""CREATE TABLE IF NOT EXISTS movies_genres(
                        movie_id  Int64,
                        genre_id  Int64
                    )ENGINE = MergeTree()
                    ORDER BY (movie_id, genre_id)
                    PRIMARY KEY (movie_id, genre_id);""")
        
        # Création de la partie Série
        self.client.query("""CREATE TABLE IF NOT EXISTS listeSeries(
                        id                    Int64,
                        name                  String,
                        created_by            Array(Nullable(String)),
                        first_air_date        Nullable(String),
                        languages             Array(String),
                        last_air_date         Nullable(String),
                        number_of_season      Int64,
                        original_language     String,
                        original_name         String,
                        popularity            Float32,
                        vote_average          Float32,
                        vote_count            Int64
                    ) ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS listeGenresSerie(
                        id    Int64,
                        name  String
                    ) ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS series_genres(
                        serie_id  Int64,
                        genre_id  Int64
                    ) ENGINE = MergeTree()
                    ORDER BY (serie_id, genre_id)
                    PRIMARY KEY (serie_id, genre_id);""")
        
        #Création de la liste d'Acteur
        self.client.query("""CREATE TABLE IF NOT EXISTS listeActeur(
                        actor_id              Int64,
                        name                  String,
                        birthday              Nullable(String),
                        deathday              Nullable(String),
                        gender                Int64,
                        known_for_department  Nullable(String),
                        place_of_birth        Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY actor_id
                    PRIMARY KEY actor_id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS listeFilmCredit(
                    actor_id     Int64,
                    movie_id     Int64,
                    character    Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY (actor_id, movie_id)
                    PRIMARY KEY (actor_id, movie_id)""")
        self.client.query("""CREATE TABLE IF NOT EXISTS listeSerieCredit(
                    actor_id     Int64,
                    serie_id     Int64,
                    character    Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY (actor_id, serie_id)
                    PRIMARY KEY (actor_id, serie_id)""")
        
        #Création de la partie boite de prod
        self.client.query("""CREATE TABLE IF NOT EXISTS listeProdCompany(
                        id                    Int64,
                        name                  String,
                        description           Nullable(String),
                        headquarters          String,
                        origin_country        Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS movie_company(
                    movie_id       Int64,
                    company_id     Int64
                    ) ENGINE = MergeTree()
                    ORDER BY (movie_id, company_id)
                    PRIMARY KEY (movie_id, company_id);""")
        self.client.query("""CREATE TABLE IF NOT EXISTS serie_company(
                    serie_id       Int64,
                    company_id     Int64
                    ) ENGINE = MergeTree()
                    ORDER BY (serie_id, company_id)
                    PRIMARY KEY (serie_id, company_id);""")
        print("--------------Vérification de la création de la base--------------")
        db = self.client.query("SHOW DATABASES ILIKE '%Mov%';")
        tab = self.client.query('SHOW TABLES FROM Movies;')
        print(db.result_columns)
        print(tab.result_columns)


