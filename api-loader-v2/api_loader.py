from daily_loader import DailyLoader
from credentials import Credentials
import requests
import json
import os
import aiohttp
import aiofiles
import asyncio

class ApiLoader() :
    """Class with the methods to make the requests.
    """
    def __init__(self) -> None:
        self.MAX_THREADS = 4
        
        self.headers = {
                "accept": "application/json",
                "Authorization": f'Bearer {Credentials.get_key()}'
        }

    def transform_to_url(self, id : int, data_type = 'movie_id') -> dict :
        return f'https://api.themoviedb.org/3/movie/{id}{data_type}?language=en-US'

    async def fetch_and_save(self, url: str, semaphore, session,list_to_save:list|dict = {}, isGenre : bool = False, isCredits : bool = False, personCreditId : int = None, retries= 3):
        """Function to fetch data from the API and save it inside the list_to_save.

        Args:
            url (str): url of the api to request.
            semaphore (_type_): Semaphore class from asyncio 
            list_to_save (list | dict, optional): The dictionnary or list to save the data to. Defaults to [].
            isGenre (bool, optional): If the data to load is from the genre concept. Defaults to False.
            isCredits (bool, optional): If the data to load is from the credits concept. Defaults to False.
            personCreditId (int, optional): If data is from Credit concept, the id of the person targetted. Defaults to None.
        """
        async with semaphore :
            async with aiohttp.ClientSession(headers= self.headers) as session:
                for attempt in range(retries) :
                    async with session.get(url) as response :
                        if response.status == 200 :
                            new_data = await response.json()
                            if isGenre :
                                genre_dict = {}
                                for genre in new_data['genres'] :
                                    genre_dict[str(genre.pop('id'))] = genre['name']
                                    return genre_dict
                            elif isCredits :
                                credit_dict = {}
                                credit_dict[str(personCreditId)] = new_data['cast']
                                return credit_dict
                            else :
                                save_dict = {}
                                save_dict[str(new_data.pop('id'))] = new_data
                                return save_dict
                        else:
                            last_status = response.status
                            print(f'Error {last_status} occured : Retrying... ({attempt + 1}/{retries})')
                            await asyncio.sleep(1)
                Credentials.env_error(str(last_status)) # Iterates number of errors
                return {}
                    

    