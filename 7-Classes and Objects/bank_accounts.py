# Write code below 💖

class BankAccount:
    def __init__(self, first_name, last_name, account_id, pin, balance):
        self.first_name = first_name
        self.last_name = last_name
        self.account_id = account_id
        self.pin = pin
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            print("Fondos insuficientes.")
            return 0
        self.balance -= amount
        return amount

    def display_balance(self):
        print(f"Balance: ${self.balance:.2f}")