import json, os

class JsonServices:

    @staticmethod
    def json_verification() -> bool:
        stock_path = os.path.join('src', 'DB', 'Stock.json')
        sells_path = os.path.join('src', 'DB', 'Sells.json')

        os.makedirs(os.path.dirname(stock_path), exist_ok=True)

        caminhos = [stock_path, sells_path]

        for caminho in caminhos:
            if not os.path.exists(caminho):
                with open(caminho, 'w', encoding='utf-8') as file:
                    json.dump([], file, indent=4)
                    print(f"Arquivo JSON criado em: {caminho}")
            else:
                print(f"Arquivo JSON já existe em: {caminho}")
                return False 
        return True
    




    @staticmethod
    def open_json_file(json_file:str) -> list | None :
        try:
            with open(json_file, 'r', encoding='utf-8') as file:
                return json.load(file)
        except Exception as e:
            print("Erro ao abrir o arquivo JSON:", e)
            return None
        
    @staticmethod
    def save_json_file(json_file:str, data:list[dict]) -> list| dict | None:
        try:
            with open(json_file, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            print("Erro ao salvar o arquivo JSON:", e)
            return None