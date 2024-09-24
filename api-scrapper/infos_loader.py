import os
from dotenv import load_dotenv

class Credentials() :
    def get_user() :
        load_dotenv(override=True)
        return os.getenv('API_USER')

    def get_key() :
        load_dotenv(override=True)
        return os.getenv('API_KEY')
    
    def get_data() :
        load_dotenv(override=True)
        return os.getenv('DATA')