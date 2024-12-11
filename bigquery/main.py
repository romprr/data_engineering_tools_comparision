# fichier d'insertion de fichiers json
import json
import os
from google.cloud import bigquery
from BG_functions import *

db_id = 'disco-skyline-436514-j2.benchmark_insertion'
data_config = [
    {
        "name": "movie",
        "number": 37,
        "schema": [
            bigquery.SchemaField("id", "INT64", mode="REQUIRED"),
            bigquery.SchemaField("adult", "BOOLEAN", mode="NULLABLE"),
            bigquery.SchemaField("backdrop_path", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("belongs_to_collection", "RECORD", mode="NULLABLE", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("poster_path", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("backdrop_path", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("budget", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("genres", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("homepage", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("imdb_id", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("origin_country", "STRING", mode="REPEATED"),
            bigquery.SchemaField("original_language", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("original_title", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("overview", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("popularity", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("poster_path", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("production_companies", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("logo_path", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("origin_country", "STRING", mode="NULLABLE"),
            ]),
            
            bigquery.SchemaField("production_countries", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("iso_3166_1", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
            ]),
            
            bigquery.SchemaField("release_date", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("revenue", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("runtime", "INT64", mode="NULLABLE"),
            
            bigquery.SchemaField("spoken_languages", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("english_name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("iso_639_1", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
            ]),
            
            bigquery.SchemaField("status", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("tagline", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("title", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("video", "BOOLEAN", mode="NULLABLE"),
            bigquery.SchemaField("vote_average", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("vote_count", "INT64", mode="NULLABLE"),
        ]
    },
    {
        "name": "movie_genres",
        "number": 1,
        "schema": [
            bigquery.SchemaField("id", "INT64"),
            bigquery.SchemaField("name", "STRING")
        ]
    },
    {
        "name": "person",
        "number": 110,
        "schema": [
            bigquery.SchemaField("id", "INT64", mode="REQUIRED"),
            bigquery.SchemaField("adult", "BOOLEAN", mode="NULLABLE"),
            bigquery.SchemaField("also_known_as", "STRING", mode="REPEATED"),
            bigquery.SchemaField("biography", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("birthday", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("deathday", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("gender", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("homepage", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("imdb_id", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("known_for_department", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("place_of_birth", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("popularity", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("profile_path", "STRING", mode="NULLABLE")
        ]
    },
    {
        "name": "production_company",
        "number": 2,
        "schema": [
            bigquery.SchemaField("id", "INT64", mode="REQUIRED"),
            bigquery.SchemaField("description", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("headquarters", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("homepage", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("logo_path", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("name", "STRING", mode="REQUIRED"),
            bigquery.SchemaField("origin_country", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("parent_company", "RECORD", mode="NULLABLE", fields=[
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("logo_path", "STRING", mode="NULLABLE")
            ])
        ]
    },
    {
        "name": "tv_genres",
        "number": 1,
        "schema": [
            bigquery.SchemaField("id", "INT64", mode="REQUIRED"),
            bigquery.SchemaField("name", "STRING", mode="REQUIRED")
        ]
    },
    {
        "name": "tv_series",
        "number": 4,
        "schema": [
            bigquery.SchemaField("id", "INT64", mode="REQUIRED"),
            bigquery.SchemaField("adult", "BOOLEAN", mode="NULLABLE"),
            bigquery.SchemaField("backdrop_path", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("created_by", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("credit_id", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("original_name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("gender", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("profile_path", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("episode_run_time", "INT64", mode="REPEATED"),
            bigquery.SchemaField("first_air_date", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("genres", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("homepage", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("in_production", "BOOLEAN", mode="NULLABLE"),
            bigquery.SchemaField("languages", "STRING", mode="REPEATED"),
            bigquery.SchemaField("last_air_date", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("last_episode_to_air", "RECORD", mode="NULLABLE", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("overview", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("vote_average", "FLOAT", mode="NULLABLE"),
                bigquery.SchemaField("vote_count", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("air_date", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("episode_number", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("episode_type", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("runtime", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("season_number", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("show_id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("still_path", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("production_code", "STRING", mode="NULLABLE"),
            ]),
            bigquery.SchemaField("name", "STRING", mode="REQUIRED"),
            bigquery.SchemaField("next_episode_to_air", "RECORD", mode="NULLABLE", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("overview", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("vote_average", "FLOAT64", mode="NULLABLE"),
                bigquery.SchemaField("vote_count", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("air_date", "DATE", mode="NULLABLE"),
                bigquery.SchemaField("episode_number", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("episode_type", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("production_code", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("runtime", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("season_number", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("show_id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("still_path", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("networks", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("logo_path", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("origin_country", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("number_of_episodes", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("number_of_seasons", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("origin_country", "STRING", mode="REPEATED"),
            bigquery.SchemaField("original_language", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("original_name", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("overview", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("popularity", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("poster_path", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("vote_average", "FLOAT", mode="NULLABLE"),
            bigquery.SchemaField("vote_count", "INT64", mode="NULLABLE"),
            bigquery.SchemaField("type", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("tagline", "STRING", mode="NULLABLE"),
            bigquery.SchemaField("production_companies", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("logo_path", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("origin_country", "STRING", mode="NULLABLE"),
            ]),
            bigquery.SchemaField("production_countries", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("iso_3166_1", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("seasons", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("air_date", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("episode_count", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("id", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("overview", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("poster_path", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("season_number", "INT64", mode="NULLABLE"),
                bigquery.SchemaField("vote_average", "FLOAT", mode="NULLABLE"),
                bigquery.SchemaField("still_path", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("spoken_languages", "RECORD", mode="REPEATED", fields=[
                bigquery.SchemaField("english_name", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("iso_639_1", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("name", "STRING", mode="NULLABLE")
            ]),
            bigquery.SchemaField("status", "STRING", mode="NULLABLE"),
        ]
    }
]

client = bigquery.Client()

temps = load_data_to_bigquery(db_id, data_config[5])
# temps = load_transformed_data_to_bigquery(db_id, data_config[0])
print(temps)