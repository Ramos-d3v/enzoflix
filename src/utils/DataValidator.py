class DataValidator:

    @staticmethod
    def verify_id(id_item: int, stock_list: list) -> bool:
        if id_item < 1 or id_item > len(stock_list):
            print("ID inválido")
            return False
        return True
    
    


