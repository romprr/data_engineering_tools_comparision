import json

# Fonction permettant de transformer un fichier json en un fichier jsonl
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

    print(f"Conversion terminée : {jsonl_file_path}")

json_to_jsonl('data/movies.json', 'data/movies_jsonl.jsonl')