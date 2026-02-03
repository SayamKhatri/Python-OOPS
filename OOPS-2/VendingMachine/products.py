class Product:
    def __init__(self, code: str, price: float, name: str):
        self.name = name 
        self.code = code 
        self.price = price


    def get_price(self):
        return self.price
        