from connect import load_corpus
import json
import re
import os

# Chemin du répertoire à explorer
chemin = './data'

# Regex pour l'extension .json
regex = r'^.*\.json$'

# Lister tous les fichiers du répertoire
fichiers_json = [fichier for fichier in os.listdir(chemin) if re.match(regex, fichier)]

print('Listes des fichiers trouvés : '+str(fichiers_json))

for fichier in fichiers_json:
    with open(f".\data\{fichier}", 'r') as f:
        data = json.load(f)
    print("Insertion des données du fichier : " + fichier)
    load_corpus(data, fichier.split('.')[0], False, len(data))