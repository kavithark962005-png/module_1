class BankAccount:
    def __init__(self, account_holder, balance=0):
         self.account_holder = account_holder
         self.balance = balance
    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"{amount}Rs Amount deposite Successfully")
        else:
            print("invalid amount")
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"your {amount}Rs amount is withdrawal is sucessfully")

        else:
            print("insufficient amount")
    def check_balance(self):
        return self.balance
    def account_info(self):
        return f"name :{self.account_holder}available balance :{self.balance}"
account=BankAccount("Alice",1000)
account.deposit(500)
account.withdraw(200)
print("you are available balance is :",account.check_balance())
print("account information :\n",account.account_info())
    

    
            


