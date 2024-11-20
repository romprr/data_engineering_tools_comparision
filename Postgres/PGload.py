import sys
from load import load_corpus
from memory_profiler import profile
import json
import re
import os
import time
from dotenv import dotenv_values
import psycopg2
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'benchmark')))
from Benchmark import Benchmark # type: ignore


# Chemin du répertoire à explorer
chemin = './data'

# Regex pour l'extension .json
regex = r'^.*\.json$'

# Lister tous les fichiers du répertoire
fichiers_json = [fichier for fichier in os.listdir(chemin) if re.match(regex, fichier)]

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

def loadPG():
    for fichier in fichiers_json:
        with Benchmark(f"insertion de {fichier}"):
            with open(f"./data/{fichier}", 'r') as f:
                data = json.load(f)
        load_corpus(data,fichier.split('.')[0])
loadPG()        

cursor.close()
conn.close()
