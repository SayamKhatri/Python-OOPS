from inventory import Inventory
from products import Product
from cashbox import Cashbox

class VendingMachine:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, inventory: Inventory, cashbox: Cashbox):
        if hasattr(self, "_initialized"):
            return
        
        self.inventory = inventory
        self.cashbox = cashbox
        self.selected_product = None
        self.selected_qty = 0
        self._initialized = True

    def restock(self, product: Product, qty: int):
        self.inventory.add_products(product, qty)
        return self 

    def refill_coins(self, coin: int, qty: int):
        self.cashbox.add_coins(coin, qty)
        return self 
    
    def display_products(self):
        print('Choose from the below prodcuts:')
        self.inventory.list_products()

    def select_product(self, product_code: str, qty: int):
        self.selected_product = self.inventory.get_products(product_code, qty)
        
        if self.selected_product is None:
            return 'Sorry we do not have this product/is out of stock'
        
        print(f'Please pay amount: {(self.selected_product.price * qty)}')
        self.selected_qty = qty 

        return "Nice Choice!" if self.selected_product else ""
        
    def insert_money(self, coins: dict):
        if self.selected_product is None:
            return "Sorry we do not have this product/is out of stock, no need to insert money!"
        
        change = self.cashbox.make_change(coins, self.selected_product, self.selected_qty)
        print(change)
        if change == False: 
            return "Please insert enough coins"
        
        self.inventory._products[self.selected_product] -= self.selected_qty
        if change == True:
            return "Thank you for shopping with us"
        
        else:
            print(f'Please take your change: {change}')
            return change
        

# Demo 
i1 = Inventory()
i1.add_products(Product('A123', 6.99, 'ToothPaste'), qty=30)
i1.add_products(Product('B321', 3.99, 'Candy'), qty=10)
i1.add_products(Product('C234', 1.99, 'Chips'), qty=15)


c1 = Cashbox()
c1.add_coins(1, 20)
c1.add_coins(5, 20)
c1.add_coins(10, 20)
c1.add_coins(0.5, 20)
c1.add_coins(0.1, 20)
c1.add_coins(0.25, 20)
c1.add_coins(0.01, 200)


v1 = VendingMachine(i1, c1)

# Purchase 
print(v1.select_product('A123', 3))
print(v1.insert_money({
    10:2
}))





    

    




                                



    