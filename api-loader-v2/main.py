from credentials import Credentials
from daily_loader import DailyLoader
from api_loader import ApiLoader
from async_loader import AsyncLoader
import os
import json
import aiohttp
import asyncio

url = ''
headers = {
                "accept": "application/json",
                "Authorization": f'Bearer {Credentials.get_key()}'
        }
a = ApiLoader()

async def loadX(x: int, type_url='movie'):
    ids = []
    with open(os.path.join(Credentials.get_data(), 'movie_clean_ids.json'), 'r', encoding='utf8') as file :
        id_data = json.loads(file.read())

        for i in range(x) :
            ids.append(f'https://api.themoviedb.org/3/movie/{id_data.pop(0)}?language=en-US')
    
    with open(os.path.join(Credentials.get_data(), 'movie_clean_ids.json'), 'w', encoding='utf8') as file:
        file.write(json.dumps(id_data, indent=4))
    
    with open(os.path.join(Credentials.get_data(), 'movie.json'), 'r', encoding='utf8') as file:
        data = json.loads(file.read())
        
    semaphore = asyncio.Semaphore(45)
    tasks = []
    for i, url in enumerate(ids):
        # Limite à 50 requêtes par seconde
        if i > 0 and i % 45 == 0:
            await asyncio.sleep(1)
            tasks.append(a.fetch_and_save(url, os.path.join(Credentials.get_data(), 'movie.json'), 'movie',semaphore , data))
        tasks.append(a.fetch_and_save(url, os.path.join(Credentials.get_data(), 'movie.json'), 'movie',semaphore , data))
    
    await asyncio.gather(*tasks)

    with open(os.path.join(Credentials.get_data(), 'movie.json'), 'w', encoding='utf8') as file:
        file.write(json.dumps(data, indent=4))

d = DailyLoader()
d.load()

a_loader = AsyncLoader()
a_loader.load_all(a_loader.series, d.series) # Chargement des séries
