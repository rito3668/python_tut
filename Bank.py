class Bank:
    def __init__(self,owner,balance=0):
        self.owner=owner
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount

    def withdraw(self,amount):
        if self.balance>=amount:
            self.balance-=amount
        else:
            print("Insufficient funds")

    def is_rich(self):
        return self.balance>100000
    

bank = Bank("Rito",50000)
bank.deposit(60000)
print(bank.balance)
print(bank.is_rich())