from daily_loader import DailyLoader
from credentials import Credentials
import requests
import json
import os
import aiohttp
import aiofiles

class ApiLoader() :
    def __init__(self) -> None:
        self.MAX_THREADS = 4
        
        self.headers = {
                "accept": "application/json",
                "Authorization": f'Bearer {Credentials.get_key()}'
        }

    def transform_to_url(self, id : int, data_type = 'movie_id') -> dict :
        return f'https://api.themoviedb.org/3/movie/{id}{data_type}?language=en-US'

    async def fetch_and_save(self, url, semaphore, list_to_save = [], isGenre : bool = False, isCredits : bool = False, personCreditId : int = None):
        async with semaphore :
            async with aiohttp.ClientSession(headers=self.headers) as session:
                async with session.get(url) as response :
                    if response.status == 200 :
                        new_data = await response.json()
                        if isGenre :
                            for genre in new_data['genres'] :
                                list_to_save[genre.pop('id')] = genre['name']
                        elif isCredits :
                            list_to_save[str(personCreditId)] = new_data['cast']
                        else :
                            list_to_save[new_data.pop('id')] = new_data
                    else:
                        print(f"Échec de la requête : {response.status}")
                    

    