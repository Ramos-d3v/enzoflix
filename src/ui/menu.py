import os
from xml.dom import UserDataHandler
from src.services.UserServices import UserServices
from dotenv import load_dotenv
from src.utils.ForceInput import ForceInput      
from src.services.JsonServices import JsonServices

class Menu: 
    def __init__(self,data_stock,data_sales, url: str):
        self.url = url
        self.data_stock = data_stock
        self.data_sales = data_sales


        self.caixa  = sum(sale['valor'] for sale in data_sales)
    
    def presentMenu(self) -> None:
        print(f"""
        INICIANDO O SISTEMA...
              =======================
              ENZOFLIX INICIADO
              CAIXA: {self.caixa}
              =======================

""")
        for id_movie, movie in enumerate(self.data_stock):
            print(f"id: {id_movie + 1} - Movie: {movie['title']} - Quantity: {movie['quantity']} - Price: {movie['valor']}")

    
    def menu(self,url: str) -> None:
        
        path_stock = os.path.join('src', 'DB', 'Stock.json')
        path_sales = os.path.join('src', 'DB', 'Sells.json')
        


        while True:

            stock_data = JsonServices.open_json_file(path_stock) or []
            sales_data = JsonServices.open_json_file(path_sales) or []

            self.data_stock = stock_data
            self.data_sales = sales_data
            
            self.caixa  = sum(sale['valor'] for sale in sales_data)


            self.presentMenu()
        
            print("""
                  
            ================MENU================
            1 - Registarr venda de filme
            2 - Cadastrar novo filme
            3 - Alterar preço de um filme
            4 - Repor estoque de um filme
            5 - Pesquisar por Nome/Autor
            6 - Promoções
            7 - Nota fiscal (vendas da Sessão)
            8 - Painel de estatísticas e balanço
            9 - Sair
            """)

            comand = ForceInput.force_int("Escolha uma opção: ")

            match comand:
                case 9:
                    print("Saindo do sistema...")
                    break
                case 1:
                    print("Registarr venda de filme")
                    id_movie = ForceInput.force_int("Digite o id do filme que quer vender:  ")
                    quantity = ForceInput.force_int("Digite a quantidade: ")
                    UserServices.register_movie_sell(id_movie, quantity)
                case 2:
                    print("Cadastrar novo filme")
                    tittle = ForceInput.force_str("Digite o nome do filme(EM INGLÊS): ")
                    quantity = ForceInput.force_int("Digite a quantidade: ")
                    valor = ForceInput.force_float("Digite o valor: ")
                    UserServices.register_film(tittle, quantity, valor ,url)
                case 3:
                    print("Alterar preço de um filme")
                    id_movie = ForceInput.force_int("Digite o id do filme que quer alterar o preço:  ")
                    new_price = ForceInput.force_float("Digite o novo preço: ")
                    UserServices.alter_price(id_movie, new_price)
                case 4:
                    print("Repor estoque de um filme")
                    id_movie = ForceInput.force_int("Digite o id do filme que quer repor o estoque:  ")
                    quantity = ForceInput.force_int("Digite a quantidade: ")
                    UserServices.sum_stock(id_movie, quantity)
                case 5:
                    print("Pesquisar por Nome/Autor/ano")
                    search_comand = ForceInput.force_int("Digite pelo que quer procurar: ")
                    filter = UserServices.search_stock(search_comand)
                    if filter:
                        for id_movie, movie in enumerate(filter):
                            print(f"id: {id_movie + 1} - Movie: {movie['title']} - Quantity: {movie['quantity']} - Price: {movie['valor']}")
                    else:
                        print("Nenhum filme encontrado")
                case 6:
                    print("Promoções")
                    print("===========Promoções=============")
                    print("1 - Para aplicar desconto em apenas um item.")
                    print("2 - Para aplcar desconto em tudo!")        
                    comand = ForceInput.force_int("CoLoque o que deseja fazer: ")
                    percentage = ForceInput.force_int("Digite a porcentagem: ")
                    UserServices.promotions(comand, percentage)
                
                case 7:
                    UserServices.show_nota_fiscal()
                case 8:
                    print("Painel de estatísticas e balanço")
                case _:
                    print("Opção inválida")