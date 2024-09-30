import os
from dotenv import load_dotenv, set_key

class Credentials() :
    def has_env_and_has_key():
        if not os.path.isfile('.env') or not load_dotenv(override=True) :
            raise ValueError('Merci de renomer .env.make en .env et d''ajouter votre clef d''api dans API_KEY')
        if load_dotenv(override=True) and os.getenv('API_KEY') in [None, ''] :
            raise ValueError('Merci de mettre votre clef d''api dans API_KEY')
        return True
    def get_user() :
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('API_USER')

    def get_key() :
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('API_KEY')
    
    def get_data() :
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('DATA')
    
    def get_download() :
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('DOWNLOAD')
    
    def setStarted():
        load_dotenv(override=True)
        set_key('.env', 'STARTED', 'YES')
    
    def unsetStarted():
        load_dotenv(override=True)
        set_key('.env', 'STARTED', 'RESTART')
    
    def hasStartedKey():
        load_dotenv(override=True)
        return os.getenv('STARTED') == 'YES'