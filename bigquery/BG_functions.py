import json
import os
from google.cloud import bigquery
from google.api_core import retry
import time

client = bigquery.Client()

def create_table_if_not_exists(table_id, schema):
    client = bigquery.Client()
    try:
        client.get_table(table_id)
        print(f"La table {table_id} existe déjà.")
    except Exception:
        print(f"La table {table_id} n'existe pas. Création en cours...")

        table = bigquery.Table(table_id, schema=schema)

        table = client.create_table(table)
        print(f"La table {table_id} a été créée avec succès.")

def flush_table_if_not_empty(table_id):
    # Erreur si une insertion de valeur a été effectué il n'y a pas longtemps
    client = bigquery.Client()
    query_count = f"SELECT COUNT(*) as total_rows FROM `{table_id}`"
    query_job = client.query(query_count)
    result = query_job.result()
    total_rows = list(result)[0].total_rows

    if total_rows > 0:
        delete_query = f"DELETE FROM `{table_id}` WHERE TRUE;"
        query_job = client.query(delete_query)
        query_job.result()
        print(f"La table {table_id} a été vidée.")
    else:
        print(f"La table {table_id} est déjà vide.")

# Fonction pour convertir un fichier JSON en JSONL
def json_to_jsonl(json_file_path, jsonl_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as json_file:
        data = json.load(json_file)
    
    with open(jsonl_file_path, 'w', encoding='utf-8') as jsonl_file:
        if isinstance(data, dict):
            for key, value in data.items():
                jsonl_file.write(json.dumps({key: value}) + '\n')
        elif isinstance(data, list):
            for entry in data:
                jsonl_file.write(json.dumps(entry) + '\n')
        else:
            raise ValueError("Le fichier JSON doit contenir soit une liste soit un dictionnaire.")

# Fonction convertissant un fichier jsonl en remplaçant l'id (clé) comme une donnée afin de correspondre au format demandé par Big Query
# EX: {"16452": {"title": "Inception", . . .}} -> {"id": "16452", "title":"Inception", . . .}
def convert_jsonl_to_bigquery_format(jsonl_file_path, output_file_path):
    with open(jsonl_file_path, 'r', encoding='utf-8') as jsonl_file:
        with open(output_file_path, 'w', encoding='utf-8') as output_file:
            for line in jsonl_file:
                record = json.loads(line.strip())
                for movie_id, movie_data in record.items():
                    formatted_data = {'id': int(movie_id)}
                    formatted_data.update(movie_data)
                    json.dump(formatted_data, output_file)
                    output_file.write('\n')

# Fonction pour charger les données dans BigQuery
def load_data_to_bigquery(db_id, data):
    temps_insertion = 0
    client = bigquery.Client()

    combined_json_file = f"data/{data['name']}_combined.jsonl"
    combine_json_files(data['name'], data['number'], combined_json_file)
    # json_to_jsonl(combined_json_file, f"data/{data['name']}.jsonl")
    convert_jsonl_to_bigquery_format(f"data/{data['name']}_combined.jsonl", f"data/{data['name']}_BG_format.jsonl")

    create_table_if_not_exists(f"{db_id}.{data['name']}", data['schema'])
    
    table_id = f"{db_id}.{data['name']}"
    
    with open(f"data/{data['name']}_BG_format.jsonl", "rb") as source_file:
        job_config = bigquery.LoadJobConfig(
            source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON
        )
        
        start_time = time.time()
        load_job = client.load_table_from_file(source_file, table_id, job_config=job_config)
        load_job.result()
        end_time = time.time()

        temps_insertion += end_time - start_time

        if load_job.errors:
            print(f"Erreurs lors du chargement des données : {load_job.errors}")
        else:
            print(f"{load_job.output_rows} lignes ont été insérées avec succès dans {table_id}")

    # Supprimer les fichiers temporaires
    os.remove(f"data/{data['name']}_combined.jsonl")
    os.remove(f"data/{data['name']}_BG_format.jsonl")

    return temps_insertion

# Fonction pour charger directement un petit fichier JSONL qui n'a pas besoin
# d'être transformé dans BigQuery (movie_genres, etc...)
def load_transformed_data_to_bigquery(db_id, data):
    temps_insertion = 0

    if os.path.exists(f"data/{data['name']}.jsonl"):
        create_table_if_not_exists(db_id + '.' + data['name'], data['schema'])
        
        count_rows = 0
        rows_to_insert = []

        with open(f"data/{data['name']}.jsonl", 'r', encoding='utf-8') as file:
            for line in file:
                rows_to_insert.append(json.loads(line))
                count_rows += 1
        
        start_time = time.time()
        errors = client.insert_rows_json(db_id + '.' + data['name'], rows_to_insert)
        end_time = time.time()
        temps_insertion += end_time - start_time
        
        if errors:
            print(f"Erreurs lors de l'insertion de {data['name']} : {errors}")
        
        print(f"{count_rows} lignes de {data['name']} ont été insérées avec succès")
    
    return temps_insertion

# fonction permettant de combiner plusieurs fichiers json
def combine_json_files(base_name, num_files, output_file_jsonl):
    with open(output_file_jsonl, 'w', encoding='utf-8') as output:
        for i in range(num_files):
            file_name = f"data/{base_name}{i}.json"
            if os.path.exists(file_name):
                with open(file_name, 'r', encoding='utf-8') as json_file:
                    try:
                        data = json.load(json_file)
                        if isinstance(data, list):
                            for item in data:
                                json.dump(item, output, ensure_ascii=False)
                                output.write('\n')
                        else:
                            json.dump(data, output, ensure_ascii=False)
                            output.write('\n')
                    except json.JSONDecodeError as e:
                        print(f"Erreur de décodage JSON dans {file_name} : {e}")
            else:
                print(f"Fichier {file_name} non trouvé, il sera ignoré.")

    print(f"Les fichiers JSON ont été combinés avec succès dans {output_file_jsonl}")
