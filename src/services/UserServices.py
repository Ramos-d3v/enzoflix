import os, datetime
from src.utils.DataValidator import DataValidator
from src.models.Movie import Movie                 
from src.services.JsonServices import JsonServices 
from src.services.OMDBRequest import OMDBRequest
from src.utils.ForceInput import ForceInput

class UserServices:

    @staticmethod
    def register_film(tittle: str, quantidade: int, valor: float ,url:str) -> dict | None:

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
            new_movie['valor'] = valor

            if new_movie in stock_data:
                print("Filme já cadastrado")
                return None
            

            stock_data.append(new_movie)
            
            JsonServices.save_json_file(stock_path, stock_data)

            return new_movie
            
        except Exception as e:
            print("Erro ao processar os dados do filme:", e)
            return 
    
    @staticmethod
    def register_movie_sell(id_movie: int, quantity: int) -> None:
        stock_path = os.path.join('src', 'DB', 'Stock.json')
        sells_path = os.path.join('src', 'DB', 'Sells.json')


        stock_data = JsonServices.open_json_file(stock_path)
        sells_data = JsonServices.open_json_file(sells_path)


        # verificações de estoque!
        if stock_data is None or stock_data == []:
            print("Estoque vazio cadastre um filme antes")
            return None
        
        if not DataValidator.verify_id(id_movie, stock_data):
            return None
        

        quantity_stock = stock_data[id_movie - 1]['quantity']
        
        if quantity_stock == 0:
            print("Estoque vazio")
            return None
        
        if quantity_stock < quantity:
            print(f"Quantidade em estoque insuficiente restam apenas: {quantity_stock}")
            return None
        
        # Verificação se o colchetes das vendas estão no arquivo.
        if sells_data is None:
            sells_data = []
        

        map_data = {
            'id_movie': id_movie,
            'quantity': quantity,
            'valor': stock_data[id_movie - 1]['valor'] * quantity,
            'date ' : datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        }
        

        #atualiza a quantidade do estoque e salva corrigido.
        quantity_stock = quantity_stock - quantity
        stock_data[id_movie - 1]['quantity'] = quantity_stock
        
        JsonServices.save_json_file(stock_path, stock_data)
        
        sells_data.append(map_data)
        JsonServices.save_json_file(sells_path, sells_data)


    @staticmethod
    def alter_price(id_movie: int, new_price:float) -> None:

        stock_path = os.path.join("src", "DB", "Stock.json")
        stock_data = JsonServices.open_json_file(stock_path)
        
        if stock_data is None:
            print("O estoque esta vazaio")
            return None
        
        DataValidator.verify_id(id_movie, stock_data)

        try:
            stock_data[id_movie - 1]['valor'] = new_price
            JsonServices.save_json_file(stock_path, stock_data)
       
        except Exception as e:
            print("Erro: ao atulaizar o preço.") 
            return None

    @staticmethod
    def sum_stock(id_movie: int, quantity: int) -> None:

        stock_path = os.path.join("src", "DB", "Stock.json")
        stock_data = JsonServices.open_json_file(stock_path)



        if stock_data is None:
            print("O estoque esta vazaio")
            return None
        
        if not DataValidator.verify_id(id_movie, stock_data):
            return None
        
        if quantity <= 0:
            print("Quantidade invalida")
            return
         
       
        try:
            stock_data[id_movie - 1]['quantity'] += quantity
            JsonServices.save_json_file(stock_path, stock_data)
        except Exception as e:
            print("Erro: ao atulaizar o preço", e)
        
        return

    @staticmethod
    def search_stock(comand:int) -> list | None:
        stock_path = os.path.join("src", "DB", "Stock.json")
        stock_data = JsonServices.open_json_file(stock_path) 
        
        if stock_data is None:
            print("O estoque esta vazaio")    
            return
        
        movie_res = []

        match comand:
            case 1:
                print("Exibindo todo o estoque...")
                return stock_data
            case 2:
                print("Pesquisando por Nome...")
                name_movie = ForceInput.force_str("Coloque o filme que você quer pesquisar: ")
                for movies in stock_data:
                    if name_movie.lower() == movies['title'].lower():
                        movie_res.append(movies)
                return movie_res  
            case 3:
                print("Pesquisando por gênero...")
                autor = ForceInput.force_str("Coloque o autor que você quer pesquisar: ")
                for movies in stock_data:
                    if autor.lower() == movies['genre'].lower():
                        movie_res.append(movies)
                return movie_res
            case 4:
                print("pesquisando por ano")
                year = ForceInput.force_int("Coloque o ano que você quer pesquisar: ")
                for movies in stock_data:
                    if year == movies['years']:
                        movie_res.append(movies)
                return movie_res

    @staticmethod
    def show_nota_fiscal() -> None:
        sales_path = os.path.join("src", "DB", "Sells.json")
        sales_data = JsonServices.open_json_file(sales_path)
        print("1 - Ver Todos os filmes")
        print("2 - Nome")
        print("3 - Autor")
        print("4 - Ano")


        if sales_data is None:
            print("Sem vendas registradas")
            return
        for sales in sales_data:
            print(f"=========RELATORIO DE VENDAS========= \nid:{sales['id_movie']}\nQuantidade Vendida: {sales['quantity']}\nValor de venda: {sales['valor']}\nData da venda: {sales['date ']}\n=======================================================\n")
        return
    
    @staticmethod
    def promotions(comand:int, percentage: int) -> None:
        
        porcentage_value = (100 - percentage) / 100
        
        stock_path = os.path.join("src", "DB", "Stock.json")
        stock_data = JsonServices.open_json_file(stock_path)
        if stock_data is None:
            print("O estoque esta vazaio")
            return None

        match comand:
            case 1:
                id_movie = ForceInput.force_int("Digite o id do filme que quer aplicar a promoção:  ")
                DataValidator.verify_id(id_movie, stock_data)    
                stock_data[id_movie - 1]['valor'] *= porcentage_value
                JsonServices.save_json_file(stock_path, stock_data) 
            case 2:
                for movie in stock_data:
                    movie['valor'] *= porcentage_value
                JsonServices.save_json_file(stock_path, stock_data)
            case _:
                print("Comando invalido")

        return
    
