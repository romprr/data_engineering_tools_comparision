import os
from dotenv import load_dotenv

def get_user() :
    load_dotenv()
    return os.getenv('API_USER')

def get_key() :
    load_dotenv()
    return os.getenv('API_KEY')