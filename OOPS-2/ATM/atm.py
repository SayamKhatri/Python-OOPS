import threading
from typing import List, Dict, Optional

class Account:
    def __init__(self, id: str, pin: str, balance: float = 0):
        self.id = id
        self.pin = pin
        self.balance = balance
        self.lock = threading.Lock()

    def verify_pin(self, pin: str) -> bool:
        return self.pin == pin

    def get_balance(self) -> float:
        with self.lock:
            return self.balance

    def deposit(self, amount: float):
        with self.lock:
            self.balance += amount

    def withdraw(self, amount: float) -> bool:
        with self.lock:
            if amount > self.balance:
                return False
            self.balance -= amount
            return True
        

class ATM:
    def __init__(self, cash: float = 0):
        self.accounts: Dict[str, Account] = {}
        self.cash = cash

    def add_account(self, account: Account):
        self.accounts[account.id] = account

    def authenticate(self, account_id: str, pin: str) -> Optional[Account]:
        account = self.accounts.get(account_id, None)
        if not account or not account.verify_pin(pin):
            return None
        return account

    def check_balance(self, account: Account) -> float:
        return account.get_balance()

    def deposit(self, account: Account, amount: float):
        account.deposit(amount)

    def withdraw(self, account: Account, amount: float) -> bool:
        if amount > self.cash:
            return False
        success = account.withdraw(amount)
        if success:
            self.cash -= amount
        return success


atm = ATM(cash=10000)
acc = Account("A1", "1234", 600)
atm.add_account(acc)

user = atm.authenticate("A1", "1234")
if user:
    atm.deposit(user, 300)
    atm.withdraw(user, 200)



