from connect import Clickhouse_db
import json
import re
import os

if __name__ == '__main__':

    # Chemin du répertoire à explorer
    chemin = './data'

    # Regex pour l'extension .json
    regex = r'^.*\.json$'

    # Lister tous les fichiers du répertoire
    fichiers_json = [fichier for fichier in os.listdir(chemin) if re.match(regex, fichier)]

    print('Listes des fichiers trouvés : '+str(fichiers_json))

    db = Clickhouse_db(regenerate=True)

    load = False

    for fichier in fichiers_json:
        with open(f"./data/{fichier}", 'r') as f:
            data = json.load(f)
        if load:
            db.load_corpus(data=data, type_file=fichier.split('.')[0])