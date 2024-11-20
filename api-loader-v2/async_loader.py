from api_loader import ApiLoader
from credentials import Credentials
import os
import asyncio
import aiohttp
import json

class AsyncLoader():
    """Class with the functions needed to load data from the API.
    """
    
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
    
    async def loadX(self, x: int = 50, type_url='movie', type_file='movie', save_to_file : str = None, max_req_rate = 50):
        """Loads X number of movies, series, peoples or production companies

        Args:
            x (int, optional): Number to load. Defaults to 50.
            type_url (str, optional): AsyncLoader.movie for exemple (needs to be from AsyncLoader). Defaults to 'movie'.
            type_file (str, optional): DailyLoager.movie for exemple (needs to be from DailyLoader). Defaults to 'movie'.
            save_to_file (str, optional) : The file to save the data, if None save_to_file = type_file
            max_req_rate (int, optional): Maximum of requests loaded every seconds. Defaults to 50.
        """
        ids = []
        if save_to_file == None :
            save_to_file = type_file
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
            id_data = json.loads(file.read())

            for i in range(x) :
                if i >= x :
                    break
                ids.append(f'https://api.themoviedb.org/3/{type_url}/{id_data.pop(0)}?language=en-US')
        
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(id_data, indent=4))
        
        with open(os.path.join(Credentials.get_data(), f'{save_to_file}.json'), 'r', encoding='utf8') as file:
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

        with open(os.path.join(Credentials.get_data(), f'{save_to_file}.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(data, indent=4))
    
    def load_all(self, type_url: str, type_file: str, x: int= 50, max_req_rate : int =50, ask_user_to_stop : bool = True, nb_oc_per_file: int = 200000):
        """Load all the concepts such as movies, series, casting and production companies (ONLY)

        Args:
            type_url (str): The type of url (ex movie variable from AsyncLoader)
            type_file (str): The type of file (ex movie variable from DailyLoader IMPORTANT TO USE DAILYLOADER)
            x (int, optional): Number of requests to load at once. Defaults to 50.
            max_req_rate (int, optional): Maxmimum rate of requests per seconds. Defaults to 50.
            ask_user_to_stop (bool, optional): If true, each x loads the program will asks you if it can continue. Defaults to True.
            nb_oc_per_file (int, optional) : Sets the maximum number of occurences in a file, after it will create a new file
        """
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
            movie_len = len(json.loads(file.read()))
        
        number_saved = 0
        file_number = 0

        user_continue = ask_user_to_stop
        if user_continue :
            while user_continue and movie_len != 0 :
                
                to_save = str(type_file) + str(file_number)
                
                if not os.path.isfile(os.path.join(Credentials.get_data(), f'{to_save}.json')) :
                    with open(os.path.join(Credentials.get_data(), f'{to_save}.json'), 'w', encoding='utf8') as file :
                        file.write(json.dumps({}, indent=4))
                
                if movie_len < x :
                    asyncio.run(self.loadX(movie_len, type_url, type_file, to_save, max_req_rate))
                    user_continue = bool(int(input(f'{abs(x-movie_len)} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]')))
                    number_saved += movie_len
                else :
                    asyncio.run(self.loadX(x, type_url, type_file, to_save, max_req_rate))
                    user_continue = bool(int(input(f'{x} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]')))
                    number_saved += x
                
                
                with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
                    movie_len = len(json.loads(file.read()))
                if number_saved >= nb_oc_per_file :
                    file_number += 1
                    number_saved = 0

        else :
            while movie_len != 0 :
                
                to_save = str(type_file) + str(file_number)
                
                if not os.path.isfile(os.path.join(Credentials.get_data(), f'{to_save}.json')) :
                    with open(os.path.join(Credentials.get_data(), f'{to_save}.json'), 'w', encoding='utf8') as file :
                        file.write(json.dumps({}, indent=4))                
                
                if movie_len < x :
                    asyncio.run(self.loadX(movie_len, type_url, type_file, to_save, max_req_rate))
                    number_saved += movie_len
                else :
                    asyncio.run(self.loadX(x, type_url, type_file, to_save, max_req_rate))
                    number_saved += x
                
                with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
                    movie_len = len(json.loads(file.read()))
                if number_saved >= nb_oc_per_file :
                    file_number += 1
                    number_saved = 0

    
    async def loadGenres(self, type_url : str, max_req_rate : int =50) :
        """Load the genres of movies and series

        Args:
            type_url (str): AsyncLoader.movie or .series
            max_req_rate (int, optional): Maximum of requests per seconds. Defaults to 50.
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
    
    
    async def loadXCastingCredits(self, type_url: str, to_save : str = None, x: int = 50, max_req_rate: int = 50, id_start = 0) :
        """Loads all the castings where X actors appeared.

        Args:
            type_url (str): Type of casting (movie or series from AsyncLoader)
            to_save (str, optional) : Name of the file to save the data, if None to_save = type_url
            x (int, optional): Number of peoples loaded
            max_req_rate (int, optional): Maximum number of requests in one second. Defaults to 50.
            id_start (int, optional): The id to start at. Defaults to 0.
        """
        ids = []
        
        if to_save == None :
            to_save = type_url
        
        if not os.path.isfile(os.path.join(Credentials.get_data(), f'person_{type_url}_credits.json')):
            with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits.json'), 'w', encoding='utf8') as file:
                file.write(json.dumps({}, indent=4))
        with open(os.path.join(Credentials.get_data(), f'person.json'), 'r', encoding='utf8') as file :
            id_data = list(json.loads(file.read()).keys())[id_start:]

            for i in range(x) :
                if i > len(id_data)-1 :
                    break
                ids.append(f'https://api.themoviedb.org/3/person/{id_data[i]}/{type_url}_credits')
        
        with open(os.path.join(Credentials.get_data(), f'person_{to_save}_credits.json'), 'r', encoding='utf8') as file:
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
        
        with open(os.path.join(Credentials.get_data(), f'person_{to_save}_credits.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(data, indent=4))

    def loadAllCredits(self, type_url : str, x : int = 50, max_req_rate : int = 50, ask_user_to_stop : bool = True, nb_oc_per_file : int = 200000) :
        """Loads all the credits for movies or credits

        Args:
            type_url (str): AsyncLoader.movie or AsyncLoader.series
            x (int, optional): Number of credits loaded at once. Defaults to 50.
            max_req_rate (int, optional): Maximum of requests loaded at once. Defaults to 50.
            ask_user_to_stop (bool, optional): Every x credits loaded will ask the user to continue. Defaults to True.
            nb_oc_per_file (int, optional) : Number of occurences saved in one file, after number is saved a new file is created.
        """
        with open(os.path.join(Credentials.get_data(), f'person.json'), 'r', encoding='utf8') as file :
            movie_len = len(json.loads(file.read()))
        
        # Création d'un json temporaire pour accéder aux id des acteurs
        number_saved = 0
        file_number = 0

        last_id = 0
        user_continue = ask_user_to_stop
        if user_continue :
            while user_continue and last_id < movie_len-1:
                
                to_save = str(type_url) + str(file_number)
                
                if not os.path.isfile(os.path.join(Credentials.get_data(), f'person_{to_save}_credits.json')) :
                    with open(os.path.join(Credentials.get_data(), f'person_{to_save}_credits.json'), 'w', encoding='utf8') as file :
                        file.write(json.dumps({}, indent=4))
            
                print(last_id, movie_len)
                if movie_len < x :
                    asyncio.run(self.loadXCastingCredits(type_url, to_save, movie_len, max_req_rate, id_start=last_id))
                    last_id = movie_len-1
                    number_saved += movie_len
                else :
                    asyncio.run(self.loadXCastingCredits(type_url, to_save, x,max_req_rate, id_start=last_id))
                    last_id += x
                    number_saved += x
                user_continue = bool(int(input(f'{x} Crédits ont été ajoutés, voulez vous continuer ? [1/0]')))
                
                if number_saved >= nb_oc_per_file :
                    number_saved = 0
                    file_number += 1
                
        else :
            while movie_len != 0 :
                
                
                to_save = str(type_url) + str(file_number)
                
                if not os.path.isfile(os.path.join(Credentials.get_data(), f'person_{to_save}_credits.json')) :
                    with open(os.path.join(Credentials.get_data(), f'person_{to_save}_credits.json'), 'w', encoding='utf8') as file :
                        file.write(json.dumps({}, indent=4))
                        
                if movie_len < x :
                    asyncio.run(self.loadXCastingCredits(type_url, to_save, movie_len, max_req_rate, id_start=last_id))
                    last_id = movie_len-1
                else :
                    asyncio.run(self.loadXCastingCredits(type_url, to_save, x, max_req_rate, id_start= last_id))
                    last_id += x
                
                if number_saved >= nb_oc_per_file :
                    number_saved = 0
                    file_number += 1
    