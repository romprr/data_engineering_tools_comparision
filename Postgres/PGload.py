from load import load_corpus
from memory_profiler import profile
import json
import sys
import re
import os
import time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'benchmark')))
from Benchmark import Benchmark # type: ignore


# Chemin du répertoire à explorer
chemin = './data'

# Regex pour l'extension .json
regex = r'^.*\.json$'

# Lister tous les fichiers du répertoire
fichiers_json = [fichier for fichier in os.listdir(chemin) if re.match(regex, fichier)]

def loadPG():
    for fichier in fichiers_json:
        with open(f"./data/{fichier}", 'r') as f:
            data = json.load(f)
        print("Insertion des données du fichier : " + fichier)
        with Benchmark(f'insertion de {fichier}'):
            load_corpus(data,fichier.split('.')[0])
        print('-------------------------------------------')    
loadPG()
