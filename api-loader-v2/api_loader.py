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

    async def fetch_and_save(self, url, filename, data_type, semaphore, list_to_save = []):
        async with semaphore :
            async with aiohttp.ClientSession(headers=self.headers) as session:
                async with session.get(url) as response :
                    if response.status == 200 :
                        new_data = await response.json()

                        list_to_save[new_data.pop('id')] = new_data
                    else:
                        print(f"Échec de la requête : {response.status}")
                    

    