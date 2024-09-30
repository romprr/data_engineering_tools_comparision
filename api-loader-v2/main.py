from daily_loader import DailyLoader
from async_loader import AsyncLoader

if __name__ == '__main__':
    d = DailyLoader()
    d.load()

    a_loader = AsyncLoader()
    # Pour charger les films, remplacer "series" par "movie"
    a_loader.load_all(a_loader.series, d.series)
    
    # Code pour charger par plage de 200 requêtes
    # a_loader.load_all(a_loader.series, d.series, 200)
    
    # Code pour charger par plage de 200 requêtes et sans demande pour continuer a faire tourner
    # le programme sans demander l'autorisation à l'utilisateur
    
    # a_loader.load_all(a_loader.series, d.series, 200, ask_user_to_stop=False)
    
    # Code pour augmenter le nombre de requêtes faites avant de mettre un temps de pause (avec les paramètres du cas précédent)
    # a_loader.load_all(a_loader.series, d.series, 200, max_req_rate=100 ask_user_to_stop=False)