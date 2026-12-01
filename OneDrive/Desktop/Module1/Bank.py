class BankAccount:

    # Creating an account
    def __init__(self, initial_balance):
        self.balance = initial_balance

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully.")
        else:
            print("Please enter a valid amount.")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Please enter a valid amount.")
        elif amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn successfully.")
        else:
            print("Insufficient balance.")

    # Display account balance
    def display_balance(self):
        print("Current balance:", self.balance)


# Creating an account
account = BankAccount(5000)

# Performing operations
account.display_balance()

account.deposit(2000)
account.display_balance()

account.withdraw(1500)
account.display_balance()

account.withdraw(7000)
account.display_balance()
