from infos_loader import Credentials
from api_loader import DailyLoader
from api_movies import MovieAPI
import os

# d = DailyLoader()
# d.load()
m = MovieAPI()
movie, cast, genre, production = m.loadFullMovieData(2)
print(genre)
# m.saveDataToJson(movie, genre, cast, production)