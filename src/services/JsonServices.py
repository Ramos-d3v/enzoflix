import json

class JsonServices:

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