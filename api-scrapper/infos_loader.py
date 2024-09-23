import os
from dotenv import load_dotenv

class Credentials() :
    def __init__(self) -> None:
        load_dotenv()
    def get_user() :
        return os.getenv('API_USER')

    def get_key() :
        return os.getenv('API_KEY')