from infos_loader import Credentials
from api_loader import DailyLoader
from api_movies import MovieAPI
import os

d = DailyLoader()
d.load()
m = MovieAPI()

# COMMENT IF YOU WANT TO LOAD ALL
m.loadMultiple(20)

# IF YOU WANT TO LOAD EVEYTHING UNCOMMENT THE LINE UNDER THIS ONE 
# m.loadAll()
