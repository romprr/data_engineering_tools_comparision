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
                if i >= x :
                    break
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
                tasks.append(self.api.fetch_and_save(url, semaphore , data))
            else:
                tasks.append(self.api.fetch_and_save(url, semaphore , data))
        
        await asyncio.gather(*tasks)

        with open(os.path.join(Credentials.get_data(), f'{type_file}.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(data, indent=4))
    
    def load_all(self, type_url: str, type_file: str, x: int= 50, max_req_rate : int =50, ask_user_to_stop : bool = True):
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
            movie_len = len(json.loads(file.read()))

        user_continue = ask_user_to_stop
        if user_continue :
            while user_continue and movie_len != 0 :
                if movie_len < x :
                    asyncio.run(self.loadX(movie_len, type_url, type_file, max_req_rate))
                    user_continue = bool(int(input(f'{abs(x-movie_len)} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]')))
                else :
                    asyncio.run(self.loadX(x, type_url, type_file, max_req_rate))
                    user_continue = bool(int(input(f'{x} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]')))
                
                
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
    
    async def loadGenres(self, type_url : str, max_req_rate : int =50) :
        """Charge des genres (movie ou series) depuis l'API TMDB

        Args:
            type_url (str): movie ou tv, permet de spécifier quel genres charger
            max_req_rate (int, optional): Maximum de requêtes par secondes. Defaults to 50.
        """        
            
        semaphore = asyncio.Semaphore(max_req_rate)
        url = f'https://api.themoviedb.org/3/genre/{type_url}/list'
        data = {}
        
        tasks = [self.api.fetch_and_save(url, semaphore , data, True)]
        
        await asyncio.gather(*tasks)

        with open(os.path.join(Credentials.get_data(), f'{type_url}_genres.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(data, indent=4))
    
    def loadAllGenres(self, max_req_rate: int =50) :
        for type_url in [self.series, self.movie] :
            asyncio.run(self.loadGenres(type_url, max_req_rate))
    
    
    async def loadXCastingCredits(self, x, type_url: str, max_req_rate: int = 50, id_start = 0) :
        ids = []
        if not os.path.isfile(os.path.join(Credentials.get_data(), f'person_{type_url}_credits.json')):
            with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits.json'), 'w', encoding='utf8') as file:
                file.write(json.dumps({}, indent=4))
        with open(os.path.join(Credentials.get_data(), f'person.json'), 'r', encoding='utf8') as file :
            id_data = list(json.loads(file.read()).keys())[id_start:]

            for i in range(x) :
                if i > len(id_data)-1 :
                    break
                ids.append(f'https://api.themoviedb.org/3/person/{id_data[i]}/{type_url}_credits')
        
        with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits.json'), 'r', encoding='utf8') as file:
            data = json.loads(file.read())
            
        semaphore = asyncio.Semaphore(max_req_rate)
        tasks = []
        for i, url in enumerate(ids):

            if i > 0 and i % max_req_rate == 0:
                await asyncio.sleep(1)
                tasks.append(self.api.fetch_and_save(url, semaphore , data, isCredits=True, personCreditId=id_data.pop(0)))
            else:
                tasks.append(self.api.fetch_and_save(url, semaphore , data, isCredits=True, personCreditId=id_data.pop(0)))
        
        await asyncio.gather(*tasks)
        
        with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(data, indent=4))
        
        return id_data

    def loadAllCredits(self, type_url : str, x : int = 50, max_req_rate : int = 50, ask_user_to_stop : bool = True) :
        with open(os.path.join(Credentials.get_data(), f'person.json'), 'r', encoding='utf8') as file :
            movie_len = len(json.loads(file.read()))
        
        # Création d'un json temporaire pour accéder aux id des acteurs


        last_id = 0
        user_continue = ask_user_to_stop
        if user_continue :
            while user_continue and last_id < movie_len-1:
            
                print(last_id, movie_len)
                if movie_len < x :
                    asyncio.run(self.loadXCastingCredits(movie_len, type_url, max_req_rate, id_start=last_id))
                    last_id = movie_len-1
                else :
                    asyncio.run(self.loadXCastingCredits(x, type_url, max_req_rate, id_start=last_id))
                    last_id += x
                user_continue = bool(int(input(f'{x} Crédits ont été ajoutés, voulez vous continuer ? [1/0]')))
                
        else :
            while movie_len != 0 :
                if movie_len < x :
                    asyncio.run(self.loadXCastingCredits(movie_len, type_url, max_req_rate, id_start=last_id))
                    last_id = movie_len-1
                else :
                    asyncio.run(self.loadXCastingCredits(x, type_url, max_req_rate, id_start= last_id))
                    last_id += x
    