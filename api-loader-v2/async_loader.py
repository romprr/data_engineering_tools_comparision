from api_loader import ApiLoader
from credentials import Credentials
import os
import asyncio
import aiohttp
import json

class AsyncLoader():
    
    def __init__(self) -> None:
        
        self.headers = {
                    "accept": "application/json",
                    "Authorization": f'Bearer {Credentials.get_key()}'
            }
        self.api = ApiLoader()
        
        self.movie = 'movie'
        self.cast = 'person'
        self.production = 'company'
        self.series = 'tv'
    
    async def loadX(self, x: int, type_url='movie', type_file='movie', max_req_rate = 50):
        ids = []
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
            id_data = json.loads(file.read())

            for i in range(x) :
                ids.append(f'https://api.themoviedb.org/3/{type_url}/{id_data.pop(0)}?language=en-US')
        
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(id_data, indent=4))
        
        with open(os.path.join(Credentials.get_data(), f'{type_file}.json'), 'r', encoding='utf8') as file:
            data = json.loads(file.read())
            
        semaphore = asyncio.Semaphore(max_req_rate)
        tasks = []
        for i, url in enumerate(ids):
            # Limite à 50 requêtes par seconde
            if i > 0 and i % max_req_rate == 0:
                await asyncio.sleep(1)
                tasks.append(self.api.fetch_and_save(url, os.path.join(Credentials.get_data(), f'{type_file}.json'), type_file ,semaphore , data))
            else:
                tasks.append(self.api.fetch_and_save(url, os.path.join(Credentials.get_data(), f'{type_file}.json'), type_file,semaphore , data))
        
        await asyncio.gather(*tasks)

        with open(os.path.join(Credentials.get_data(), f'{type_file}.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(data, indent=4))
    
    def load_all(self, type_url, type_file, x= 50, max_req_rate=50, ask_user_to_stop = True):
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
            movie_len = len(json.loads(file.read()))

        user_continue = ask_user_to_stop
        if user_continue :
            while user_continue and movie_len != 0 :
                if movie_len < x :
                    asyncio.run(self.loadX(movie_len, type_url, type_file, max_req_rate))
                else :
                    asyncio.run(self.loadX(x, type_url, type_file, max_req_rate))
                user_continue = bool(int(input(f'{x} Films ont été ajoutés, voulez vous continuer ? [1/0]')))
                
                with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
                    movie_len = len(json.loads(file.read()))
        else :
            while movie_len != 0 :
                if movie_len < x :
                    asyncio.run(self.loadX(movie_len, type_url, type_file, max_req_rate))
                else :
                    asyncio.run(self.loadX(x, type_url, type_file, max_req_rate))
                
                with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
                    movie_len = len(json.loads(file.read()))
    
    