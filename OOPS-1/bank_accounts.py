import time

class BankException(Exception):
    pass

class bank_account:
    def __init__(self, initial_amount, account_name):
        self.balance = initial_amount
        self.account_name = account_name

        print(f'Opening bank account name:{self.account_name}')
        print(f'With Balance:${self.balance:.2f}\n')

    def get_balance(self):
        print(f"Balance for Account '{self.account_name}' is ${self.balance}\n")

    
    def deposit(self, amount):
        self.balance += amount 
        print('Deposit Complete')
        print('Updated')
        self.get_balance()

    def viable_transaction(self, amount):
        if self.balance >= amount:
            pass 
        else:
            raise BankException(
                f"Sorry {self.account_name}, your account has only ${self.balance:.2f}, "
                f"which is insufficient for the transaction : ${amount:.2f}."
            )

    def withdraw(self, amount):
        try:
            self.viable_transaction(amount)
            self.balance -= amount 
            print('Withdrawl Complete.')
            print("Updated")
            self.get_balance()

        except BankException as e:
            print(f'Withdraw Interrupted: {e}')


    def transfer(self, amount, account):
        try:
            print('\n*********\nBegining Transfer...')
            time.sleep(0.5)
            self.viable_transaction(amount)
            self.withdraw(amount)
            account.deposit(amount)

            print('Transfer Complete')
            print('Updated')
            self.get_balance()
            print('\n*********')

        except BankException as e:
            print(f'\nTransfer Interrupted.\n{e}')
            print('\n*********')

class InterestRewardAccount(bank_account):
    def deposit(self, amount):
        self.balance += amount * 1.05
        print('Deposit Complete')
        print('Updated')
        self.get_balance()


class SavingsAccounts(InterestRewardAccount):
    def __init__(self, initial_amount, account_name):
        super().__init__(initial_amount, account_name)
        self.fee = 5

    def withdraw(self, amount):
        try:
            self.viable_transaction(amount + self.fee)
            self.balance -= (amount + self.fee)
            print('Withdrawl Complete.')
            print("Updated")
            self.get_balance()

        except BankException as e:
            print(f'Withdraw Interrupted: {e}')

