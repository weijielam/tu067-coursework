class BankAccount:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
    
    def withdraw(self,amount):
        if (amount < self.balance) and amount > 0:
            self.balance -= amount
    
    def get_balance(self):
        return self.balance


class SavingsAccount(BankAccount):
    def __init__(self, interest_rate_in):
        super().__init__()
        self.interest_rate = interest_rate_in

    def add_interest(self):
        self.balance = self.balance + (self.balance/100) * self.interest_rate

bank_account = BankAccount()
bank_account.deposit(100)
print(f"Bank Account balance: {bank_account.get_balance()}")
bank_account.withdraw(50)
print(f"Bank Account balance: {bank_account.get_balance()}")

savings_account = SavingsAccount(5)
savings_account.deposit(100)
print(f"Saving Account balance: {savings_account.get_balance()}")
savings_account.add_interest()
print(f"Saving Account balance: {savings_account.get_balance()}")
savings_account.withdraw(20)
print(f"Saving Account balance: {savings_account.get_balance()}")