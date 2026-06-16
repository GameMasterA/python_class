class bank:
    def __init__(self, cust_name, bal):
        self.cust_name = cust_name
        self.bal = bal

    def deposit(self, amount):
        self.amount = amount
        self.bal += self.amount
        print("YOUR NEW BALANCE IS ::", self.bal)
        
    def withdraw(self, amount):
        self.amount = amount
        self.bal -= self.amount
        print("SUCESSFULLY WITHDRAWN ::", self.amount)
        print("-"*40)
        print("YOUR BALANCE IS ::", self.bal)
        
    def transfer(self, amount):
        self.amount = amount
        self.bal -= self.amount

    def showbal(self):
        print("YOUR NEW BALANCE IS ::", self.bal)
        
bank1 = bank("Ali", 80000)
bank2 = bank("Samra", 10000)
bank3 = bank("John", 15000)
print(bank3.cust_name)
bank3.deposit(5000)
bank3.withdraw(2000)
bank3.showbal()