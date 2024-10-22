from google.cloud import bigquery

def load_json_to_bigquery(dataset_id, table_id, json_file_path):
    """
    Charge des données depuis un fichier JSON vers une table BigQuery.

    :param dataset_id: ID du dataset BigQuery.
    :param table_id: ID de la table BigQuery.
    :param json_file_path: Chemin vers le fichier JSON à importer.
    """
    client = bigquery.Client()
    table_ref = client.dataset(dataset_id).table(table_id)
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,  # Format JSONL
        autodetect=True # Autodétection du schéma de la BD
    )
    with open(json_file_path, "rb") as source_file:
        job = client.load_table_from_file(source_file, table_ref, job_config=job_config)
    job.result()

    print(f"Chargement des données terminé dans la table {table_id}.")

# Exemple d'utilisation
dataset_id = 'TMDB'
table_id = 'movies'
json_file_path = 'data/movies_BG.jsonl'

load_json_to_bigquery(dataset_id, table_id, json_file_path)