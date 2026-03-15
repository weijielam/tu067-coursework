import random

class DebitCard:
    __balance = 0
    __pin_number = 0

    def __init__(self):
        self.__balance = 10
        self.__pin_number = random.randint(1000, 9999)
        print("Pin number:", self.__pin_number)
    
    def lodge(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        else:
            return False
    
    def withdraw (self, amount, pin_number):
        if amount > 0 and amount < self.__balance and pin_number == self.__pin_number:
            self.__balance -= amount
            return True
        else:
            return False
    
    def print_details(self):
        print("Balance:", self.__balance)
        print("---------------------")

my_card = DebitCard()
my_card.print_details()

withdraw_amount = int(input("Please enter amount to withdraw: "))
pin = int(input("please enter pin: "))

if my_card.withdraw(withdraw_amount, pin):
    print("Money withdrew successfully")
else:
    print("Error, not withdrawn")

my_card.print_details()