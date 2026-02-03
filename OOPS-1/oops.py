from bank_accounts import *

Alice = bank_account(1000, 'Alice')
Dave = bank_account(2000, 'Dave')

Dave.get_balance()
Alice.get_balance()

Dave.deposit(500)

Dave.withdraw(200)

Dave.transfer(10, Alice)



Jim = InterestRewardAccount(1000, 'Jim')

Jim.deposit(100)

Jim.transfer(100, Dave)


Sam = SavingsAccounts(1000000, 'Sam')

Sam.get_balance()
Sam.transfer(1000, Jim)