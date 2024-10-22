import json
from collections import OrderedDict

# Fonction convertissant un fichier jsonl en remplaçant l'id (clé) comme une donnée afin de correspondre au format demandé par Big Query
# EX: {"16452": {"title": "Inception", . . .}} -> {"id": "16452", "title":"Inception", . . .}
def convert_jsonl_to_bigquery_format(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', encoding='utf-8') as outfile:
        for line in infile:
            record = json.loads(line.strip())
            for movie_id, movie_data in record.items():
                ordered_data = OrderedDict([('id', int(movie_id))])
                ordered_data.update(movie_data)
                json.dump(ordered_data, outfile)
                outfile.write('\n')

# Exemple d'utilisation
convert_jsonl_to_bigquery_format('data/movies_jsonl.jsonl', 'data/movies_BG.jsonl')
