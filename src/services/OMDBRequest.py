import requests
class OMDBRequest:

    @staticmethod
    def resquestFilm(title:str, url:str) -> dict | None :        
        try:
            response = requests.get(f'{url}&t={title}')
            return response.json()
        except Exception as e:
            print(f"Error on request: {e}" )
            return None




