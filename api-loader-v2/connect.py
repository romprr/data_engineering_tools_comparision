import clickhouse_connect
from dotenv import load_dotenv
from datetime import datetime
import os
from Benchmark import Benchmark
class Clickhouse_db:

    def __init__(self, regenerate : bool) -> None:

        load_dotenv()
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
                with Benchmark('Insert movies'):
                    self.__insert_movies(data, 'listeFilms')
                with Benchmark('Insert relation movie-genre'):
                    self.__movie_genre(data, 'movies_genres')
                with Benchmark('Insert relation movie-company'):
                    self.__movie_company(data, 'movie_company')
            
            case 'tv_series' :
                with Benchmark('Insert tv series'):
                    self.__insert_series(data, 'listeSeries')
                with Benchmark('Insert relation serie-genre'):
                    self.__serie_genre(data, 'series_genres')
                with Benchmark('Insert relation serie-company'):
                    self.__serie_company(data, 'serie_company')
        
            case 'movie_genres' :
                with Benchmark('Insert movie genre'):
                    self.__insert_1_movie_type(data, 'listeGenresFilm')
            
            case 'tv_genres' :
                with Benchmark('insert tv serie genre'):
                    self.__insert_1_serie_type(data, 'listeGenresSerie')
            
            case 'person' :
                with Benchmark('insert actors'):
                    self.__insert_1_acteur(data, 'listeActeur')

            case 'person_movie_credits' :
                with Benchmark('Insert relation movie_actors'):    
                    self.__insert_1_movie_actor(data, 'listeFilmCredit')

            case 'person_tv_credits' :
                with Benchmark('Insert relation tv series_actors'):             
                    self.__insert_1_serie_actor(data, 'listeSerieCredit')

            case 'production_company' :
                with Benchmark('Insert production company'):
                    self.__insert_1_company(data, 'listeProdCompany')

    def convert_str_to_date(self, release_date : datetime) -> datetime:
        try:
            return datetime.strptime(release_date, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            #print(f"Invalid date format for {release_date}, setting to None value.")
            return None

    def __insert_movies(self, movies : dict, table : str):
        data = []
        data += [[movie_id, 
                movies[movie_id]['title'], 
                int(movies[movie_id]['budget']),
                movies[movie_id]['original_language'],
                movies[movie_id]['original_title'],
                int(movies[movie_id]['popularity']),
                self.convert_str_to_date(movies[movie_id]['release_date']),
                int(movies[movie_id]['revenue']),
                int(movies[movie_id]['runtime']),
                movies[movie_id]['status'],
                float(movies[movie_id]['vote_average']),
                int(movies[movie_id]['vote_count'])] 
                for movie_id in movies.keys()]
        self.client.insert(table, data, column_names=['movie_id', 'title', 'budget', 'original_language', 'original_title', 'popularity', 'release_date', 'revenue', 'runtime', 'status', 'vote_average', 'vote_count'], database='Movies')
        print('--------------- Films insérés ---------------')

    def __movie_genre(self, movieGenre : dict, table : str):
        data = []
        data += [[movie_id, genre['id']] for movie_id in movieGenre.keys() if movieGenre[movie_id]['genres'] for genre in movieGenre[movie_id]['genres']]
        self.client.insert(table, data, ['movie_id', 'genre_id'], database='Movies')
        print('--------------- Relation films-genres insérés ---------------')

    def __movie_company(self, movieCompany : dict, table : str):
        data = [] 
        data += [[movie_id, prod['id']] for movie_id in movieCompany.keys() if movieCompany[movie_id]['production_companies'] for prod in movieCompany[movie_id]['production_companies']]
        self.client.insert(table, data, ['movie_id', 'company_id'], database='Movies')
        print('--------------- Relation films-company insérés ---------------')

    def __insert_1_movie_type(self, filmGenre : str, table : str):
        data = []
        data = [[film_genre_id, filmGenre[film_genre_id]] for film_genre_id in filmGenre.keys()]
        self.client.insert(table, data, ['id', 'name'], database='Movies')
        print('--------------- Genres films insérés ---------------')

    def __serie_genre(self, serieGenre : str, table : str):
        data = []
        data += [[serie_id, genre['id']] for serie_id in serieGenre.keys() if serieGenre[serie_id]['genres'] for genre in serieGenre[serie_id]['genres']]
        self.client.insert(table, data, ['serie_id', 'genre_id'], database='Movies')
        print('--------------- Relation serie-genres insérés ---------------')

    def __serie_company(self, serieCompany : str, table : str):
        data = []
        data = [[serie_id, company['id']] for serie_id in serieCompany.keys() if serieCompany[serie_id]['genres'] for company in serieCompany[serie_id]['genres']]
        self.client.insert(table, data, ['serie_id', 'company_id'], database='Movies')
        print('--------------- Relation serie-company insérés ---------------')

    def __insert_series(self, series : dict, table : str):
        data = []
        data += [[serie_id, 
                series[serie_id]['name'], 
                self.__getNameCreatedBy(series[serie_id]['created_by']), 
                self.convert_str_to_date(series[serie_id]['first_air_date']),
                series[serie_id]['languages'],
                self.convert_str_to_date(series[serie_id]['last_air_date']),
                series[serie_id]['next_episode_to_air'],
                series[serie_id]['number_of_episodes'],
                series[serie_id]['number_of_seasons'],
                series[serie_id]['original_language'],
                series[serie_id]['original_name'],
                series[serie_id]['popularity'],
                series[serie_id]['vote_average'],
                series[serie_id]['vote_count']
                ] for serie_id in series.keys()]
        self.client.insert(table, data, ['id', 'name', 'created_by', 'first_air_date', 'languages', 'last_air_date', 'next_episode_to_air', 'number_of_episode', 'number_of_season', 'original_language', 'original_name', 'popularity', 'vote_average', 'vote_count'], database='Movies')
        print('--------------- Séries insérés ---------------')

    def __getNameCreatedBy(self, createdBy : dict):
        return [creators['name'] for creators in createdBy] if createdBy else []


    def __insert_1_serie_type(self, serieGenre : str, table : str):
        data = []
        data += [[serie_genre_id, serieGenre[serie_genre_id]] for serie_genre_id in serieGenre.keys()]
        self.client.insert(table, data, ['id', 'name'], database='Movies')
        print('--------------- Genres séries insérés ---------------')

    def __insert_1_movie_actor(self, movieActor : dict, table : str):
        data = []
        data += [[
            actor_id,
            actor['id'],
            None if not actor['character'] else actor['character']
            ] for actor_id in movieActor.keys() for actor in movieActor[actor_id]]
        self.client.insert(table, data, ['actor_id', 'movie_id', 'character'], database='Movies')
        print('--------------- Relation movie-acteur insérés ---------------')

    def __insert_1_acteur(self, acteur : dict, table : str):
        data = []
        data += [[
            acteur_id, 
            acteur[acteur_id]['name'], 
            self.convert_str_to_date(acteur[acteur_id]['birthday']), 
            self.convert_str_to_date(acteur[acteur_id]['deathday']), 
            acteur[acteur_id]['gender'], 
            acteur[acteur_id]['known_for_department'], 
            acteur[acteur_id]['place_of_birth']
            ] for acteur_id in acteur.keys()]
        self.client.insert(table, data, ['actor_id', 'name', 'birthday', 'deathday', 'gender', 'known_for_department', 'place_of_birth'], database='Movies')
        print('--------------- Acteurs insérés ---------------')

    def __insert_1_serie_actor(self, serieActor : dict, table : str):
        data = [[
            actor_id, 
            actor['id'], 
            None if not actor['character'] else actor['character']  
            ] for actor_id in serieActor.keys() for actor in serieActor[actor_id]]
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
        self.client.insert(table, data, ['id', 'name', 'description', 'headquarters', 'origin_country'], database='Movies')
        print('--------------- Prod company insérés ---------------')
        
    
    def deleteDBTables(self):
        self.client.query('USE Movies;')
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
        self.client.query("""CREATE TABLE IF NOT EXISTS listeGenresFilm(
                        id    Int256,
                        name  String
                    )ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;
                    """)
        self.client.query("""CREATE TABLE IF NOT EXISTS movies_genres(
                        movie_id  Int256,
                        genre_id  Int256
                    )ENGINE = MergeTree()
                    ORDER BY (movie_id, genre_id)
                    PRIMARY KEY (movie_id, genre_id);""")
        
        # Création de la partie Série
        self.client.query("""CREATE TABLE IF NOT EXISTS listeSeries(
                        id                    Int256,
                        name                  String,
                        created_by            Array(Nullable(String)),
                        first_air_date        Nullable(Date32),
                        languages             Array(String),
                        last_air_date         Nullable(Date32),
                        next_episode_to_air   Nullable(String),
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
        self.client.query("""CREATE TABLE IF NOT EXISTS listeGenresSerie(
                        id    Int256,
                        name  String
                    ) ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS series_genres(
                        serie_id  Int256,
                        genre_id  Int256
                    ) ENGINE = MergeTree()
                    ORDER BY (serie_id, genre_id)
                    PRIMARY KEY (serie_id, genre_id);""")
        
        #Création de la liste d'Acteur
        self.client.query("""CREATE TABLE IF NOT EXISTS listeActeur(
                        actor_id              Int256,
                        name                  String,
                        birthday              Nullable(Date32),
                        deathday              Nullable(Date32),
                        gender                Int256,
                        known_for_department  String,
                        place_of_birth        Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY actor_id
                    PRIMARY KEY actor_id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS listeFilmCredit(
                    actor_id     Int256,
                    movie_id     Int256,
                    character    Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY (actor_id, movie_id)
                    PRIMARY KEY (actor_id, movie_id)""")
        self.client.query("""CREATE TABLE IF NOT EXISTS listeSerieCredit(
                    actor_id     Int256,
                    serie_id     Int256,
                    character    Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY (actor_id, serie_id)
                    PRIMARY KEY (actor_id, serie_id)""")
        
        #Création de la partie boite de prod
        self.client.query("""CREATE TABLE IF NOT EXISTS listeProdCompany(
                        id                    Int256,
                        name                  String,
                        description           Nullable(String),
                        headquarters          String,
                        origin_country        Nullable(String)
                    ) ENGINE = MergeTree()
                    ORDER BY id
                    PRIMARY KEY id;""")
        self.client.query("""CREATE TABLE IF NOT EXISTS movie_company(
                    movie_id       Int256,
                    company_id     Int256
                    ) ENGINE = MergeTree()
                    ORDER BY (movie_id, company_id)
                    PRIMARY KEY (movie_id, company_id);""")
        self.client.query("""CREATE TABLE IF NOT EXISTS serie_company(
                    serie_id       Int256,
                    company_id     Int256
                    ) ENGINE = MergeTree()
                    ORDER BY (serie_id, company_id)
                    PRIMARY KEY (serie_id, company_id);""")
        
        print("--------------Vérification de la création de la base--------------")
        db = self.client.query("SHOW DATABASES ILIKE '%Mov%';")
        tab = self.client.query('SHOW TABLES FROM Movies;')
        print(db.result_columns)
        print(tab.result_columns)


