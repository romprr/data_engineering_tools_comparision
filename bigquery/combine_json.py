import json

# Fonction permettant de combiner plusieurs fichiers json
def combine_json_files(array_file_path, output_file_path):
    combined_data = dict()
    for file_path in array_file_path:
        with open(file_path, 'r') as file:
            data = json.load(file)
        combined_data.update(data)

    with open(output_file_path, 'w') as output_file:
        json.dump(combined_data, output_file, indent=4)

    print(f"Les fichiers ont été combinés et enregistrés dans {output_file_path}")


array_file_path = ['data/movie0.json', 'data/movie1.json', 'data/movie2.json']

combine_json_files(array_file_path, 'movies.json')

