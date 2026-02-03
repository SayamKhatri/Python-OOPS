from typing import List, Dict, Optional
from products import Product

class Cashbox:
    def __init__(self):
        self.coins: Dict[int, int] = {}

    def add_coins(self, coin: int, qty: int):
        self.coins[coin] = qty +  self.coins.get(coin, 0)
    
    def make_change(self, coins: dict, product: Product, qty: int) -> Optional[bool | dict]:
        price = product.get_price() * qty
        amount = sum(c * qty for c, qty in coins.items())
        if amount < price:
            return False
        
        change = amount - price 
        if change == 0:
            return True 
        
        self.coins = dict(sorted(self.coins.items(), key= lambda x: x[0], reverse=True))
        return_money = {}
        for c, qty in self.coins.items():
            while change > 0 and change > c and self.coins[c] > 0:
                change -= c
                self.coins[c] -= 1 
                return_money[c] = 1 + return_money.get(c, 0)

        return return_money
            


        

        

    
