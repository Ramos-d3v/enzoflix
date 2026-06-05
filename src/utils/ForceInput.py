class ForceInput:

    @staticmethod
    def force_int(message:str) -> int:
        while True:
            text = input(message)
            try:
                text = int(text)
                return text
            except ValueError:
                print("Use only integer numbers")
    
    @staticmethod
    def force_float(message:str) -> float:
        while True:
            text = input(message)
            try:
                text = float(text)
                return text
            except ValueError:
                print("Use only float numbers")
    
    @staticmethod
    def force_str(message:str) -> str:
        while True:
            text = input(message)
            if text:
                return text