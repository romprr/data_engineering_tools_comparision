import datetime
import wget
import os
import gzip
import json
from infos_loader import Credentials

class DailyLoader():
    def __init__(self) -> None:
        
        self.data = Credentials.get_data()
        self.download = Credentials.get_download()
        self.path_in = os.path.join(Credentials.get_download(), 'movies_ids.json.gz')
        self.path_out = os.path.join(Credentials.get_data(), 'movies_ids.json')
        
    def loadDailyMoviesID(self):
    
        if os.listdir(self.download) == [] :
            today = datetime.datetime.now()
            day = str(today.day) if today.day > 9 else f'0{today.day}'
            month = str(today.month) if today.month > 9 else f'0{today.month}'
            url = f'http://files.tmdb.org/p/exports/movie_ids_{month}_{day}_{today.year}.json.gz'
            
            wget.download(url, self.path_in)
            print('\ndownloaded')
        else:
            print('\nClearing download directory')
            for filename in os.listdir(self.download) :
                os.remove(os.path.join(self.download, filename))
            # restart loading file
            self.loadDailyMoviesID()

    def unzipDailyMoviesID(self):
        
        if not os.path.isfile(self.path_out) :
            with gzip.open(self.path_in, 'rt', encoding='utf8') as file :
                with open(self.path_out, 'w', encoding='utf8') as file_w :
                    file_w.write(file.read())
            print('unzipped')
        else : 
            print('\nUpdating data file')
            os.remove(os.path.join(self.data, 'movies_ids.json'))
            # restart unzip
            self.unzipDailyMoviesID()
    
    def clearFiles(self):
        os.remove(self.path_in)
        os.remove(self.path_out)
    
    def getAllMoviesIds(self) :
        data = []
        
        if not os.path.isfile(os.path.join(self.data, 'clean_ids.txt')) :
            with open(os.path.join(self.data, 'clean_ids.txt'), 'w', encoding='utf8') as file_write :
                with open(self.path_out, 'r', encoding='utf8') as file_read:
                    for line in file_read :
                        file_write.write('%s\n' % json.loads(line)['id'])
            print('Data saved to txt')
        else :
            os.remove(os.path.join(self.data, 'clean_ids.txt'))
            self.getAllMoviesIds()
    
    def createStructure(self):
        if not os.path.isdir(self.download) :
            os.mkdir(self.download)
        if not os.path.isdir(self.data) :
            os.mkdir(self.data)
        with open(os.path.join(self.data, 'movies.json'), 'w', encoding='utf8') as jsonfile:
            json.dump({}, jsonfile, indent=4)
        with open(os.path.join(self.data, 'genres.json'), 'w', encoding='utf8') as jsonfile:
            json.dump({}, jsonfile, indent=4)
        with open(os.path.join(self.data, 'cast.json'), 'w', encoding='utf8') as jsonfile: 
            json.dump({}, jsonfile, indent=4)
        with open(os.path.join(self.data, 'productions.json'), 'w', encoding='utf8') as jsonfile: 
            json.dump({}, jsonfile, indent=4)
    
    def restart(self):
        self.createStructure()
        with open(os.path.join(Credentials.get_data(), 'clean_ids.txt'), 'w', encoding='utf8') as clean_file:
            clean_file.write('')
        Credentials.unsetStarted()
                
    def load(self):
        Credentials.has_env_and_has_key()
        if not Credentials.hasStartedKey() :
            self.createStructure()
            self.loadDailyMoviesID()
            self.unzipDailyMoviesID()
            self.getAllMoviesIds()
            self.clearFiles()
            Credentials.setStarted()
        else :
            choice = input('The status of the data has already been loaded, do you want to restart all ? [y/any]')
            if choice == 'y':
                self.restart()
                self.load()