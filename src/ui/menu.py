from src.services.UserServices import UserServices
from dotenv import load_dotenv
from src.utils.ForceInput import ForceInput      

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
            print(f"id: {id_movie + 1} - Movie: {movie['title']} - Quantity: {movie['quantity']}")
    
    
    def menu(self,url: str) -> None:
        self.presentMenu()
        while True:
        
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
                case 2:
                    print("Cadastrar novo filme")
                    tittle = ForceInput.force_str("Digite o nome do filme: ")
                    quantity = ForceInput.force_int("Digite a quantidade: ")
                    UserServices.register_film(tittle, quantity ,url)
                case 3:
                    print("Alterar preço de um filme")
                case 4:
                    print("Repor estoque de um filme")
                case 5:
                    print("Pesquisar por Nome/Autor")
                case 6:
                    print("Promoções")
                case 7:
                    print("Nota fiscal (vendas da Sessão)")
                case 8:
                    print("Painel de estatísticas e balanço")
                case _:
                    print("Opção inválida")