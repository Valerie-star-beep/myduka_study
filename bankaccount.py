class Bankaccount:
    def __init__(self,account_number, balance, owner_name, date_opened ):
        self.account_number = account_number
        self.balance = balance
        self.owner_name = owner_name
        self.date_opened = date_opened
    
    def deposit(self,value):
        print(f"{self.owner_name} deposite{value}")
    
    def check_balance(self,):
        print(f"current balance is{self.balance} ")
    
    def withdraw(self,amount):
        if self.balance > amount:
            return 'withdraw is successful'
        else:
            return 'balance insufficent'
    
    def get_details(self):
        print("user details")
        print(f"Account_number:{self.account_number}, balance:{self.balance},Name:{self.owner_name},opened_date{self.date_opened}")
        print("____________________________________________")

    def close_account(self):
        print("closed account")
    

account1 = Bankaccount("AC001",50000,"Jaypark","2026-06-04")
account1.deposit(2000)
account1.withdraw(1000)
account1.check_balance()
account1.get_details()
account1.close_account()

account2 = Bankaccount("AC002",60000,"Jiminpark","2026-06-06")
account2.deposit(4000)
account2.withdraw(3000)
account2.check_balance()
account2.get_details()
account2.close_account()