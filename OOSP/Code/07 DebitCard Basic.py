class DebitCard:
    balance = 0

    def __init__(self):
        self.balance = 10

    def lodge(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        else:
            return False
    
    def withdraw (self, amount):
        if amount > 0 and amount < self.balance:
            self.balance -= amount
            return True
        else:
            return False
    
    def print_details(self):
        print("Balance:", self.balance)
        print("---------------------")

my_card = DebitCard()
my_card.print_details()

print("")

withdraw_amount = int(input("Please enter amount to withdraw: "))
lodge_amount = int(input("Please enter amount to lodge: "))

if my_card.withdraw(withdraw_amount):
    print("Money withdrew successfully")
    my_card.print_details()
else:
    print("Error, not enough funds")

if my_card.lodge(lodge_amount):
    print("Money lodged successfully")
    my_card.print_details()
else:
    print("Error, contact Bank")

my_card.print_details()