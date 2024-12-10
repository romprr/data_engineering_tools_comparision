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
    
    def fusio_dict(self, dict_o, dict_n) :
        for d in dict_n :
            dict_o.update(d)
        
    
    async def loadX(self, x: int = 50, type_url='movie', type_file='movie', save_to_file : str = None, max_req_rate = 50, asks_user_to_stop = True, nb_oc_per_file : int = 50000):
        """Loads X number of movies, series, peoples or production companies

        Args:
            x (int, optional): Number to load. Defaults to 50.
            type_url (str, optional): AsyncLoader.movie for exemple (needs to be from AsyncLoader). Defaults to 'movie'.
            type_file (str, optional): DailyLoager.movie for exemple (needs to be from DailyLoader). Defaults to 'movie'.
            save_to_file (str, optional) : The file to save the data, if None save_to_file = type_file
            max_req_rate (int, optional): Maximum of requests loaded every seconds. Defaults to 50.
        """
        file_number = Credentials.save_file_number(type_file)
        number_saved = 0
        
        
        
        if save_to_file == None :
            save_to_file = type_file
        
        with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
                iterations = len(json.loads(file.read()))
            
        semaphore = asyncio.Semaphore(max_req_rate)

        for i in range(0, iterations, x):
            
            if not os.path.isfile(os.path.join(Credentials.get_data(), f'{save_to_file}{file_number}.json')) :
                with open(os.path.join(Credentials.get_data(), f'{save_to_file}{file_number}.json'), 'w', encoding='utf8') as file :
                    file.write(json.dumps({}, indent=4))
                            
            with open(os.path.join(Credentials.get_data(), f'{save_to_file}{file_number}.json'), 'r', encoding='utf8') as file:
                data = json.loads(file.read())
                
            with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'r', encoding='utf8') as file :
                id_data = json.loads(file.read())
            
            if len(id_data) - i+1 < x :
                group_url = id_data.copy()
                tasks = [self.api.fetch_and_save(f'https://api.themoviedb.org/3/{type_url}/{id_data.pop(0)}?language=en-US', semaphore, data) for url in group_url]
                # tasks = [self.api.fetch_and_save(f'https://api.themoviedb.org/3/{type_url}/{id_data.pop(0)}?language=en-US', semaphore, data) for url in group_url]
                results = await asyncio.gather(*tasks)

            else :
                group_url = id_data[0:x]
                tasks = [self.api.fetch_and_save(f'https://api.themoviedb.org/3/{type_url}/{id_data.pop(0)}?language=en-US', semaphore, data) for url in group_url]
                results = await asyncio.gather(*tasks)
                
            self.fusio_dict(data, results)

            with open(os.path.join(Credentials.get_data(), f'{save_to_file}{file_number}.json'), 'w', encoding='utf8') as file:
                file.write(json.dumps(data, indent=4))
            number_saved += x
            # Upgrade the number in the file name
            if number_saved >= nb_oc_per_file :
                file_number = Credentials.save_file_number(type_file)
                number_saved = 0
                if not os.path.isfile(os.path.join(Credentials.get_data(), f'{save_to_file}{file_number}.json')) :
                    with open(os.path.join(Credentials.get_data(), f'{save_to_file}{file_number}.json'), 'w', encoding='utf8') as file :
                        file.write(json.dumps({}, indent=4))
            if asks_user_to_stop :
                entry = int(input(f'{abs(x)} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]'))
                if entry == 0 :
                    with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'w', encoding='utf8') as file:
                        file.write(json.dumps(id_data, indent=4))
                    return
            with open(os.path.join(Credentials.get_data(), f'{type_file}_clean_ids.json'), 'w', encoding='utf8') as file:
                file.write(json.dumps(id_data, indent=4))
            await asyncio.sleep(1)
            
            if len(id_data) == 0 :
                break
                
    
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
        asyncio.run(self.loadX(x, type_url, type_file, max_req_rate=max_req_rate, asks_user_to_stop=ask_user_to_stop, nb_oc_per_file=nb_oc_per_file))

    
    async def loadGenres(self, type_url : str, max_req_rate : int =50) :
        """Load the genres of movies and series

        Args:
            type_url (str): AsyncLoader.movie or .series
            max_req_rate (int, optional): Maximum of requests per seconds. Defaults to 50.
        """        
            
        semaphore = asyncio.Semaphore(max_req_rate)
        url = f'https://api.themoviedb.org/3/genre/{type_url}/list'
        data = {}
        
        tasks = [self.api.fetch_and_save(url, semaphore , data, isGenre=True)]
        
        results = await asyncio.gather(*tasks)

        with open(os.path.join(Credentials.get_data(), f'{type_url}_genres.json'), 'w', encoding='utf8') as file:
            file.write(json.dumps(results, indent=4))
    
    def loadAllGenres(self, max_req_rate: int =50) :
        for type_url in [self.series, self.movie] :
            asyncio.run(self.loadGenres(type_url, max_req_rate))
    
    def init_credits_ids(self, type_url : str) :
        files_to_loop = Credentials.find_files_with_regex(type_url)

        
        id_file_path = os.path.join(Credentials.get_data(), str.upper(f'tmp_ids_{type_url}')+'.json')
        # Init a temporary id file with all ids of targeted type (movie or series) if it does not already exists
        if os.path.isfile(id_file_path) :
            with open(id_file_path, 'r') as file :
                ids = json.loads(file.read())
        else :
            # loop through all files and build
            ids = []
            for type_file in files_to_loop :
                with open(type_file, 'r') as file :
                    loaded = json.loads(file.read())
                    ids.extend(list(loaded.keys()))
            
            # Save all the ids to loop through
            with open(id_file_path, 'w', encoding='utf8') as file :
                file.write(json.dumps(ids))
        return ids
    
    def get_credit_ids_path(self, type_url : str) :
        return os.path.join(Credentials.get_data(), str.upper(f'tmp_ids_{type_url}')+'.json')
    
    async def loadXCastingCreditsV2PROMAX(self, type_url : str, to_save:str = None, x : int = 50, max_req_rate: int = 50, ask_user_to_stop : bool = True, nb_oc_per_file : int = 50_000) :
        """Loads all the castings where X actors appeared

        Args:
            type_url (str): Type of casting (movie or series from AsyncLoader)
            to_save (str, optional) : Name of the file to save the data, if None to_save = type_url
            x (int, optional): Number of peoples loaded
            max_req_rate (int, optional): Maximum number of requests in one second. Defaults to 50_000.
        """
        
        # Init the value of instances saved
        number_saved = 0
        
        to_save = type_url if to_save == None else to_save
        
        # Gets the last number of saved (to restart)
        file_number = int(Credentials.save_file_number(f'casting_{to_save}'))
        
        # Init semaphore
        semaphore = asyncio.Semaphore(max_req_rate)
        
        # gets all ids from tmp file 
        ids = self.init_credits_ids(to_save)
        iterations = len(ids)
        
        for i in range(0, iterations, x) :
            # Create credits file
            file_to_save = os.path.join(Credentials.get_data(), f'credits_{to_save}_{file_number}.json')
            if not os.path.isfile(file_to_save) :
                with open(file_to_save, 'w', encoding='utf8') as file :
                    file.write(json.dumps({}, indent=4))
            
            with open(file_to_save, 'r', encoding='utf8') as file :
                data = json.loads(file.read())
            
            if len(ids) - i+1 < x : 
                group_url = ids.copy()
                tasks = [self.api.fetch_and_save(f'https://api.themoviedb.org/3/{type_url}/{ids.pop(0)}/credits?language=en-US', semaphore, data) for url in group_url]
                results = await asyncio.gather(*tasks)
            else :
                group_url = ids[0:x]
                tasks = [self.api.fetch_and_save(f'https://api.themoviedb.org/3/{type_url}/{ids.pop(0)}/credits?language=en-US', semaphore, data) for url in group_url]
                results = await asyncio.gather(*tasks)
            
            self.fusio_dict(data, results)
            
            with open(file_to_save, 'w', encoding='utf8') as file:
                file.write(json.dumps(data, indent=4))
            number_saved += x
            
            #  Upgrade the number in the file name env value
            
            if number_saved >= nb_oc_per_file :
                file_number = int(Credentials.save_file_number(f'casting_{to_save}'))
                number_saved = 0
                if not os.path.isfile(file_to_save) :
                    with open(file_to_save, 'w', encoding='utf8') as file :
                        file.write(json.dumps({}, indent=4))

            # Start ask if ask_user_to_stop is true
            if ask_user_to_stop :
                entry = int(input(f'{abs(x)} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]'))
                if entry == 0 :
                    with open(self.get_credit_ids_path(to_save), 'w', encoding='utf8') as file:
                        file.write(json.dumps(ids, indent=4))
                    return
            with open(self.get_credit_ids_path(to_save), 'w', encoding='utf8') as file:
                file.write(json.dumps(ids, indent=4))
            await asyncio.sleep(1)

            if len(ids) == 0 :
                break
  
    async def loadXCastingCredits(self, type_url: str, to_save: str = None, x: int = 50, max_req_rate: int = 50, askuser_to_stop : bool = True, nb_oc_per_file : int = 50000) :
        """Loads all the castings where X actors appeared.

        Args:
            type_url (str): Type of casting (movie or series from AsyncLoader)
            to_save (str, optional) : Name of the file to save the data, if None to_save = type_url
            x (int, optional): Number of peoples loaded
            max_req_rate (int, optional): Maximum number of requests in one second. Defaults to 50.
        """
        number_save = 0
        file_number = Credentials.save_file_number(f'casting_{type_url}')

        to_save = type_url if to_save == None else to_save
            
        env_val = int(Credentials.get_env_value(f'{type_url}_credits')) if Credentials.get_env_value(f'{type_url}_credits') != None else 0       
            
        semaphore = asyncio.Semaphore(max_req_rate)
        
        with open(os.path.join(Credentials.get_data(), f'person{file_number}.json'), 'r', encoding='utf8') as file :
            iterations = len(list(json.loads(file.read()).keys())[env_val:])
        
        for i in range(0, iterations, x) :     
            
            if not os.path.isfile(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json')) :
                with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json'), 'w', encoding='utf8') as file :
                    file.write(json.dumps({}, indent=4))
                    
            if iterations - i+1 < x :
                # Get the ids      
                with open(os.path.join(Credentials.get_data(), f'person{file_number}.json'), 'r', encoding='utf8') as file :
                    id_data = list(json.loads(file.read()).keys())[env_val:]
                
                group = id_data[i:iterations-1]
                for ind in group :
                    person_id = group[ind]
                    if ind > 0 and i % max_req_rate == 0 :
                        await asyncio.sleep(1)
                        tasks.append(self.api.fetch_and_save(f'https://api.themoviedb.org/3/person/{person_id}/{type_url}_credits', semaphore, isCredits=True, personCreditId=person_id))
                    else :
                        tasks.append(self.api.fetch_and_save(f'https://api.themoviedb.org/3/person/{person_id}/{type_url}_credits', semaphore, isCredits=True, personCreditId=person_id))
                        
                
                with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json'), 'r', encoding='utf8') as file:
                    data = json.loads(file.read())
                    
                results = await asyncio.gather(*tasks)
                
                self.fusio_dict(data, results)
            
                with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json'), 'w', encoding='utf8') as file:
                    file.write(json.dumps(data, indent=4))
                
                # Enregistrement du dernier index enregesitré
                Credentials.set_env_value(f'{type_url}_credits', iterations)
                
                break
            else :
                # Get the ids      
                with open(os.path.join(Credentials.get_data(), f'person{file_number}.json'), 'r', encoding='utf8') as file :
                    id_data = list(json.loads(file.read()).keys())[env_val:]
                tasks = []
                
                for ind in group :
                    person_id = group[ind]
                    if ind > 0 and i % max_req_rate == 0 :
                        await asyncio.sleep(1)
                        tasks.append(self.api.fetch_and_save(f'https://api.themoviedb.org/3/person/{person_id}/{type_url}_credits', semaphore, isCredits=True, personCreditId=person_id))
                    else :
                        tasks.append(self.api.fetch_and_save(f'https://api.themoviedb.org/3/person/{person_id}/{type_url}_credits', semaphore, isCredits=True, personCreditId=person_id))
                
                results = await asyncio.gather(*tasks)
                
                with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json'), 'r', encoding='utf8') as file:
                    data = json.loads(file.read())
                    
                
                self.fusio_dict(data, results)
            
                with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json'), 'w', encoding='utf8') as file:
                    file.write(json.dumps(data, indent=4))
                
                # Enregistrement du dernier index enregesitré
                Credentials.set_env_value(f'{type_url}_credits', env_val+x)
                
                number_save += x
                if number_save >= nb_oc_per_file :
                    file_number = Credentials.save_file_number(f'casting_{type_url}')
                    number_save = 0
                    if not os.path.isfile(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json')) :
                        with open(os.path.join(Credentials.get_data(), f'person_{type_url}_credits{file_number}.json'), 'w', encoding='utf8') as file :
                            file.write(json.dumps({}, indent=4))
            env_val = int(Credentials.get_env_value(f'{type_url}_credits')) if Credentials.get_env_value(f'{type_url}_credits') != None else 0
            
            if askuser_to_stop :
                entry = int(input(f'{abs(x)} {str.capitalize(type_url)} ont été ajoutés, voulez vous continuer ? [1/0]'))
                if entry == 0 :
                    return
            
        
        

    def loadAllCredits(self, type_url : str, to_save : str = None, x : int = 50, max_req_rate : int = 50, ask_user_to_stop : bool = True, nb_oc_per_file : int = 200000) :
        """Loads all the credits for movies or credits

        Args:
            type_url (str): AsyncLoader.movie or AsyncLoader.series
            x (int, optional): Number of credits loaded at once. Defaults to 50.
            max_req_rate (int, optional): Maximum of requests loaded at once. Defaults to 50.
            ask_user_to_stop (bool, optional): Every x credits loaded will ask the user to continue. Defaults to True.
            nb_oc_per_file (int, optional) : Number of occurences saved in one file, after number is saved a new file is created.
        """
        asyncio.run(self.loadXCastingCreditsV2PROMAX(type_url, to_save=to_save, x=x, max_req_rate=max_req_rate, ask_user_to_stop=ask_user_to_stop, nb_oc_per_file=nb_oc_per_file))
    
    
    def merge_files(self, type_url : str) :
        
        files_to_loop = Credentials.find_files_with_regex(type_url)

        
        id_file_path = os.path.join(Credentials.get_data(), str.upper(f'FULL_{type_url}')+'.json')
        # Init a temporary id file with all ids of targeted type (movie or series) if it does not already exists
        if os.path.isfile(id_file_path) :
            with open(id_file_path, 'r') as file :
                ids = json.loads(file.read())
        else :
            # loop through all files and build
            ids = {}
            for type_file in files_to_loop :
                with open(type_file, 'r') as file :
                    loaded = json.loads(file.read())
                    ids = ids | loaded
            
            # Save all the ids to loop through
            with open(id_file_path, 'w', encoding='utf8') as file :
                file.write(json.dumps(ids))
        return ids

    def merge_in_multiple_files(self, type_url : str) :
        
        files_to_loop = Credentials.find_files_with_regex(type_url)

        for i in [1, 2] :
            # loop through all files and build
            id_file_path = os.path.join(Credentials.get_data(), str.upper(f'FULL_{type_url}{i}')+'.json')
            ids = {}
            liste = files_to_loop[0:len(files_to_loop)//2] if i == 1 else files_to_loop[len(files_to_loop)//2:]
            for type_file in liste :
                with open(type_file, 'r') as file :
                    loaded = json.loads(file.read())
                    ids = ids | loaded
            
            # Save all the ids to loop through
            with open(id_file_path, 'w', encoding='utf8') as file :
                file.write(json.dumps(ids))
        return ids