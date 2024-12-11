from daily_loader import DailyLoader
from async_loader import AsyncLoader
import datetime

import os
from credentials import Credentials
import json

if __name__ == '__main__':
    d = DailyLoader()
    d.load()

    a_loader = AsyncLoader()
    # Pour charger les films, remplacer "series" par "movie"
    # a_loader.load_all(a_loader.production, d.production, nb_oc_per_file=50_000, ask_user_to_stop=False)
    
    # Chargement complet des données avec demandes à l'utilisateur toutes les 40 requêtes
    # a_loader.load_all(a_loader.movie, d.movie, nb_oc_per_file=50)
    # a_loader.load_all(a_loader.series, d.series)
    # a_loader.load_all(a_loader.cast, d.cast)
    # a_loader.load_all(a_loader.production, d.production)
    # a_loader.loadAllGenres()
    
    # a_loader.loadAllCredits(a_loader.movie, nb_oc_per_file=100, ask_user_to_stop=True)
    # a_loader.loadAllCredits(a_loader.series)
    
    # a_loader.loadAllGenres()
    
    # a_loader.init_credits_ids(a_loader.movie)
    
    # a_loader.loadXCastingCreditsV2PROMAX(a_loader.movie)
    
    # a_loader.loadAllCredits(a_loader.series, d.series, nb_oc_per_file=25_000, ask_user_to_stop=False)
    
    # a_loader.merge_files(d.series)
    # a_loader.merge_files(a_loader.movie)
    # a_loader.merge_files(d.production)
    # a_loader.merge_files(a_loader.cast)
    
    # a_loader.merge_files(f'credits_{d.series}_')
    a_loader.merge_in_multiple_files(f'credits_{a_loader.movie}_')
    
    
    # Code pour charger par plage de 200 requêtes
    # a_loader.load_all(a_loader.series, d.series, 200)
    
    # Code pour charger par plage de 200 requêtes et sans demande pour continuer a faire tourner
    # le programme sans demander l'autorisation à l'utilisateur
    
    # a_loader.load_all(a_loader.series, d.series, 200, ask_user_to_stop=False)
    
    # Code pour augmenter le nombre de requêtes faites avant de mettre un temps de pause (avec les paramètres du cas précédent)
    # a_loader.load_all(a_loader.series, d.series, 200, max_req_rate=100 ask_user_to_stop=False)


# with open(os.path.join(Credentials.get_data(), f'tv_series_clean_ids.json'), 'r', encoding='utf8') as file :
#     print(len(json.loads(file.read())))