import random
from datetime import datetime

# ==========================================
# 1. CLASSES AND OOP
# ==========================================
class BankAccount:
    """A class representing a single bank account."""
    
    def __init__(self, name, pin):
        # Initialize account attributes
        self.name = name
        self.pin = pin
        self.account_number = str(random.randint(10000, 99999)) # Generate random 5-digit account number
        self.balance = 0.0
        self.history = []
        
        # Log the creation of the account
        self._add_transaction("Account created.")

    def _add_transaction(self, description):
        """Helper method to record transactions with a timestamp."""
        time_stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"[{time_stamp}] {description}")

    def verify_pin(self, entered_pin):
        """Security feature: validates the user's PIN."""
        return self.pin == entered_pin

    def deposit(self, amount):
        """Handles deposits and logs the transaction."""
        if amount > 0:
            self.balance += amount
            self._add_transaction(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
            print(f"\n✅ Successfully deposited ${amount:.2f}.")
        else:
            print("\n❌ Deposit amount must be positive.")

    def withdraw(self, amount, entered_pin):
        """Handles withdrawals with PIN verification."""
        # Security Feature: Require PIN for withdrawals
        if not self.verify_pin(entered_pin):
            print("\n❌ Invalid PIN. Access denied.")
            return

        # Control flow to check validity of withdrawal amount
        if amount <= 0:
            print("\n❌ Withdrawal amount must be positive.")
        elif amount > self.balance:
            print("\n❌ Insufficient funds.")
        else:
            self.balance -= amount
            self._add_transaction(f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}")
            print(f"\n✅ Successfully withdrew ${amount:.2f}.")

    def check_balance(self):
        """Displays the current balance."""
        print(f"\n💰 Current balance: ${self.balance:.2f}")

    def show_history(self, entered_pin):
        """Displays transaction history with PIN verification."""
        # Security Feature: Require PIN to view history
        if not self.verify_pin(entered_pin):
            print("\n❌ Invalid PIN. Access denied.")
            return
            
        print(f"\n--- Transaction History for {self.account_number} ---")
        # FOR LOOP: Iterating through a list
        for transaction in self.history:
            print(transaction)
        print("-----------------------------------------")


# ==========================================
# 2. MAIN SYSTEM (CONTROL FLOW & LOOPS)
# ==========================================
def main():
    """Main function to run the banking system loop."""
    accounts = {} # Dictionary to store all BankAccount objects

    # WHILE LOOP: Keeps the application running until the user chooses to exit
    while True:
        # Updated Bank Name
        print("\n=== Welcome to Ataba Global Bank LTD ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        # Control Flow: Main if/elif block
        if choice == '1':
            name = input("Enter your full name: ")
            pin = input("Create a 4-digit PIN: ")
            
            # Validation for PIN
            if len(pin) == 4 and pin.isdigit():
                new_account = BankAccount(name, pin)
                accounts[new_account.account_number] = new_account
                print(f"\n✅ Account created successfully! Your account number is: {new_account.account_number}")
            else:
                print("\n❌ Invalid PIN format. Must be exactly 4 digits.")

        elif choice in ['2', '3', '4', '5']:
            acc_num = input("Enter your account number: ")
            
            # NESTED IF STATEMENT: First check if account exists, then check the sub-choice
            if acc_num in accounts:
                account = accounts[acc_num] # Retrieve the specific account object

                if choice == '2':
                    try:
                        amount = float(input("Enter amount to deposit: $"))
                        account.deposit(amount)
                    except ValueError:
                        print("\n❌ Invalid input. Please enter a numerical value.")

                elif choice == '3':
                    pin = input("Enter your PIN: ")
                    try:
                        amount = float(input("Enter amount to withdraw: $"))
                        account.withdraw(amount, pin)
                    except ValueError:
                        print("\n❌ Invalid input. Please enter a numerical value.")

                elif choice == '4':
                    account.check_balance()

                elif choice == '5':
                    pin = input("Enter your PIN: ")
                    account.show_history(pin)
            else:
                print("\n❌ Account not found. Please check your account number and try again.")

        elif choice == '6':
            # Updated Exit Message
            print("\n👋 Thank you for banking with Ataba Global Bank LTD. Goodbye!")
            break # Exits the while loop

        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 6.")

# Run the program
if __name__ == "__main__":
    main()