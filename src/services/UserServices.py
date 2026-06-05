import os
from src.models.Movie import Movie                 
from src.services.JsonServices import JsonServices 
from src.services.OMDBRequest import OMDBRequest   

class UserServices:

    

        

    @staticmethod
    def register_film(tittle: str, quantidade: int ,url:str) -> dict | None:

        #tratamento caso tenha espaço 
        tittle = tittle.replace(" ", "+").lower()
        


        api_data = OMDBRequest.resquestFilm(tittle, url)
        
        if not api_data or api_data.get("Response") == 'False':
            print("Erro: Falha ao encontrar o filme.")
            return None
       
        try:
            # Pega o valor bruto (ex: '2022–' ou '2022-2024')
            ano_bruto = api_data.get('Year', '0')
            
            # Pega apenas os 4 primeiros caracteres ('2022')
            ano_str = ano_bruto[:4] 
            
            # Converte para int apenas se for número, senão vira 0
            ano_int = int(ano_str) if ano_str.isdigit() else 0      

            map_data = {
                'title': api_data.get('Title'),
                'years': ano_int,
                'rated': api_data.get('Rated'),
                'released': api_data.get('Released'),
                'runtime': api_data.get('Runtime'),
                'genre': api_data.get('Genre'),
            }

            validate_movie = Movie(**map_data)

            stock_path = os.path.join('src', 'DB', 'Stock.json')
            stock_data = JsonServices.open_json_file(stock_path)

            if stock_data is None:
                stock_data = []

            new_movie = validate_movie.model_dump()
            
            new_movie['quantity'] = quantidade

            if new_movie in stock_data:
                print("Filme já cadastrado")
                return None
            

            stock_data.append(new_movie)
            
            JsonServices.save_json_file(stock_path, stock_data)

            return new_movie
            
        except Exception as e:
            print("Erro ao processar os dados do filme:", e)
            return 
    



