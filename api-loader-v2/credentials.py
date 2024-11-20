import json
import os
import re
from dotenv import load_dotenv, set_key

class Credentials() :
    """A class to use the .env file
    """
    def has_env_and_has_key() -> bool:
        """Verify if the .env file has an API_KEY

        Raises:
            ValueError: No .env file existing or impossible to load it
            ValueError: No API_KEY saved in .env file

        Returns:
            bool: True if the .env has API_KEY saved
        """
        if not os.path.isfile('.env') or not load_dotenv(override=True) :
            raise ValueError('Merci de renomer .env.make en .env et d''ajouter votre clef d''api dans API_KEY')
        if load_dotenv(override=True) and os.getenv('API_KEY') in [None, ''] :
            raise ValueError('Merci de mettre votre clef d''api dans API_KEY')
        return True

    def get_key() -> str :
        """Get the API_KEY

        Returns:
            str: Value of the API key
        """
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('API_KEY')
    
    def get_data() -> str :
        """Get the name of the data folder

        Returns:
            str: "data"
        """
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('DATA')
    
    def get_download() -> str :
        """Get the name of the download folder

        Returns:
            str: "download"
        """
        Credentials.has_env_and_has_key()
        load_dotenv(override=True)
        return os.getenv('DOWNLOAD')
    
    def setStarted():
        """Set STARTED to YES in .env file
        """
        load_dotenv(override=True)
        set_key('.env', 'STARTED', 'YES')
    
    def unsetStarted():
        """Set STARTED to 'RESTART' in .env file
        """
        load_dotenv(override=True)
        set_key('.env', 'STARTED', 'RESTART')
    
    def hasStartedKey() -> bool:
        """Verify if the STARTED value in .env is set to 'YES'

        Returns:
            bool: True if STARTED=YES, else False.
        """
        load_dotenv(override=True)
        return os.getenv('STARTED') == 'YES'
    
    def get_env_value(value_name : str) :
        """Get a value by its key name

        Args:
            value_name (str): Name of the key

        Returns:
            str : The value stored in the .env file
        """
        load_dotenv(override=True)
        return os.getenv(value_name.upper())
    
    def set_env_value(value_name : str, value) :
        """Helps setting a value in the env file

        Args:
            value_name (str): The name of the key related to the value
            value (any): The value, must be able to transform to str
        """
        load_dotenv(override=True)
        set_key('.env', value_name.upper(), str(value))
    
    def save_one_error(error_code) :
        load_dotenv(override=True)
        set_key('.env', error_code, str(1))
    
    def add_iteration_error(error_code) :
        load_dotenv(override=True)
        set_key('.env', error_code, str(int(Credentials.get_env_value(error_code)) + 1))
    
    def env_error(error_code) :
        if os.getenv(error_code) != None :
            Credentials.add_iteration_error(error_code)
        else :
            Credentials.save_one_error(error_code)
    
    def save_file_number(file_name : str) :
        load_dotenv(override=True)
        KEY = f'{file_name.upper()}_FILE_NB'
        if os.getenv(f'{file_name.upper()}_FILE_NB') != None :
            set_key('.env', KEY, str(int(Credentials.get_env_value(KEY)) + 1))
        else :
            set_key('.env', KEY, str(0))
        return Credentials.get_env_value(KEY)

    def find_files_with_regex(data_type : str) :
        files = os.listdir(Credentials.get_data())
        cleaned_files = []
        
        for one_file in files :
            if re.match(rf'{data_type}\d+\.json', one_file) :
                cleaned_files.append(os.path.join(Credentials.get_data(), one_file))
        return cleaned_files
    
    def has_key(key_name : str) :
        load_dotenv(override=True)
        return os.getenv(key_name) != None