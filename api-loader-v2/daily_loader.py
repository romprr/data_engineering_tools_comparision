import datetime
import wget
import os
import gzip
import json
from credentials import Credentials
from urllib.error import HTTPError

class DailyLoader():
    """A class that makes it possible to load from the DailyFiles of TMDB API.
    """
    def __init__(self) -> None:
        
        self.data = Credentials.get_data()
        self.download = Credentials.get_download()
        
        self.movie = 'movie'
        self.cast = 'person'
        self.production = 'production_company'
        self.series = 'tv_series'
        
    def loadDaily(self, file_name:str):
        """Load a file from the daily files

        Args:
            file_name (str): The name of the file targetted (DailyLoader.movie for the movies)
        """
    
        if not os.path.isfile(os.path.join(self.download, f'{file_name}_ids.json.gz')) :
            
            file_path = os.path.join(self.download, f'{file_name}_ids.json.gz')
            
            today = datetime.datetime.now()
            
            if datetime.datetime.utcnow().hour < 8 :
                yesterday = datetime.date.fromordinal(today.toordinal()-1)
                day = str(yesterday.day) if yesterday.day > 9 else f'0{yesterday.day}'
                month = str(yesterday.month) if yesterday.month > 9 else f'0{yesterday.month}'
                year = yesterday.year
            else :
                day = str(today.day) if today.day > 9 else f'0{today.day}'
                month = str(today.month) if today.month > 9 else f'0{today.month}'
                year = today.year
            
            url = f'http://files.tmdb.org/p/exports/{file_name}_ids_{month}_{day}_{year}.json.gz'
            
            wget.download(url, file_path)
            print('\ndownloaded')
        else:
            print('\nClearing download directory')
            for file_name in os.listdir(self.download) :
                os.remove(os.path.join(self.download, file_name))
            # restart loading file
            self.loadDaily(file_name)

    def unzipDaily(self, file_name:str):
        """Unzip the gzipped file from the daily files

        Args:
            file_name (str): The file name targetted (DailyLoader.movie for movies)
        """
        
        file_path_in = os.path.join(self.download, f'{file_name}_ids.json.gz')
        file_path_out = os.path.join(self.data, f'{file_name}_ids.json')
        
        if not os.path.isfile(file_path_out) :
            with gzip.open(file_path_in, 'rt', encoding='utf8') as file :
                with open(file_path_out, 'w', encoding='utf8') as file_w :
                    file_w.write(file.read())
            print('unzipped')
        else : 
            print('\nUpdating data file')
            os.remove(file_path_out)
            # restart unzip
            self.unzipDaily(file_name)
    
    def clearFiles(self, file_name : str):
        """Delete the downloaded files and non clean files from the daily files.

        Args:
            file_name (str): The file name targetted (DailyLoader.movie for movies)
        """
        os.remove(os.path.join(self.download, f'{file_name}_ids.json.gz'))
        os.remove(os.path.join(self.data, f'{file_name}_ids.json'))
    
    def getAllIds(self, file_name : str) :
        """Get all the ids from the files and load them in a txt file

        Args:
            file_name (str): The file name targetted (DailyLoader.movie for movies)
        """
        data = []
        
        if not os.path.isfile(os.path.join(self.data, f'{file_name}_clean_ids.txt')) :
            with open(os.path.join(self.data, f'{file_name}_clean_ids.txt'), 'w', encoding='utf8') as file_write :
                with open(os.path.join(self.data, f'{file_name}_ids.json'), 'r', encoding='utf8') as file_read:
                    for line in file_read :
                        file_write.write('%s\n' % json.loads(line)['id'])
            print('Data saved to txt')
        else :
            os.remove(os.path.join(self.data, f'{file_name}_clean_ids.txt'))
            self.getAllIds(file_name)
    
    def getAllIds_remake(self, file_name : str) :
        """Same as getAllIds but load the ids in a json file

        Args:
            file_name (str): The file name targetted (DailyLoader.movie for movies)
        """
        data = []
        
        if not os.path.isfile(os.path.join(self.data, f'{file_name}_clean_ids.json')) :
            with open(os.path.join(self.data, f'{file_name}_clean_ids.json'), 'w', encoding='utf8') as file_write :
                with open(os.path.join(self.data, f'{file_name}_ids.json'), 'r', encoding='utf8') as file_read:
                    for line in file_read :
                        data.append(json.loads(line)['id'])
                file_write.write(json.dumps(data, indent=2))
            print('Data saved to txt')
        else :
            os.remove(os.path.join(self.data, f'{file_name}_clean_ids.json'))
            self.getAllIds_remake(file_name)
    
    def createStructure(self):
        """Create all the json files needed
        """
        if not os.path.isdir(self.download) :
            os.mkdir(self.download)
        if not os.path.isdir(self.data) :
            os.mkdir(self.data)
        with open(os.path.join(self.data, f'{self.movie}.json'), 'w', encoding='utf8') as jsonfile:
            json.dump({}, jsonfile, indent=4)
        with open(os.path.join(self.data, f'{self.cast}.json'), 'w', encoding='utf8') as jsonfile: 
            json.dump({}, jsonfile, indent=4)
        with open(os.path.join(self.data, f'{self.production}.json'), 'w', encoding='utf8') as jsonfile: 
            json.dump({}, jsonfile, indent=4)
        with open(os.path.join(self.data, f'{self.series}.json'), 'w', encoding='utf8') as jsonfile: 
            json.dump({}, jsonfile, indent=4)
    
    def restart(self):
        """Recreate the structure in download and clean the files in data folder
        """
        self.createStructure()
        with open(os.path.join(Credentials.get_data(), f'{self.movie}_clean_ids.txt'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        with open(os.path.join(Credentials.get_data(), f'{self.production}_clean_ids.txt'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        with open(os.path.join(Credentials.get_data(), f'{self.cast}_clean_ids.txt'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        with open(os.path.join(Credentials.get_data(), f'{self.series}_clean_ids.txt'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        Credentials.unsetStarted()

    def restart_remake(self):
        """Same as restart but with only json files
        """
        self.createStructure()
        with open(os.path.join(Credentials.get_data(), f'{self.movie}_clean_ids.json'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        with open(os.path.join(Credentials.get_data(), f'{self.production}_clean_ids.json'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        with open(os.path.join(Credentials.get_data(), f'{self.cast}_clean_ids.json'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        with open(os.path.join(Credentials.get_data(), f'{self.series}_clean_ids.json'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        Credentials.unsetStarted()
                
    def load(self):
        """Complete method to load all the daily files needed
        """
        Credentials.has_env_and_has_key()
        if not Credentials.hasStartedKey() :
            self.createStructure()
            
            today = datetime.datetime.now()
            day = str(today.day) if today.day > 9 else f'0{today.day}'
            month = str(today.month) if today.month > 9 else f'0{today.month}'
            
            # Movies
            try :
                self.loadDaily(self.movie)
                self.unzipDaily(self.movie)
                self.getAllIds_remake(self.movie)
                self.clearFiles(self.movie)
            except HTTPError as err:
                url = f'http://files.tmdb.org/p/exports/{self.movie}_ids_{month}_{day}_{today.year}.json.gz'
                print(f'Erreur : {err.code} pour les films, il se peut que les Daily Export de TMDB ne soient pas encore exportés\n Lien : {url}')
            
            # Series
            
            try:
                self.loadDaily(self.series)
                self.unzipDaily(self.series)
                self.getAllIds_remake(self.series)
                self.clearFiles(self.series)
            except HTTPError as err:
                url = f'http://files.tmdb.org/p/exports/{self.series}_ids_{month}_{day}_{today.year}.json.gz'
                print(f'Erreur : {err.code} pour les séries, il se peut que les Daily Export de TMDB ne soient pas encore exportés\n Lien : {url}')
            
            try:
                self.loadDaily(self.cast)
                self.unzipDaily(self.cast)
                self.getAllIds_remake(self.cast)
                self.clearFiles(self.cast)
            except HTTPError as err:
                url = f'http://files.tmdb.org/p/exports/{self.cast}_ids_{month}_{day}_{today.year}.json.gz'
                print(f'Erreur : {err.code} pour les personnes, il se peut que les Daily Export de TMDB ne soient pas encore exportés\n Lien : {url}')
            
            try:
                self.loadDaily(self.production)
                self.unzipDaily(self.production)
                self.getAllIds_remake(self.production)
                self.clearFiles(self.production)
            except HTTPError as err:
                url = f'http://files.tmdb.org/p/exports/{self.production}_ids_{month}_{day}_{today.year}.json.gz'
                print(f'Erreur : {err.code} pour les entreprises de production, il se peut que les Daily Export de TMDB ne soient pas encore exportés\n Lien : {url}')
                
            
            Credentials.setStarted()
        else :
            choice = input('The status of the data has already been loaded, do you want to restart all ? [y/any]')
            if choice == 'y':
                self.restart_remake()
                self.load()