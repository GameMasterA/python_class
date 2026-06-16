#Banking System

class zenith:
    def __init__(self, bal):
        self.name = str(input("Enter your name: "))
        self.bal = bal
        
    def deposit(self):
        self.amount = float(input("Enter the amount you want to deposit: "))
        self.bal += self.amount
        print("SUCESSFULLY DEPOSITED :: ", self.amount)
        print("-"*50)
        print("CURRENT BALANCE :: ", self.bal)
        
    def withdraw(self):
        self.amount = float(input("Enter the amount you want to withdraw: "))
        self.bal -= self.amount
        print("SUCESSFULLY WITHDRAWN ::", self.amount)
        print("-"*40)
        print("YOUR BALANCE IS ::", self.bal)
        
    def transfer(self):
        self.amount = float(input("Enter the amount you want to transfer: "))
        self.bal -= self.amount
        print("SUCESSFULLY TRANSFERED ::", self.amount)
        print("YOUR BALANCE IS ::", self.bal)

    def showbal(self):
        print("YOUR MAIN BALANCE IS ::", self.bal)
        
        
bank1=zenith(70000)
print(bank1.name)
bank1.deposit()
bank1.withdraw()
print("-"*40)
bank1.transfer()
print("-"*40)
bank1.showbal()