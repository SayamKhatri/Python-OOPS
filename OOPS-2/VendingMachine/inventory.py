from typing import List, Dict
from products import Product

class Inventory:
    def __init__(self) -> None:
        self._prod_mapping: Dict[str, Product] = {}
        self._products: Dict[Product, int] = {}

    def add_products(self, product: Product, qty: int):
        if product.code not in self._prod_mapping:
            self._prod_mapping[product.code] = product

        self._products[product] = qty + self._products.get(product, 0)

    def get_products(self, product: str, qty: int):
        product_obj = self._prod_mapping.get(product, None)
        if not product_obj:
            print('We do not have this product sorry!')
            return False 

        stock = self._products.get(product_obj, 0)
        if stock <  qty:
            return None 
    
        return product_obj
    
    def list_products(self):
        for p, qty in self._products.items():
            print(f"Product: {p.name} with {qty} is available")
        return "That's All What we have!"



