import datetime
import wget
import os
import gzip
import json
import dotenv

class DailyLoader():
    def __init__(self) -> None:
        dotenv.load_dotenv()
        
        self.data = os.getenv('DATA')
        self.download = os.getenv('DOWNLOAD')
        self.path_in = os.path.join(os.getenv('DOWNLOAD'), 'movies_ids.json.gz')
        self.path_out = os.path.join(os.getenv('DATA'), 'movies_ids.json')
        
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
            with gzip.open(self.path_in, 'rb') as file :
                with open(self.path_out, 'wb') as file_w :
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
            with open(os.path.join(self.data, 'clean_ids.txt'), 'w') as file_write :
                with open(self.path_out, 'r') as file_read:
                    for line in file_read :
                        file_write.write('%s\n' % json.loads(line)['id'])
            print('Data saved to txt')
        else :
            os.remove(os.path.join(self.data, 'clean_ids.txt'))
            self.getAllMoviesIds()
    
    def load(self):
        self.loadDailyMoviesID()
        self.unzipDailyMoviesID()
        self.getAllMoviesIds()
        self.clearFiles()