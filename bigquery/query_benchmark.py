from google.cloud import bigquery
import time
import json

def create_table_if_not_exists(table_id):
    client = bigquery.Client()
    try:
        client.get_table(table_id)
        print(f"La table {table_id} existe déjà.")
    except Exception:
        print(f"La table {table_id} n'existe pas. Création en cours...")

        schema = [
            bigquery.SchemaField("query", "STRING", mode="REQUIRED"),
            bigquery.SchemaField("description", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("execution_time_seconds_min", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("execution_time_seconds_avg", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("execution_time_seconds_max", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("total_bytes_processed", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("total_bytes_billed", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("memory_usage", "STRING", mode="NULLABLE")
        ]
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


client = bigquery.Client()
table_id = "disco-skyline-436514-j2.TMDB.query_performance"
create_table_if_not_exists(table_id)
# Si un flush de la table est demandé
# flush_table_if_not_empty(table_id)

with open("bigquery/requests_benchmark.json", 'r') as file:
    requests = json.load(file)

    # Accéder à chaque requête et description dans une boucle
    benchmark_data = []
    for request in requests:
        query = request['query']
        description = request['description']

        job = client.query(query)
        
        job.result()
        query_stats = job._properties['statistics']['query']

        #Bytes traités
        total_bytes_processed = int(query_stats['totalBytesProcessed'])
        #Bytes alloués/facturés
        total_bytes_billed = int(query_stats['totalBytesBilled'])
        # Non disponible pour des requêtes trop peu couteuses à voir pour AirFrance
        memory_usage = query_stats.get('memoryUsage', 'N/A')
        execution_time = []
        for i in range(1, 100):
            start_time = time.time()
            result = job.result()
            end_time = time.time()
            execution_time.append(end_time - start_time)
        # Tableau de données
        # Slot used à traiter si disponible pour PostGre et ClickHouse
        benchmark_data.append(
            {
                "query": query,
                "description": description,
                "execution_time_seconds_min": min(execution_time),
                "execution_time_seconds_avg": sum(execution_time) / len(execution_time),
                "execution_time_seconds_max": max(execution_time),
                "total_bytes_processed": total_bytes_processed,
                "total_bytes_billed": total_bytes_billed,
                "memory_usage": memory_usage
            }
        )
    errors = client.insert_rows_json(table_id, benchmark_data)

if errors == []:
    print("Les données de performance ont été insérées avec succès.")
else:
    print(f"Des erreurs ont été rencontrées lors de l'insertion : {errors}")
