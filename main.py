import os
from dotenv import load_dotenv
from src.ui.menu import Menu
from src.services.JsonServices import JsonServices

load_dotenv()
api_key = os.getenv("API_KEY")
url = f"https://www.omdbapi.com/?apikey={api_key}&t="

if not JsonServices.json_verification():
    print("Erro para criar os caminhos do json crie eles da seguinte maneira SRC/DB/Stock.json e SRC/DB/Sells.json")

path_stock = os.path.join('src', 'DB', 'Stock.json')
path_sales = os.path.join('src', 'DB', 'Sells.json')

data_stock = JsonServices.open_json_file(path_stock)
data_sales = JsonServices.open_json_file(path_sales)


app = Menu(data_stock,data_sales, url)

app.menu(url)
