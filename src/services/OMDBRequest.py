import requests
from xmlrpc.client import ResponseError

class OMDBRequest:

    @staticmethod
    def resquestFilm(title:str, url:str) -> dict | None :        
        try:
            response = requests.get(f'{url}&t={title}')
            return response.json()
        except ResponseError as e:
            print(f"Error on request: {e}" )
            return None




