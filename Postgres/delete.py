import psycopg2
from dotenv import dotenv_values
import os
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

multiple_queries = """
DELETE FROM listefilmcredit;
DELETE FROM listeacteur;
DELETE FROM listefilms;
DELETE FROM listegenresfilm;
DELETE FROM listegenresserie;
DELETE FROM listeprodcompany;
DELETE FROM listeseriecredit;
DELETE FROM listeseries;
DELETE FROM movie_company;
DELETE FROM movies_genres;
DELETE FROM serie_company;
DELETE FROM series_genres;
"""


cursor.execute(multiple_queries)
conn.commit()

cursor.close()
conn.close()