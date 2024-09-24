from infos_loader import Credentials
from api_loader import DailyLoader
from api_movies import MovieAPI
import os

# d = DailyLoader()
# d.load()
m = MovieAPI()
cast = m.getMovieCast(2) # Problem

print(cast)